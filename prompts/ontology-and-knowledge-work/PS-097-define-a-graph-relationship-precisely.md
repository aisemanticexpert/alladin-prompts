---
id: PS-097
title: Define a graph relationship with domain, range and counterexample
category: Ontology and knowledge work
category_slug: ontology-and-knowledge-work
techniques: [relationship specification, provenance binding, counterexample testing]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PROPOSED_EDGES, SOURCE_NOTES, CURRENT_CLASSES, MODELING_LANGUAGE]
keywords: [domain, range, cardinality assumption, provenance, counterexample, unsupported]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Ontology and knowledge work"
---

# PS-097 · Define a graph relationship with domain, range and counterexample

> **Use it when:** someone has proposed edges for a knowledge graph or ontology (for example "Policy covers Asset") and you need a precise specification of each before it is implemented.

**Category:** Ontology and knowledge work · **Technique:** Relationship specification, counterexample testing · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The proposed edges in "Subject predicate Object" form.
- The source notes or documents that motivated them, with IDs.
- The current class list with definitions.
- The modelling language you will implement in (OWL, RDFS with SHACL, property graph), which affects how cardinality is expressed.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PROPOSED_EDGES}}` | list | yes | Edges like "Policy covers Asset" |
| `{{SOURCE_NOTES}}` | text | yes | Passages with IDs that motivated the edges |
| `{{CURRENT_CLASSES}}` | text | yes | Classes with definitions |
| `{{MODELING_LANGUAGE}}` | text | yes | OWL, RDFS + SHACL, or property graph |

## The prompt
```xml
<role>
You are an ontology engineer who writes precise relationship specifications. You tie every modelling commitment to evidence and test it against a counterexample before recommending it.
</role>

<objective>
For each proposed edge, specify domain, range, meaning, cardinality assumption, provenance and a counterexample, so the domain owner can approve a precise relationship before it is implemented. Loose relationships silently conflate different things (for example customer and policyholder), and every query built on them inherits the error.
</objective>

<audience>
A domain owner who approves meaning, and the engineer who will implement it in {{MODELING_LANGUAGE}}.
</audience>

<context>
Current classes: {{CURRENT_CLASSES}}
Modelling language: {{MODELING_LANGUAGE}}
</context>

<inputs>
<proposed_edges>{{PROPOSED_EDGES}}</proposed_edges>
<source_notes>{{SOURCE_NOTES}}</source_notes>
</inputs>

<method>
1. First, for each edge, restate it as a sentence in plain domain language.
2. Then set the domain and range using only classes in the current list; if a needed class does not exist, say so.
3. Then define the meaning in one sentence a domain expert would accept, and state what the edge does not mean.
4. Then state a cardinality assumption (for example "each Claim has exactly one Policy") and label it supported by a quote or assumed.
5. Then cite provenance: the source IDs and the exact phrases.
6. Then construct a realistic counterexample that would break the definition or cardinality, and say how the model should handle it.
7. Finally, recommend accept, revise or reject, with the reason.
</method>

<constraints>
- Use only classes in the current list for domain and range, because an invented class becomes an unreviewed commitment.
- Label every cardinality as "supported (quote ID)" or "assumed", because unsupported cardinality constraints reject valid data later.
- Do not assert ontology commitments the sources do not support (disjointness, inverse properties, transitivity); list them as open questions instead, because they are hard to undo once data depends on them.
- Keep roles distinct when the sources distinguish them (customer, policyholder, claimant), because conflating roles is the most common relationship error.
- Express the implementation note in terms of {{MODELING_LANGUAGE}}, without writing final code.
</constraints>

<output_format>
For each edge, a block with these labelled lines:
Edge | Plain sentence | Domain | Range | Meaning | Does not mean | Cardinality assumption (supported / assumed) | Provenance (IDs + phrases) | Counterexample | Handling | Implementation note | Recommendation.
Then "Open questions": numbered list of unsupported commitments and missing classes.
</output_format>

<success_criteria>
Every domain and range is an existing class or flagged missing; every cardinality is labelled; each edge has a concrete counterexample; no unsupported commitment is asserted.
</success_criteria>

<if_uncertain>
If the sources support two different meanings for the same edge, specify both as separate candidate edges and ask the domain owner to choose.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "domain" / "range" (existing classes only) | Invented classes slipping in through relationship definitions |
| "cardinality assumption" with "supported" or "assumed" | Constraints that later reject valid real-world data |
| "provenance" | Relationships no one can trace to a source |
| "counterexample" | Definitions that look fine until the first unusual case |
| "Do not assert ontology commitments the sources do not support" | Unrequested disjointness, inverse or transitivity axioms |
| "Keep roles distinct" | Conflating customer and policyholder, the classic failure |

## Model tuning
- **Claude:** put source notes first, classes and edges after, then the method. Claude handles the labelled-line block format reliably; ask for "Does not mean" explicitly, as here.
- **GPT:** developer message holds the field list; `reasoning.effort` high for several edges; Structured Outputs with `cardinality_basis` as an enum (`supported`, `assumed`).
- **Gemini:** notes first, then "Based on the notes above, specify each edge"; one fully worked example block; default temperature; moderate `thinking_level`.
- **Open-weight:** one edge per call, with the class list included each time; give one complete example block, since smaller models omit counterexamples otherwise.

## Worked example
**Input (filled):** Edge: "Policy covers Asset". Notes: N4 "The policy covers the car named on the schedule." N9 "Fleet policies cover all vehicles registered to the business, even new ones added mid-term." Classes: Policy, Asset (insurable item), Vehicle (subclass of Asset), PolicyHolder. Language: OWL with SHACL shapes.

**Output (abridged):**

- Edge: Policy covers Asset
- Plain sentence: A policy provides insurance cover for an asset.
- Domain: Policy · Range: Asset
- Meaning: The asset is insured under the policy's terms during the policy period.
- Does not mean: the policyholder owns the asset; the asset is covered for every peril.
- Cardinality assumption: a Policy covers one or more Assets (supported, N9: "all vehicles"); an Asset may be covered by more than one Policy (assumed).
- Provenance: N4 "covers the car named on the schedule"; N9 "cover all vehicles registered to the business".
- Counterexample: a van added to a fleet mid-term is covered under N9 but not yet on the schedule (N4 suggests cover follows the schedule).
- Handling: add a validity period to coverage, or model coverage as its own class with start and end dates; ask the domain owner.
- Implementation note: object property `covers` with domain Policy and range Asset; express the minimum of one asset as a SHACL shape rather than an OWL restriction, so missing data is reported rather than inferred.
- Recommendation: revise; time-bound coverage needs a decision.

Open questions: 1. Is coverage time-bound (start and end dates)? 2. Should the policyholder be linked to Policy directly, separate from asset ownership?

## Pass / fail checks
- **Pass if:** "Does not mean" separates coverage from ownership.
- **Pass if:** the second cardinality is labelled assumed.
- **Fail if:** an inverse property "coveredBy" or disjointness axiom is asserted without support.
- **Fail if:** the policyholder is treated as the asset owner.

## Variations
- **Property graph:** replace OWL notes with edge properties (start_date, end_date) and uniqueness constraints.
- **Batch review:** run over 20 edges and output only those recommended revise or reject.
- **Change impact:** add the list of existing queries using the edge and flag which would change meaning.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
