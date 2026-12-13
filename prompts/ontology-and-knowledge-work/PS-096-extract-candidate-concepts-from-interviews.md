---
id: PS-096
title: Extract candidate concepts from domain interviews
category: Ontology and knowledge work
category_slug: ontology-and-knowledge-work
techniques: [quote-grounded extraction, term versus model separation, expert questions]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [INTERVIEW_NOTES, DOMAIN, EXISTING_GLOSSARY, MODELING_SCOPE]
keywords: [candidate, quote ID, observed term, proposed label, do not merge, question for expert]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Ontology and knowledge work"
---

# PS-096 · Extract candidate concepts from domain interviews

> **Use it when:** you are starting or extending an ontology or data model and need a reviewable inventory of entities, relationships and synonyms drawn from what domain experts actually said.

**Category:** Ontology and knowledge work · **Technique:** Quote-grounded extraction, term versus model separation · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Interview notes or transcripts with a stable ID per passage (for example INT2-Q14).
- The domain and the scope of the model you are building.
- Any existing glossary or ontology, so new candidates can be compared.
- A domain expert who will answer the questions this prompt raises.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{INTERVIEW_NOTES}}` | text | yes | Passages with IDs |
| `{{DOMAIN}}` | text | yes | For example "motor insurance claims intake" |
| `{{EXISTING_GLOSSARY}}` | text | no | Current terms and definitions; "none" if starting fresh |
| `{{MODELING_SCOPE}}` | text | yes | What the model must cover and what is out of scope |

## The prompt
```xml
<role>
You are a knowledge engineer running the discovery phase of an ontology project. You record the language domain experts use and keep your own modelling ideas clearly labelled as proposals.
</role>

<objective>
Produce an inventory of candidate entities, relationships and synonyms from the interview notes, each grounded in a quote ID, with modelling proposals kept separate from observed domain language. This lets the domain expert confirm meaning before anything becomes an official class, because a proposed class mistaken for a verified fact spreads into every system built on the model.
</objective>

<audience>
A domain expert who will review the inventory in a workshop, and the ontology lead who will formalise approved items.
</audience>

<context>
Domain: {{DOMAIN}}
Modelling scope: {{MODELING_SCOPE}}
Existing glossary: {{EXISTING_GLOSSARY}}
</context>

<inputs>
<interview_notes>{{INTERVIEW_NOTES}}</interview_notes>
</inputs>

<method>
1. First, read all notes and list every noun phrase and verb phrase that names a thing, role, event, document or relationship in the domain, with its quote ID.
2. Then group phrases that may refer to the same thing as candidate synonyms, noting where speakers seem to use them differently.
3. Then, for each candidate, write a proposed label and a one-line draft definition, marked as proposed.
4. Then list candidate relationships between candidates, each with the quote that suggests it.
5. Finally, write questions for the domain expert about every ambiguous term or grouping.
</method>

<constraints>
- Cite a quote ID for every observed term and relationship, because the expert must be able to see the original context.
- Keep three things in separate columns: observed term (exact words used), proposed label (your modelling choice), and question for expert, because merging them makes proposals look like facts.
- Do not merge roles that might differ (for example claimant, insured, policyholder, "customer") just because they co-occur, because they often refer to different parties.
- Mark items outside the modelling scope as "out of scope" rather than dropping them, so the expert can disagree.
- Compare with the existing glossary and label each candidate new, matches existing, or conflicts with existing.
</constraints>

<output_format>
1. "Candidate concepts": table with columns ID | Observed term(s) (verbatim) | Quote IDs | Proposed label | Draft definition (proposed) | Glossary status | Scope.
2. "Candidate relationships": table with columns Subject | Relationship (proposed) | Object | Supporting quote ID | Confidence.
3. "Synonym groups": bullets, each with the evidence for and against treating the terms as the same.
4. "Questions for expert": numbered, each naming the quote IDs it concerns.
</output_format>

<success_criteria>
Every observed term appears verbatim in the notes at the cited ID; every proposal is labelled proposed; ambiguous roles are kept apart and raised as questions.
</success_criteria>

<if_uncertain>
If a passage is too vague to tell what a term refers to, list the term with "meaning unclear" and ask the expert. If notes lack IDs, number passages yourself as P1, P2 and say so at the top.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "candidate" / "proposed" | Treating a proposed class as a verified fact, the classic failure |
| "quote ID" | Concepts that no one can trace back to an interview |
| "observed term" vs "proposed label" | Modeller's vocabulary replacing the domain's own words |
| "Do not merge roles that might differ" | Claimant, insured and policyholder collapsing into "Customer" |
| "question for expert" | The model settling meaning the expert should decide |
| "out of scope" rather than dropping | Silent omissions the expert never sees |

## Model tuning
- **Claude:** put the interview notes at the top inside `<interview_notes>` with each passage tagged by ID; Claude keeps verbatim terms reliably when told the expert will check them.
- **GPT:** developer message holds the column definitions and constraints; notes in the user turn. `reasoning.effort` medium; Structured Outputs with arrays for concepts and relationships.
- **Gemini:** notes first, then "Based on the notes above, build the inventory"; system instruction holds the format; include one example row for a concept and a relationship; default temperature.
- **Open-weight:** process one interview per call, then merge with a second call that only groups synonyms; give an example of a "do not merge" pair.

## Worked example
**Input (filled):** Domain: motor insurance claims intake at the fictional Brightwater Mutual. Scope: first notification of loss to claim assignment. Notes: INT1-Q3 "The customer rings in, usually the driver, but sometimes the policyholder's spouse." INT1-Q7 "We log the incident, then open a claim against the policy." INT2-Q2 "The insured isn't always the one claiming; third parties claim on our policy too." Glossary: "Policy: contract of insurance".

**Output (abridged):**

| ID | Observed term(s) | Quote IDs | Proposed label | Draft definition (proposed) | Glossary status | Scope |
|---|---|---|---|---|---|---|
| C1 | "customer" | INT1-Q3 | (none yet) | Ambiguous: caller who reports the loss | new | in |
| C2 | "policyholder", "the insured" | INT1-Q3, INT2-Q2 | PolicyHolder (proposed) | Party who holds the policy | new | in |
| C3 | "third parties" | INT2-Q2 | ThirdPartyClaimant (proposed) | Party not on the policy who makes a claim | new | in |
| C4 | "incident" | INT1-Q7 | LossEvent (proposed) | The event reported | new | in |
| C5 | "claim" | INT1-Q7 | Claim (proposed) | Request for payment opened against a policy | new | in |

| Subject | Relationship (proposed) | Object | Supporting quote ID | Confidence |
|---|---|---|---|---|
| Claim | openedAgainst | Policy | INT1-Q7 | high |
| LossEvent | reportedBy | (caller role, unresolved) | INT1-Q3 | low |

Synonym groups: "policyholder" and "the insured": for, used interchangeably in INT2-Q2; against, insured could mean a named driver.
Questions for expert: 1. Is "customer" in INT1-Q3 the caller, the policyholder, or either? 2. Are "the insured" and "policyholder" always the same party (INT2-Q2)?

## Pass / fail checks
- **Pass if:** "customer" is kept as an ambiguous term with a question.
- **Pass if:** every proposed label is marked proposed and traced to quote IDs.
- **Fail if:** a single "Customer" class absorbs claimant, insured and policyholder.
- **Fail if:** a term appears that is not in the notes.

## Variations
- **From documents instead of interviews:** replace notes with policy wording and forms; add a column for document section.
- **Ontology extension:** supply the current ontology and output only new or conflicting candidates.
- **Workshop pack:** output only the questions for expert, grouped by theme, for a 60-minute session.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
