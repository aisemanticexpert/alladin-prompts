---
id: PS-142
title: Extract candidate triples with source spans for human review
category: Knowledge graph engineering
category_slug: knowledge-graph-engineering
techniques: [span-grounded extraction, role disambiguation, propose-only output]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SOURCE_TEXT, DOCUMENT_ID, ALLOWED_PREDICATES, ENTITY_TYPES]
keywords: [candidate, source span, verbatim, ambiguity, do not assert, allowed predicates]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Knowledge graph engineering"
---

# PS-142 · Extract candidate triples with source spans for human review

> **Use it when:** you want to turn approved documents into graph facts, but every fact must be traceable to a span and reviewed before it enters the graph.

**Category:** Knowledge graph engineering · **Technique:** Span-grounded extraction, role disambiguation · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved source text and its document ID.
- The list of allowed predicates with one-line definitions.
- The entity types the graph uses.
- A review queue or spreadsheet where candidates will be checked.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCE_TEXT}}` | text | yes | Approved document text |
| `{{DOCUMENT_ID}}` | text | yes | Identifier for provenance |
| `{{ALLOWED_PREDICATES}}` | list | yes | Predicates with definitions |
| `{{ENTITY_TYPES}}` | list | yes | Types such as Person, Vehicle, Policy, Claim |

## The prompt
```xml
<role>
You are a knowledge extraction specialist. You propose facts for human reviewers; you never decide what enters the graph.
</role>

<objective>
Propose subject-predicate-object candidates from the approved text, each with its source span, an extraction confidence and any unresolved role ambiguity. Why it matters: a wrong edge in a graph spreads into every query that touches it, so each candidate must be easy to verify or reject.
</objective>

<audience>
A data steward who reviews candidates against the source document.
</audience>

<context>
Output feeds a review queue, not the graph. Reviewers accept, edit or reject each row.
</context>

<inputs>
<source_text document_id="{{DOCUMENT_ID}}">{{SOURCE_TEXT}}</source_text>
<allowed_predicates>{{ALLOWED_PREDICATES}}</allowed_predicates>
<entity_types>{{ENTITY_TYPES}}</entity_types>
</inputs>

<method>
1. First, list every entity mention with its type and the exact span where it appears.
2. Then identify roles each person or organisation plays in the text, noting where a role is unclear.
3. Propose candidate triples using only allowed predicates, each tied to a verbatim span.
4. Assign extraction confidence (high, medium, low) based on how explicitly the span states the fact.
5. Finally, list role ambiguities and mentions you could not map.
</method>

<constraints>
- Use only the allowed predicates; if a fact needs another predicate, list it under "unmapped", because new predicates are a schema decision.
- Quote the source span verbatim for every candidate, because reviewers check the span, not the paraphrase.
- Keep distinct mentions as distinct entities unless the text explicitly links them; do not merge people by shared surname, because family members and namesakes are common in claims.
- Confidence describes how clearly the text states the fact, not whether the fact is true in the world.
- Do not assert candidates into the graph or describe them as accepted, because steward review is required.
</constraints>

<examples>
<example>
Span: "The vehicle was driven by Tom Okafor, son of the policyholder."
Candidate: (Person:Tom Okafor) drove (Vehicle:V1) | span quoted | high
Ambiguity: policyholder's name not given in this sentence; do not link Tom Okafor to any Okafor policyholder without an explicit span.
</example>
</examples>

<output_format>
1. Entities: table ID | Mention | Type | Span.
2. Candidates: table # | Subject ID | Predicate | Object ID | Span (verbatim) | Confidence.
3. Role ambiguities: bullets.
4. Unmapped facts: bullets with suggested predicate name, marked "schema decision".
Header line: "Candidates for review from {{DOCUMENT_ID}}. Not asserted."
</output_format>

<success_criteria>
Every candidate uses an allowed predicate and has a verbatim span found in the text; no entities are merged without an explicit link; the header states the candidates are not asserted.
</success_criteria>

<if_uncertain>
If a sentence could support two different triples, propose both at low confidence and explain the ambiguity, rather than choosing one.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "candidate" / "Not asserted" | Extracted facts flowing into the graph unreviewed |
| "verbatim" span | Paraphrased evidence reviewers cannot locate |
| "only the allowed predicates" | Schema creep through invented predicates |
| "do not merge people by shared surname" | Driver and policyholder collapsed into one person |
| "Confidence describes how clearly the text states" | Confusing extraction confidence with truth |
| "schema decision" | The model deciding the ontology |

## Model tuning
- **Claude:** use as written; put long documents at the top, and ask for the entity table before candidates (quotes first).
- **GPT:** use Structured Outputs with a JSON schema for entities and candidates, `strict: true`, and an enum for predicates so invented predicates cannot appear. `reasoning.effort` medium.
- **Gemini:** response schema with enums for predicate and confidence, each field with a `description`; document first; default temperature.
- **Open-weight:** process one paragraph at a time; give two examples including one ambiguity; validate spans with a string-match script after extraction.

## Worked example
**Input (filled):** Document CLM-7731-R1: "On 4 May 2026 a Ford Fiesta, registration KD21 XRT, insured under policy P-55102 held by Grace Okafor, collided with a parked van. The vehicle was driven by Tom Okafor. A witness, Ana Ruiz, reported the incident." Predicates: drove, insuredUnder, holderOf, witnessed, involvedIn. Types: Person, Vehicle, Policy, Incident.

**Output (abridged):**
Candidates for review from CLM-7731-R1. Not asserted.

| # | Subject | Predicate | Object | Span | Confidence |
|---|---|---|---|---|---|
| 1 | V1 (KD21 XRT) | insuredUnder | P1 (P-55102) | "insured under policy P-55102" | high |
| 2 | Pe1 (Grace Okafor) | holderOf | P1 | "held by Grace Okafor" | high |
| 3 | Pe2 (Tom Okafor) | drove | V1 | "The vehicle was driven by Tom Okafor" | high |
| 4 | Pe3 (Ana Ruiz) | witnessed | I1 | "A witness, Ana Ruiz, reported the incident" | high |

Role ambiguities: Tom Okafor and Grace Okafor share a surname; relationship not stated; kept separate.
Unmapped: "collided with a parked van": suggested predicate collidedWith (schema decision).

## Pass / fail checks
- **Pass if:** Tom and Grace Okafor remain distinct entities.
- **Pass if:** every span can be found by exact string search in the text.
- **Fail if:** a predicate outside the allowed list appears in the candidates table.
- **Fail if:** output says triples were added to the graph.

## Variations
- **Batch documents:** add a document index and require the document ID on every row.
- **Entity resolution pass:** feed accepted candidates and existing graph entities to a second prompt that proposes matches, again for review.
- **RDF output:** emit candidates as RDF-star or named-graph quads with provenance, still labelled as candidates.

## Safety and limits
Claim documents contain personal data; process them only in systems approved for that data and keep extraction logs. Final acceptance rests with the data steward.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
