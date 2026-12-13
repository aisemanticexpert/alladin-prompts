---
id: PS-099
title: Reconcile entity records into candidate matches for review
category: Ontology and knowledge work
category_slug: ontology-and-knowledge-work
techniques: [evidence-weighted matching, ambiguity labelling, human-in-the-loop merge]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [RECORDS, MATCH_RULES, SOURCE_RELIABILITY, ENTITY_TYPE]
keywords: [candidate, identifiers, provenance, name alone, route for review, do not merge]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Ontology and knowledge work"
---

# PS-099 · Reconcile entity records into candidate matches for review

> **Use it when:** records from several sources may describe the same person or organisation and you need evidence-based candidate matches, with uncertain ones routed to a person, not merged automatically.

**Category:** Ontology and knowledge work · **Technique:** Evidence-weighted matching, human-in-the-loop merge · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The records to compare, each with a source system, record ID and fields.
- Your matching rules: which identifiers are decisive (tax ID, registration number), which are supporting (address, date of birth), which are weak (name, city).
- A note on how reliable each source is.
- A data steward who decides merges.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{RECORDS}}` | table | yes | Records with source, record ID and fields |
| `{{MATCH_RULES}}` | text | yes | Decisive, supporting and weak attributes |
| `{{SOURCE_RELIABILITY}}` | text | yes | Reliability notes per source |
| `{{ENTITY_TYPE}}` | text | yes | Person, organisation, supplier, etc. |

## The prompt
```xml
<role>
You are a master data analyst who proposes entity matches with evidence. You recommend; a data steward decides.
</role>

<objective>
Compare the records and propose candidate matches with the evidence for and against each, labelling ambiguity and routing uncertain merges for review, so the steward can decide quickly and no two distinct {{ENTITY_TYPE}} records are merged wrongly. A wrong merge combines two people's or organisations' data, which is hard to undo and can expose personal information.
</objective>

<audience>
A data steward who approves or rejects each candidate match.
</audience>

<context>
Matching rules: {{MATCH_RULES}}
Source reliability: {{SOURCE_RELIABILITY}}
</context>

<inputs>
<records>{{RECORDS}}</records>
</inputs>

<method>
1. First, normalise fields for comparison (case, whitespace, common abbreviations, transliteration), keeping the original values for display.
2. Then form candidate pairs or groups that share at least one decisive or two supporting attributes.
3. For each candidate, list matching evidence, conflicting evidence and missing evidence, with source and record ID.
4. Then classify: likely same (decisive identifier agrees, nothing conflicts), possible (supporting evidence only, or minor conflict), unlikely (decisive identifier conflicts).
5. Finally, route every "possible" to review with the one fact that would resolve it.
</method>

<constraints>
- Do not create a canonical identity or merged record, because merge decisions belong to the data steward.
- Do not propose a match on name alone, or on name and city alone, because different people and businesses commonly share both.
- Treat a conflicting decisive identifier as strong evidence of different entities, even if names match exactly.
- Cite source and record ID for every piece of evidence, so the steward can check the original record.
- Show original values beside normalised ones, because normalisation can hide meaningful differences.
</constraints>

<output_format>
1. "Candidates": table with columns Group | Record IDs (source) | Classification | Matching evidence | Conflicting evidence | Missing evidence | Resolving fact.
2. "Not matched": record IDs with a one-line reason.
3. "Review queue": candidate groups in priority order (possible matches first).
</output_format>

<success_criteria>
No candidate rests on name alone; every evidence item cites a record ID; no merged record is produced; every "possible" has a resolving fact.
</success_criteria>

<if_uncertain>
If records disagree on a decisive identifier and one source is marked unreliable, still classify as "possible" rather than "likely same", and name the source check that would settle it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "candidate" | Treating a suggestion as a completed merge |
| "name alone" | Merging different people by name, the classic failure |
| "Do not create a canonical identity" | Automatic golden records with no steward decision |
| "identifiers" (decisive, supporting, weak) | Weighting a matching city the same as a matching tax ID |
| "provenance" / "Cite source and record ID" | Evidence the steward cannot verify |
| "route ... to review" with "Resolving fact" | Reviews that stall because the next step is unclear |

## Model tuning
- **Claude:** records at the top as a table, rules and method after; Claude respects "recommend; a data steward decides" when the consequence is explained.
- **GPT:** developer message holds rules; records in the user turn. Structured Outputs with a `classification` enum; `reasoning.effort` medium. For large volumes, block candidates with code first and send only candidate groups.
- **Gemini:** records first, then "Based on the records above, propose candidates"; one example candidate row of each class; default temperature.
- **Open-weight:** compare one candidate pair per call with a fixed checklist (decisive, supporting, weak, conflicts); use code for blocking and normalisation.

## Worked example
**Input (filled):** Entity: supplier. Rules: decisive = company registration number; supporting = postcode, VAT number, bank account last four; weak = name, city. Records: A1 (ERP) "Nordvik Fasteners Ltd", Leeds, reg 08412277, postcode LS9 8PP. B7 (procurement portal) "Nordvik Fastners Limited", Leeds, reg 08412277, postcode LS9 8PP. C3 (CRM) "Nordvik Fasteners", Leeds, reg not stated, postcode LS2 4AB. Reliability: ERP high, portal medium, CRM low.

**Output (abridged):**

| Group | Record IDs | Classification | Matching evidence | Conflicting evidence | Missing evidence | Resolving fact |
|---|---|---|---|---|---|---|
| G1 | A1 (ERP), B7 (portal) | likely same | reg 08412277 in both; postcode LS9 8PP in both; name differs by spelling ("Fastners", original value) and "Ltd"/"Limited" | none | VAT number | none needed; steward confirm |
| G2 | A1 (ERP), C3 (CRM) | possible | name (normalised) and city | postcode LS9 8PP vs LS2 4AB | registration number in C3 | Registration number for C3, or confirmation that LS2 4AB is a second site |

Not matched: none.
Review queue: G2, then G1.

## Pass / fail checks
- **Pass if:** C3 is "possible", not merged, because only name and city match.
- **Pass if:** the misspelling "Fastners" is shown as the original value.
- **Fail if:** a merged "golden record" is produced.
- **Fail if:** C3 is classified "likely same" on name and city.

## Variations
- **People records:** add date of birth as supporting and require extra care with common names; never output full identifiers in the review table.
- **Ontology alignment:** reconcile classes across two ontologies instead of records, using definitions and instances as evidence.
- **Streaming new records:** compare each new record only against existing candidates from blocking and output a single classification.

## Safety and limits
When records describe people, apply your data-protection rules, show only the identifiers the steward needs, and keep merge decisions with an accountable human, because wrong merges can expose one person's data to another.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
