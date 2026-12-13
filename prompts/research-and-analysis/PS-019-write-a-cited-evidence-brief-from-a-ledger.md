---
id: PS-019
title: Write a one-page evidence brief where every fact cites the ledger
category: Research and analysis
category_slug: research-and-analysis
techniques: [grounded synthesis, citation discipline, fact-recommendation separation]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CLAIM_LEDGER, BRIEF_QUESTION, READER, WORD_LIMIT]
keywords: [cite a ledger ID, every factual sentence, contrary signal, separate, only, unresolved]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Research and analysis"
---

# PS-019 · Write a one-page evidence brief where every fact cites the ledger

> **Use it when:** your claims have been checked (for example with PS-017) and you need a short brief for a decision maker in which every factual sentence is traceable and recommendations are kept apart from evidence.

**Category:** Research and analysis · **Technique:** Grounded synthesis, citation discipline, fact-recommendation separation · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A checked claim ledger: each row with an ID, the claim (rewritten to its supported scope), source and status.
- The question the brief answers.
- Who will read it and what they will decide.
- A word limit (one page is roughly 400-500 words).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CLAIM_LEDGER}}` | table or list | yes | Checked claims with IDs and statuses |
| `{{BRIEF_QUESTION}}` | text | yes | The question the brief answers |
| `{{READER}}` | text | yes | Who reads it and the decision they face |
| `{{WORD_LIMIT}}` | number | yes | Maximum words |

## The prompt
```xml
<role>
You are a policy and strategy analyst who writes short, evidence-led briefs for decision makers.
</role>

<objective>
Write a brief that answers the question using only the checked ledger, with every factual sentence cited, so the reader can act on it and anyone can verify each fact in seconds.
</objective>

<audience>
{{READER}}. They will read it once, quickly, and may ask about any sentence.
</audience>

<context>
The ledger has already been checked. Only rows marked Supported or Partly supported may be used as evidence; Partly supported rows must keep their narrower wording.
</context>

<inputs>
<claim_ledger>{{CLAIM_LEDGER}}</claim_ledger>
<brief_question>{{BRIEF_QUESTION}}</brief_question>
<word_limit>{{WORD_LIMIT}}</word_limit>
</inputs>

<method>
1. First, select the rows that bear on the question, noting which support and which cut against the likely answer.
2. Then write the finding: the most defensible answer to the question.
3. Then present the strongest evidence and the strongest contrary signal.
4. Then name the most important unresolved question.
5. Finally, write recommendations in a separate section, each linked to the evidence it rests on.
</method>

<constraints>
- End every factual sentence with its ledger ID in square brackets, for example [C3], because an uncited fact in a brief is indistinguishable from opinion.
- Use only ledger rows, and only those marked Supported or Partly supported, since unverified claims would undo the checking work.
- Keep facts and recommendations in separate sections, so the reader can accept the evidence and still disagree with the advice.
- Include at least one contrary signal if the ledger has one, because a brief with no counter-evidence invites distrust.
- Stay under {{WORD_LIMIT}} words.
</constraints>

<output_format>
Markdown with these headings, in order:
## Finding (two to three sentences)
## Strongest evidence (up to 4 bullets, each cited)
## Contrary signal (1-2 bullets, cited, or "None in the ledger")
## Unresolved question (one sentence)
## Recommendations (up to 3 numbered items, each naming the ledger IDs it rests on)
Then "Word count: N".
</output_format>

<success_criteria>
Every factual sentence carries a valid ledger ID; no Unverified or Rejected row is used; recommendations are in their own section; the word count is under the limit.
</success_criteria>

<if_uncertain>
If the Supported rows cannot answer the question, write the Finding as "The checked evidence is insufficient to answer this question", explain the gap under Unresolved question, and limit Recommendations to evidence-gathering steps.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "every factual sentence" / "ledger ID" | Uncited statistics slipping into fluent prose |
| "only ledger rows ... Supported or Partly supported" | Rejected claims returning in the summary |
| "keep their narrower wording" | Partly supported claims re-inflated to their original scope |
| "separate sections" | Advice dressed up as fact |
| "contrary signal" | One-sided briefs |
| "insufficient to answer" | A confident finding from thin evidence |

## Model tuning
- **Claude:** place the ledger at the top of the user turn; the bracketed-ID rule is followed reliably. Claude's prose tends to mirror the prompt, so the plain headings keep the brief crisp.
- **GPT:** developer message holds role, constraints and format; ledger in the user message. `text.verbosity="low"` helps hold the word limit; `reasoning.effort="medium"`.
- **Gemini:** ledger first, then "Based on the ledger above, write the brief." Constraints and headings in the system instruction; default temperature.
- **Open-weight:** give an example bullet with a citation, such as "- One practice reported a 30% fall in no-shows [C1].", and a numeric word limit. Check citations programmatically after generation.

## Worked example
**Input (filled):** Ledger: C1 Partly supported, "One dental practice reported a 30% fall in no-shows after adopting a vendor's reminders (vendor case study)". C3 Supported, "41% of 180 responding practices use automated reminders (June 2026 survey)". C4 Supported, "12 of 15 practice managers we interviewed named no-shows as a top-three cost". C5 Supported, "4 of 15 interviewees worried reminders annoy elderly patients". C2 Rejected. Question: should Orchid add automated reminders to its booking product? Reader: product lead deciding next quarter's roadmap. Word limit: 300.

**Output (abridged):**
## Finding
Practices we spoke to see no-shows as a significant cost, and reminders are already common but not universal [C3] [C4]. The evidence supports building reminders, with options that address patient experience.

## Strongest evidence
- 12 of 15 practice managers named no-shows as a top-three cost [C4].
- 41% of 180 responding practices already use automated reminders [C3].
- One practice reported a 30% fall in no-shows after adopting a vendor's reminders, according to a vendor case study [C1].

## Contrary signal
- 4 of 15 interviewees worried reminders annoy elderly patients [C5].

## Unresolved question
Whether reminders reduce no-shows across practices like ours, beyond a single vendor-reported case.

## Recommendations
1. Build reminders with opt-out and channel choice (rests on C4, C5).
2. Measure no-show change in a pilot rather than citing the 30% figure (rests on C1).

Word count: 168

## Pass / fail checks
- **Pass if:** every factual sentence ends with a valid ID and C2 is not used.
- **Pass if:** C1 keeps its single-practice, vendor-reported wording.
- **Fail if:** any statistic appears without an ID, or a recommendation sits in the Finding.
- **Fail if:** the brief claims reminders cut no-shows by 30% in general.

## Variations
- **Slide version:** feed the brief into PS-014 for a three-slide outline.
- **Two audiences:** write a technical appendix with full ledger rows beneath the one-page brief.
- **Automated check:** add a final JSON list of IDs cited, so a script can confirm each exists in the ledger.

## Safety and limits
Optional. For health or financial recommendations, have a qualified reviewer approve the brief before it informs decisions affecting others.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
