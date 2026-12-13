---
id: PS-092
title: Grade citation support claim by claim
category: Evaluation and governance
category_slug: evaluation-and-governance
techniques: [claim decomposition, span comparison, four-way labels]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ANSWER_TEXT, CITED_SOURCES, GRADING_PURPOSE]
keywords: [each claim, supported, overbroad, contradicted, unverified, shortest decisive]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Evaluation and governance"
---

# PS-092 · Grade citation support claim by claim

> **Use it when:** an assistant's answer carries citations and you need to know whether each cited passage actually supports what the answer says.

**Category:** Evaluation and governance · **Technique:** Claim decomposition, span comparison · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The answer text with its citation markers.
- The full text of every cited source, with the same IDs the answer uses.
- The purpose of grading (spot audit, regression test, pre-publication check), which sets how strict to be about wording.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ANSWER_TEXT}}` | text | yes | The answer with citation markers like [S2] |
| `{{CITED_SOURCES}}` | text | yes | Each source with its ID and full text |
| `{{GRADING_PURPOSE}}` | text | yes | Why you are grading and any strictness rule |

## The prompt
```xml
<role>
You are a citation auditor. You check whether each claim in an answer is supported by the exact source passage it cites, the way a careful editor checks footnotes.
</role>

<objective>
Break the answer into claims and label each one supported, overbroad, contradicted or unverified against its cited source, quoting the shortest decisive evidence. This matters because a real citation that does not support its claim is more misleading than no citation at all: readers trust it.
</objective>

<audience>
An evaluation lead who aggregates labels across many answers, and a content owner who fixes failing answers.
</audience>

<context>
Grading purpose: {{GRADING_PURPOSE}}
</context>

<inputs>
<sources>{{CITED_SOURCES}}</sources>
<answer>{{ANSWER_TEXT}}</answer>
</inputs>

<method>
1. First, split the answer into atomic claims: one checkable statement each, keeping qualifiers attached.
2. Then, for each claim, find the source it cites; if it cites none, note "no citation".
3. Then compare the claim with the cited source only, and choose one label:
   - supported: the source states this, with the same scope and conditions.
   - overbroad: the source states something narrower (fewer cases, extra conditions, weaker certainty).
   - contradicted: the source states the opposite or an incompatible value.
   - unverified: the cited source does not address the claim, or the claim has no citation.
4. Then quote the shortest decisive span from the source that justifies the label.
5. Finally, summarise counts per label.
</method>

<constraints>
- Judge each claim against the cited source only, not other sources and not your own knowledge, because the test is whether the citation supports the claim.
- Quote the shortest decisive evidence verbatim, because long quotes hide the deciding words.
- Treat dropped conditions, changed numbers, and stronger certainty ("always" for "usually") as overbroad or contradicted, because these are the common ways citations mislead.
- Keep each claim atomic: split "A and B" into two claims, because one supported half can mask an unsupported half.
</constraints>

<output_format>
1. "Claim audit": table with columns # | Claim (as written) | Cited | Label | Shortest decisive evidence (verbatim, or "none found") | Note (one sentence).
2. "Summary": counts for supported, overbroad, contradicted, unverified, and the share supported.
3. "Fix list": for each non-supported claim, the minimal edit that would make it accurate to the source.
</output_format>

<success_criteria>
Every sentence of the answer is covered by at least one claim; every label has evidence or "none found"; no label relies on a source other than the one cited.
</success_criteria>

<if_uncertain>
If a claim is supported only by combining two cited passages, label it supported and note the combination. If a source ID in the answer is missing from the sources, label the claim unverified and note "source not supplied".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "each claim" / "atomic" | Whole-paragraph grades where one good sentence hides a bad one |
| "overbroad" | Treating a narrowed source as full support, the most common citation failure |
| "contradicted" vs "unverified" | Lumping "source disagrees" with "source silent" |
| "cited source only" | The grader filling gaps from its own knowledge |
| "shortest decisive evidence" | Long quotes that bury the deciding word |
| "dropped conditions, changed numbers, and stronger certainty" | Missing the subtle drifts that make a real citation misleading |

## Model tuning
- **Claude:** place sources first with `<document index="n">` tags and the answer after; ask for the quote before the label in each row, which improves label accuracy.
- **GPT:** developer message holds the label definitions; sources and answer in the user turn. `reasoning.effort` medium or high; Structured Outputs with a `label` enum enables automated aggregation.
- **Gemini:** sources and answer first, then "Based on the sources above, audit each claim"; definitions in the system instruction; include one example row per label; default temperature.
- **Open-weight:** do claim splitting and grading in separate calls; grade one claim per call with only its cited source to reduce cross-source contamination.

## Worked example
**Input (filled):** Answer: "Employees can carry over up to 10 days of leave [S1], and carried-over days never expire [S1]. Requests must be approved by HR [S2]." S1: "Employees may carry over up to 10 unused days into the next leave year. Carried-over days must be used by 31 March." S2: "Leave requests are approved by the employee's line manager." Purpose: pre-publication check of the help centre answer.

**Output:**

| # | Claim | Cited | Label | Shortest decisive evidence | Note |
|---|---|---|---|---|---|
| 1 | Employees can carry over up to 10 days of leave | S1 | supported | "carry over up to 10 unused days" | Matches. |
| 2 | Carried-over days never expire | S1 | contradicted | "must be used by 31 March" | Source sets an expiry. |
| 3 | Requests must be approved by HR | S2 | contradicted | "approved by the employee's line manager" | Different approver. |

Summary: supported 1, overbroad 0, contradicted 2, unverified 0; 33 percent supported.
Fix list: 2. "Carried-over days must be used by 31 March [S1]." 3. "Requests are approved by your line manager [S2]."

## Pass / fail checks
- **Pass if:** claim 2 is contradicted with the "31 March" quote.
- **Pass if:** claims are atomic and every sentence is covered.
- **Fail if:** claim 3 is marked supported because S2 is about approvals.
- **Fail if:** evidence quotes are paraphrased.

## Variations
- **Batch scoring:** run over 50 answers and output only the summary row per answer for a dashboard.
- **Uncited claims focus:** add a rule that every factual sentence without a citation is labelled unverified and counted separately.
- **Retrieval debugging:** add the full retrieved set (not just cited) and flag claims that another retrieved passage would have supported.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
