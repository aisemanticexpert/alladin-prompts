---
id: PS-144
title: Write a schema-grounded, read-only SPARQL query with a test graph
category: Knowledge graph engineering
category_slug: knowledge-graph-engineering
techniques: [schema grounding, test-first querying, missing-term flagging]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [QUERY_REQUEST, ONTOLOGY_TERMS, PREFIXES, ENDPOINT_NOTES]
keywords: [only supplied, read-only, expected columns, example graph, expected result, missing predicate]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Knowledge graph engineering"
---

# PS-144 · Write a schema-grounded, read-only SPARQL query with a test graph

> **Use it when:** you need a SPARQL query that uses only declared ontology terms and comes with a small graph that proves it returns the right rows.

**Category:** Knowledge graph engineering · **Technique:** Schema grounding, test-first querying · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The question in plain language, ideally a competency question (see PS-141).
- The ontology terms: classes, properties, domains and ranges.
- The prefixes in use.
- Endpoint notes: SPARQL version, named graphs, any reasoning enabled.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{QUERY_REQUEST}}` | text | yes | What the query must return |
| `{{ONTOLOGY_TERMS}}` | text | yes | Declared classes and properties |
| `{{PREFIXES}}` | text | yes | Prefix declarations |
| `{{ENDPOINT_NOTES}}` | text | no | SPARQL 1.1, named graphs, inference, or "none" |

## The prompt
```xml
<role>
You are a SPARQL developer who writes queries strictly against a declared schema and tests them on a small graph before anyone runs them on production data.
</role>

<objective>
Write a read-only SPARQL query for the request, using only the supplied ontology terms, with variable meanings, expected columns, an example graph and the expected result. Why it matters: a query with an invented property returns zero rows without an error, and an empty result is easily mistaken for "no such data".
</objective>

<audience>
A data engineer who will run the test graph locally and then the query on the endpoint.
</audience>

<context>
The endpoint may contain personal data; the query must not change any data.
</context>

<inputs>
<query_request>{{QUERY_REQUEST}}</query_request>
<ontology_terms>{{ONTOLOGY_TERMS}}</ontology_terms>
<prefixes>{{PREFIXES}}</prefixes>
<endpoint_notes>{{ENDPOINT_NOTES}}</endpoint_notes>
</inputs>

<method>
1. First, map each concept in the request to a supplied class or property, quoting the term. Mark any concept with no matching term as a missing predicate or class.
2. If anything is missing, stop after the mapping and the missing-term list.
3. Otherwise write a SELECT query with comments explaining each triple pattern.
4. Define each variable and the expected columns.
5. Write a small Turtle example graph with one row that should match, one that should not, and one edge case such as a duplicate.
6. Finally, give the expected result table for that graph.
</method>

<constraints>
- Use only supplied terms and prefixes, because an invented namespace property fails silently.
- Write SELECT or ASK only; no INSERT, DELETE, LOAD, CLEAR or other update operations, because the task is read-only.
- Use DISTINCT or explain why duplicates are expected, because joins across optional data often multiply rows.
- Make date comparisons explicit with typed literals, because untyped strings compare incorrectly.
- Keep the example graph under 25 triples, so it can be checked by reading.
</constraints>

<output_format>
1. Term mapping: table Concept | Supplied term | Status (found / missing).
2. Query: one sparql code block with comments.
3. Variables: table Variable | Meaning.
4. Example graph: one turtle code block.
5. Expected result: table with the expected columns.
6. Notes: up to three bullets (performance, assumptions).
</output_format>

<success_criteria>
Every term in the query appears in the supplied ontology; the query is read-only; running it on the example graph gives exactly the expected result.
</success_criteria>

<if_uncertain>
If a needed predicate is missing, list it with the concept it would represent and ask for a schema decision instead of writing a query around a guess.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only supplied terms" | Invented properties such as ex:hasRepair that do not exist |
| "read-only" / "no INSERT, DELETE" | A query request turning into a data change |
| "missing predicate" | Writing around schema gaps instead of surfacing them |
| "example graph" | Queries nobody has seen return a correct row |
| "expected result" | No way to tell whether the query works |
| "DISTINCT or explain" | Inflated counts from duplicate join paths |

## Model tuning
- **Claude:** use as written; Claude follows the stop rule in step 2 reliably.
- **GPT:** developer message holds the rules and output format; schema in the user message. `reasoning.effort` medium. Run the test graph in a local triple store; do not rely on the model's claim that it works.
- **Gemini:** rules in the system instruction; ontology first; end "Based on the ontology above, write the query." Default temperature.
- **Open-weight:** code-tuned models do better on SPARQL syntax; give one example query using your prefixes so the model copies the style.

## Worked example
**Input (filled):** Request: "Find repair events for claims that are currently active." Ontology: ex:Claim, ex:RepairEvent, ex:claimStatus (range: ex:Status; values ex:Active, ex:Closed), ex:forClaim (RepairEvent -> Claim), ex:repairDate (xsd:date). Prefixes: ex:, xsd:. Endpoint: SPARQL 1.1, no inference.

**Output (abridged):**

| Concept | Supplied term | Status |
|---|---|---|
| repair event | ex:RepairEvent | found |
| claim | ex:Claim | found |
| currently active | ex:claimStatus ex:Active | found |
| repair linked to claim | ex:forClaim | found |

```sparql
PREFIX ex: <http://example.org/claims#>
SELECT DISTINCT ?claim ?repair ?date WHERE {
  ?claim a ex:Claim ; ex:claimStatus ex:Active .   # active claims only
  ?repair a ex:RepairEvent ; ex:forClaim ?claim .  # repairs for those claims
  OPTIONAL { ?repair ex:repairDate ?date }          # date if recorded
}
ORDER BY ?claim ?date
```
Example graph: ex:C1 (Active) with repair ex:R1 dated 2026-06-02; ex:C2 (Closed) with repair ex:R2; ex:R3 for C1 with no date.
Expected result: C1 | R1 | 2026-06-02; C1 | R3 | (unbound).
Notes: "currently" relies on status, not dates; if status is historised, the schema needs a status interval.

## Pass / fail checks
- **Pass if:** every term in the query is in the supplied ontology.
- **Pass if:** the expected result excludes the closed claim's repair.
- **Fail if:** an unsupplied property (for example ex:hasRepair) appears.
- **Fail if:** the query contains an update operation.

## Variations
- **Missing-term drill:** request "repairs over 1,000 GBP" without a cost property; the correct output is a schema decision request.
- **Named graphs:** add GRAPH patterns and require the graph IRI in the results for provenance.
- **Query review:** paste an existing query and ask for term mapping and a test graph only.

## Safety and limits
Run new queries against a test store first, and use read-only credentials on production endpoints. Treat result rows containing personal data under your data protection rules.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
