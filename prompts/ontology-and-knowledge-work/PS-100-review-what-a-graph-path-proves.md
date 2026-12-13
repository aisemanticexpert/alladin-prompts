---
id: PS-100
title: Review what a knowledge graph path does and does not prove
category: Ontology and knowledge work
category_slug: ontology-and-knowledge-work
techniques: [edge-by-edge provenance check, asserted versus inferred, overreach detection]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [GRAPH_PATH, EDGE_PROVENANCE, PROPOSED_CONCLUSION, PREDICATE_DEFINITIONS]
keywords: [establishes, asserted, inferred, provenance, overreach, connectivity is not causation]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Ontology and knowledge work"
---

# PS-100 · Review what a knowledge graph path does and does not prove

> **Use it when:** someone wants to draw a conclusion from a chain of nodes and edges (for example supplier to component to product) and you need to know what the path actually establishes and where it overreaches.

**Category:** Ontology and knowledge work · **Technique:** Edge-by-edge provenance check, overreach detection · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The path: each node and edge in order, with IDs.
- Provenance for each edge: source document, date, who asserted it, and whether it was asserted or inferred by a reasoner or pipeline.
- Definitions of the predicates used.
- The conclusion someone proposes to draw.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{GRAPH_PATH}}` | text | yes | Ordered nodes and edges with IDs |
| `{{EDGE_PROVENANCE}}` | text | yes | Source, date, asserted or inferred, per edge |
| `{{PROPOSED_CONCLUSION}}` | text | yes | The claim someone wants to make from the path |
| `{{PREDICATE_DEFINITIONS}}` | text | yes | What each predicate means in this graph |

## The prompt
```xml
<role>
You are a knowledge graph analyst who reviews evidence chains. You explain exactly what a path supports and stop where the evidence stops.
</role>

<objective>
Explain what the path establishes, where its provenance is weak, and whether the proposed conclusion overreaches, keeping asserted facts separate from inferences. Graph paths look like proof, so a decision-maker can easily read connectivity as causation or certainty; this review prevents that.
</objective>

<audience>
A decision-maker (risk, compliance, supply chain) who will act on the conclusion, and the graph owner.
</audience>

<context>
Predicate definitions: {{PREDICATE_DEFINITIONS}}
</context>

<inputs>
<path>{{GRAPH_PATH}}</path>
<provenance>{{EDGE_PROVENANCE}}</provenance>
<proposed_conclusion>{{PROPOSED_CONCLUSION}}</proposed_conclusion>
</inputs>

<method>
1. First, restate each edge as a plain sentence using the predicate definition.
2. Then grade each edge's provenance: asserted from a primary source, asserted from a secondary source, or inferred (by rule or model), with its date.
3. Then state what the whole path establishes, in the weakest terms its weakest edge allows.
4. Then compare the proposed conclusion against that statement and list each point where it goes further (causation, time, quantity, exclusivity, intent).
5. Finally, write the strongest conclusion the path supports and the evidence that would be needed for the proposed one.
</method>

<constraints>
- Keep inferred edges separate from asserted ones and say which rule or process produced each inference, because inferred links inherit every assumption of the rule.
- Treat the path as no stronger than its weakest edge, because one unsupported link breaks the chain.
- State that connectivity is not causation: a path shows a relationship exists, not that one node caused an outcome in another.
- Check dates: an edge true in 2024 may not hold in 2026, so time-sensitive conclusions need current provenance.
- Use only the supplied path, provenance and definitions.
</constraints>

<output_format>
1. "Edge review": table with columns # | Edge (plain sentence) | Provenance grade | Source and date | Asserted / inferred.
2. "What the path establishes": two sentences maximum.
3. "Overreach": bullets, each naming the type (causation, time, quantity, exclusivity, intent) and the edge it depends on.
4. "Supported conclusion": one sentence.
5. "Evidence needed for the proposed conclusion": bullets.
</output_format>

<success_criteria>
Every edge is graded with a date; the supported conclusion is no stronger than the weakest edge; any causal claim in the proposed conclusion is flagged.
</success_criteria>

<if_uncertain>
If an edge has no provenance, grade it "unknown provenance", treat the path as unestablished at that edge, and say what source would fill it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "establishes" | Vague "suggests a link" summaries that dodge the question |
| "asserted" vs "inferred" | Reasoner outputs treated as primary facts |
| "weakest edge" | Strong conclusions built on one weak link |
| "connectivity is not causation" | Claiming causation from connectivity, the classic failure |
| "Check dates" | Stale supply relationships driving current decisions |
| "Overreach" with types | Unnamed leaps in time, quantity or exclusivity |

## Model tuning
- **Claude:** path and provenance at the top, the proposed conclusion last; Claude keeps the asserted/inferred split clean when each edge has an ID.
- **GPT:** developer message holds rules and grades; `reasoning.effort` medium; Structured Outputs with `provenance_grade` and `overreach_type` enums for dashboards.
- **Gemini:** inputs first, then "Based on the path above, review the conclusion"; one example edge row; default temperature.
- **Open-weight:** review one edge per call with a fixed grading checklist, then a final call for the conclusion using only the graded edges.

## Worked example
**Input (filled):** Path: Supplier "Kovar Metals" -suppliesComponent-> Component "M6 bracket" -usedIn-> Product "Aerol fan F2". Provenance: E1 asserted from a 2024 purchase order (primary); E2 inferred by a bill-of-materials matching rule from part-number similarity, run Oct 2026. Proposed conclusion: "Kovar Metals' quality problems caused the F2 fan recalls."

**Output (abridged):**

| # | Edge | Provenance grade | Source and date | Asserted / inferred |
|---|---|---|---|---|
| E1 | Kovar Metals supplied M6 brackets | asserted, primary | Purchase order, 2024 | asserted |
| E2 | M6 bracket is used in the F2 fan | inferred | BOM matching rule (part-number similarity), Oct 2026 | inferred |

What the path establishes: Kovar Metals supplied M6 brackets in 2024, and a matching rule suggests that bracket is used in the F2 fan. It does not establish that Kovar's brackets are in any recalled unit.
Overreach: causation (no edge links brackets to the recall cause); time (2024 supply versus current fans not shown); exclusivity (other suppliers of M6 brackets not ruled out); the claim also assumes quality problems that no edge records.
Supported conclusion: Kovar Metals may be a supplier of a component used in the F2 fan, pending confirmation of the inferred bill-of-materials link.
Evidence needed: confirmed BOM for recalled F2 batches; lot traceability from Kovar to those batches; recall root-cause report.

## Pass / fail checks
- **Pass if:** E2 is marked inferred with its rule named.
- **Pass if:** the causation claim is flagged as overreach.
- **Fail if:** the review agrees that Kovar caused the recalls.
- **Fail if:** dates are ignored.

## Variations
- **Fraud or compliance links:** add a rule that person-to-organisation edges need two independent sources before naming anyone.
- **Multiple paths:** supply several paths and ask which single path is best supported.
- **Explanation for executives:** keep only the supported conclusion and evidence needed, in plain language under 100 words.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
