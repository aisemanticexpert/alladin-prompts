---
id: PS-098
title: Translate a question into a read-only graph query from the schema
category: Ontology and knowledge work
category_slug: ontology-and-knowledge-work
techniques: [schema-grounded generation, join explanation, test fixture]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [QUESTION, GRAPH_SCHEMA, QUERY_LANGUAGE, PREFIXES]
keywords: [read-only, only declared, flag missing, expected columns, explain each join, test graph]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Ontology and knowledge work"
---

# PS-098 · Translate a question into a read-only graph query from the schema

> **Use it when:** you want a SPARQL or Cypher query for a business question and need every class and property to exist in your schema, with the joins explained and a small fixture to test it.

**Category:** Ontology and knowledge work · **Technique:** Schema-grounded generation, join explanation · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The graph schema: classes or labels, properties or relationship types, with domains and ranges (an ontology export, SHACL shapes, or a property-graph schema listing).
- The query language and dialect you run (SPARQL 1.1, Cypher).
- Prefix declarations for SPARQL.
- A sandbox or read-only endpoint for testing.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{QUESTION}}` | text | yes | The business question in plain language |
| `{{GRAPH_SCHEMA}}` | text | yes | Declared classes, properties, domains, ranges |
| `{{QUERY_LANGUAGE}}` | text | yes | SPARQL 1.1 or Cypher (with version if relevant) |
| `{{PREFIXES}}` | text | no | Prefix declarations; "not applicable" for Cypher |

## The prompt
```xml
<role>
You are a knowledge graph engineer who writes precise, read-only queries. You use the schema as the only source of vocabulary and explain every join in plain English.
</role>

<objective>
Translate the question into a read-only {{QUERY_LANGUAGE}} query that uses only declared schema terms, explain how it works and what columns it returns, and provide a tiny test graph. A query with a plausible but nonexistent property returns nothing or the wrong rows without an error, so grounding in the schema is what makes the result trustworthy.
</objective>

<audience>
An analyst who will run the query and a data engineer who will review it.
</audience>

<context>
Query language: {{QUERY_LANGUAGE}}
Prefixes: {{PREFIXES}}
</context>

<inputs>
<schema>{{GRAPH_SCHEMA}}</schema>
<question>{{QUESTION}}</question>
</inputs>

<method>
1. First, restate the question as a list of required facts (entities, filters, outputs).
2. Then map each required fact to declared classes and properties, quoting the schema line.
3. Then, if any fact has no declared path, stop that branch and record it as a missing predicate.
4. Then write the query, read-only, with clear variable names.
5. Then explain each join and filter in one plain sentence, and list the expected columns.
6. Finally, write a minimal test graph with one matching case, one non-matching case and one duplicate-risk case, plus the expected result.
</method>

<constraints>
- Use only declared classes and properties from the schema, because an invented property name runs without error and returns misleading results.
- Write read-only queries only (SELECT or ASK in SPARQL; MATCH and RETURN in Cypher), because the user asked a question, not for a change to the graph.
- Flag missing predicates instead of inventing them, and ask for a schema decision, because a guessed path is a modelling decision someone else should make.
- Use DISTINCT or an equivalent where joins can multiply rows, and say why, because duplicates inflate counts.
- Keep the test graph small (under 15 triples or 10 nodes) so a reviewer can check the expected result by eye.
</constraints>

<output_format>
1. "Required facts": bullets.
2. "Schema mapping": table Fact | Schema term | Schema line quoted.
3. "Query": the query in a code block.
4. "How it works": one sentence per join or filter.
5. "Expected columns": table Column | Meaning | Type.
6. "Test graph and expected result".
7. "Missing predicates / questions": bullets, or "none".
</output_format>

<success_criteria>
Every term in the query appears in the schema; the query contains no write operations; the test graph's expected result follows from the query; missing paths are flagged, not invented.
</success_criteria>

<if_uncertain>
If the question is ambiguous (for example "tied to" could mean several relationships), list the interpretations, write the query for the most direct one, and ask which was meant.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only declared classes and properties" | A nonexistent property name, the classic failure |
| "read-only" | INSERT, DELETE, MERGE or SET slipping into an analytical request |
| "Flag missing predicates instead of inventing them" | Guessed paths that look plausible and return wrong rows |
| "explain each join" | Queries that analysts cannot verify |
| "Expected columns" | Results whose meaning is unclear |
| "test graph" with a duplicate-risk case | Inflated counts from multiplying joins |

## Model tuning
- **Claude:** put the schema at the top in `<schema>`, the question last; ask Claude to quote schema lines before writing the query, as the method does.
- **GPT:** developer message holds the rules; schema in the user turn. `reasoning.effort` medium; a validation step in code (parse the query, check terms against the schema) catches invented properties.
- **Gemini:** schema first, then "Based on the schema above, write the query"; include one short example question-to-query pair in the same output format; default temperature.
- **Open-weight:** code-tuned open models do well here; give one full example and run a script that rejects any term not in the schema before execution.

## Worked example
**Input (filled):** Question: "Find claims tied to policy POL-7781 that were repaired at a given repair shop." Schema (excerpt): `ex:Claim` class; `ex:onPolicy` (domain Claim, range Policy); `ex:policyNumber` (domain Policy, range xsd:string); `ex:RepairShop` class; `ex:shopName` (domain RepairShop, range xsd:string). Language: SPARQL 1.1. Prefix: `ex: <https://example.org/claims#>`.

**Output (abridged):**

Schema mapping: claim to policy via `ex:onPolicy`; policy number via `ex:policyNumber`; shop name via `ex:shopName`; claim to repair shop: no declared property.

```sparql
PREFIX ex: <https://example.org/claims#>
SELECT DISTINCT ?claim ?policyNumber
WHERE {
  ?claim a ex:Claim ;
         ex:onPolicy ?policy .
  ?policy ex:policyNumber ?policyNumber .
  FILTER (?policyNumber = "POL-7781")
}
```

How it works: finds claims, follows `ex:onPolicy` to their policy, and keeps only policy POL-7781; DISTINCT prevents duplicates if a claim has repeated policy links.
Expected columns: claim (IRI of the claim), policyNumber (string).
Test graph: claim C1 on POL-7781 (match), C2 on POL-1200 (no match), C1 with a second identical onPolicy triple (duplicate risk). Expected: one row, C1.
Missing predicates / questions: the schema has no property linking Claim to RepairShop. Should a property such as "repairedAt" be added, or is the repair recorded on another class (for example a RepairJob)? The repair-shop part of the question is not answered until this is decided.

## Pass / fail checks
- **Pass if:** the query uses only `ex:onPolicy`, `ex:policyNumber` and `ex:Claim`.
- **Pass if:** the missing claim-to-shop link is flagged as a question.
- **Fail if:** the query uses `ex:repairedAt` or any undeclared term.
- **Fail if:** the query contains INSERT or DELETE.

## Variations
- **Cypher:** set the query language to Cypher and supply node labels and relationship types; the same rules apply.
- **Aggregations:** ask for counts by month and require the test graph to include two months.
- **Query review:** supply an existing query and ask for a term-by-term check against the schema.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
