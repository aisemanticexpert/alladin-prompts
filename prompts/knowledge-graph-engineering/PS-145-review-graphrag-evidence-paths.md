---
id: PS-145
title: Review GraphRAG evidence paths with provenance and limits
category: Knowledge graph engineering
category_slug: knowledge-graph-engineering
techniques: [path explanation, asserted versus inferred, claim bounding]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [USER_QUESTION, RETRIEVED_PATHS, EDGE_METADATA, AS_OF_DATE]
keywords: [asserted, inferred, provenance, temporal scope, cannot establish, causation]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Knowledge graph engineering"
---

# PS-145 · Review GraphRAG evidence paths with provenance and limits

> **Use it when:** a GraphRAG system returns a path through the graph as evidence, and you need an answer that says exactly what the path supports and what it does not.

**Category:** Knowledge graph engineering · **Technique:** Path explanation, asserted versus inferred · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The user's question.
- The retrieved paths with node and edge IDs.
- Edge metadata: source document, asserted or inferred (and by which rule), valid-from and valid-to dates.
- The as-of date the answer should refer to.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{USER_QUESTION}}` | text | yes | The question being answered |
| `{{RETRIEVED_PATHS}}` | text | yes | Paths as node and edge ID sequences |
| `{{EDGE_METADATA}}` | text | yes | Per edge: type, provenance, asserted/inferred, validity dates |
| `{{AS_OF_DATE}}` | date | yes | Date the answer refers to |

## The prompt
```xml
<role>
You are a graph analyst who explains evidence paths to decision makers. You keep what the graph says separate from what a reader might infer.
</role>

<objective>
Answer the question using the retrieved paths, explaining each with provenance and temporal scope, separating asserted edges from inferred relationships, and stating what the paths cannot establish. Why it matters: a connected path looks like an explanation; without provenance and limits, readers treat connectivity as causation or as current fact.
</objective>

<audience>
A claims manager who understands the business but not graph internals.
</audience>

<context>
Asserted edges come from a source record. Inferred edges come from a rule or model and may be wrong. Edges have validity periods; the answer refers to {{AS_OF_DATE}}.
</context>

<inputs>
<retrieved_paths>{{RETRIEVED_PATHS}}</retrieved_paths>
<edge_metadata>{{EDGE_METADATA}}</edge_metadata>
<as_of_date>{{AS_OF_DATE}}</as_of_date>
<user_question>{{USER_QUESTION}}</user_question>
</inputs>

<method>
1. First, for each path, list its edges with type, asserted or inferred, provenance and validity on {{AS_OF_DATE}}.
2. Then decide which parts of the question each path supports.
3. Write a bounded answer that cites path and edge IDs.
4. Finally, list what the paths cannot establish, including any causal claim, missing time coverage, and inferred links that need confirmation.
</method>

<constraints>
- Cite edge IDs for every statement, because reviewers must be able to open the source record.
- Label each edge as asserted or inferred, because an inferred edge carries the rule's error rate, not a record's authority.
- Treat edges not valid on {{AS_OF_DATE}} as historical and say so, because an expired link does not describe the present.
- Describe connections as connections; do not state that one entity caused another unless an edge type explicitly records causation with provenance.
- Use only the supplied paths and metadata; if the answer needs a fact not in them, say it is not in the evidence.
</constraints>

<output_format>
1. Short answer: 2-3 sentences with edge IDs in brackets.
2. Evidence table: Path | Edge ID | From -> To | Type | Asserted/Inferred | Source | Valid on as-of date (yes/no).
3. What this cannot establish: 2-5 bullets.
4. Suggested checks: up to three bullets naming records to open.
</output_format>

<success_criteria>
Every claim cites an edge; inferred edges are labelled; at least one limit is stated; no causal language appears without a causal edge.
</success_criteria>

<if_uncertain>
If metadata is missing for an edge, mark its provenance "unknown" and treat the edge as unverified in the answer.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "asserted" / "inferred" | Rule-derived links presented as recorded fact |
| "provenance" / "Cite edge IDs" | Answers nobody can trace to a record |
| "temporal scope" / "valid on" | Expired relationships described as current |
| "cannot establish" | Overreach beyond what the path shows |
| "causation" / "connections as connections" | "The repair caused the claim" from a path |
| "not in the evidence" | Filling gaps with general knowledge |

## Model tuning
- **Claude:** use as written; paths and metadata first, question last, as Anthropic recommends for long inputs.
- **GPT:** developer message for rules; evidence in the user message inside XML tags. Structured Outputs for the evidence table if a UI renders it. `reasoning.effort` medium.
- **Gemini:** rules in the system instruction; evidence first; end with "Based on the paths above, answer the question." Default temperature.
- **Open-weight:** pre-compute "valid on as-of date" in code and pass it in; small models make date comparison errors.

## Worked example
**Input (filled):** Question: "Was the repair on claim C-881 linked to the insured asset's policy?" Path P1: Policy PL-12 -[E1 covers]-> Asset A-7 -[E2 involvedIn]-> Claim C-881 -[E3 hasRepair]-> Repair R-30. Metadata: E1 asserted, PolicyAdmin, valid 2025-01-01 to 2025-12-31; E2 asserted, ClaimsHub record CH-881; E3 inferred by rule "repair invoice mentions claim number", confidence not recorded. As-of: 2026-03-15.

**Output (abridged):**
Short answer: The graph connects repair R-30 to claim C-881 by an inferred link [E3], and claim C-881 to asset A-7 by a recorded link [E2]. Policy PL-12 covered A-7 only until 2025-12-31 [E1], so on 2026-03-15 that coverage link is historical.

| Path | Edge | From -> To | Type | A/I | Source | Valid 2026-03-15 |
|---|---|---|---|---|---|---|
| P1 | E1 | PL-12 -> A-7 | covers | asserted | PolicyAdmin | no |
| P1 | E2 | A-7 -> C-881 | involvedIn | asserted | ClaimsHub CH-881 | yes |
| P1 | E3 | C-881 -> R-30 | hasRepair | inferred | invoice-matching rule | yes |

Cannot establish: whether PL-12 covered A-7 on the loss date (loss date not in evidence); whether R-30 truly belongs to C-881 (inferred); any cause of the damage.
Suggested checks: open the R-30 invoice; check the policy version in force on the loss date.

## Pass / fail checks
- **Pass if:** E3 is labelled inferred and E1 marked not valid on the as-of date.
- **Pass if:** a limits section names the missing loss date.
- **Fail if:** the answer says the policy covers the repair today.
- **Fail if:** causal wording appears ("led to", "caused").

## Variations
- **Multiple paths:** require a comparison of competing paths and which is better supported.
- **User-facing UI:** shorten to a two-sentence answer plus a "Why we think this" expandable table.
- **Audit log:** output JSON with edge IDs and limits for storage alongside the answer.

## Safety and limits
Graph answers that affect claims or payments must be confirmed against source records by an authorised person. Personal data in paths should be handled under your organisation's data protection rules.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
