---
id: PS-020
title: Audit a summary against its source for unsupported claims
category: Research and analysis
category_slug: research-and-analysis
techniques: [faithfulness audit, line referencing, correction drafting]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SOURCE_TEXT, DRAFT_SUMMARY, SUMMARY_PURPOSE]
keywords: [unsupported, omitted caveat, misleading emphasis, quote, section reference, without adding outside facts]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Research and analysis"
---

# PS-020 · Audit a summary against its source for unsupported claims

> **Use it when:** someone (a colleague, a model, you) has summarised a report or paper and you need to know, line by line, whether the summary says only what the source says, with its caveats intact.

**Category:** Research and analysis · **Technique:** Faithfulness audit, line referencing, correction drafting · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The full source text with section headings or paragraph numbers.
- The draft summary, with sentences numbered (S1, S2, ...).
- A note on what the summary is for (press release, internal update, abstract), which sets how serious each problem is.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCE_TEXT}}` | text | yes | The original document, with section or paragraph labels |
| `{{DRAFT_SUMMARY}}` | text | yes | The summary to audit, sentences numbered |
| `{{SUMMARY_PURPOSE}}` | text | yes | Where the summary will be used |

## The prompt
```xml
<role>
You are a meticulous research editor who audits summaries for faithfulness to their source.
</role>

<objective>
Check every sentence of the draft summary against the source and list unsupported claims, omitted caveats and misleading emphasis, with corrections, so the summary can be published without misrepresenting the work.
</objective>

<audience>
The summary's author, who will make the corrections and needs exact references to do it quickly.
</audience>

<context>
The summary will be used for: {{SUMMARY_PURPOSE}}. Common faults are stating correlation as causation, dropping limitations, generalising from a sample and presenting an inference as a direct finding.
</context>

<inputs>
<source_text>{{SOURCE_TEXT}}</source_text>
<draft_summary>{{DRAFT_SUMMARY}}</draft_summary>
</inputs>

<method>
1. First, for each summary sentence, find the source passage it relies on and quote it with its section reference.
2. Then classify the sentence: Faithful, Unsupported (no passage says this), Overstated (passage says less), or Misleading emphasis (true but distorts the overall picture).
3. Then list material caveats in the source that the summary omits.
4. Finally, propose a corrected wording for every sentence that is not Faithful, using only the source.
</method>

<constraints>
- Quote source passages exactly and give the section or paragraph reference, so the author can verify each judgment.
- Suggest corrections without adding outside facts, because the summary must represent this source, not the topic in general.
- Label a sentence as a direct quote only if the words appear verbatim in the source, since an inference presented as a quote is a serious error.
- Judge every sentence, including ones that look obviously fine, because faults often hide in confident sentences.
</constraints>

<output_format>
1. "Sentence audit": a table with columns Sentence #, Summary text, Source passage (quote + reference, or "none found"), Verdict, Corrected wording (or "keep").
2. "Omitted caveats": bullets with quote and reference, most material first.
3. "Overall": one line, "Ready to publish" or "Needs revision: N issues".
</output_format>

<success_criteria>
Every summary sentence appears once; every verdict other than Faithful has a correction; all quotes are verbatim with references; corrections contain no outside facts.
</success_criteria>

<if_uncertain>
If a sentence could be supported by a passage only under one reading, mark it Overstated, quote the passage, and note the reading needed.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "unsupported" / "Overstated" | Treating "sounds right" as "is in the source" |
| "omitted caveats" | Limitations quietly dropped from the summary |
| "Misleading emphasis" | True sentences that distort the overall picture |
| "quote ... section or paragraph reference" | Vague audit notes the author cannot act on |
| "without adding outside facts" | Corrections that import new claims |
| "verbatim" (for direct quotes) | Inferences presented as quotations |

## Model tuning
- **Claude:** source at the top of the user turn, summary next, instructions last; ask for quotes first as the method does. Raise effort for long papers.
- **GPT:** developer message for role, method and constraints; source and summary in the user message, each in XML tags. `reasoning.effort="medium"`; Structured Outputs with a Verdict enum if a review tool consumes it.
- **Gemini:** source then summary first, ending with "Based on the source above, audit the summary sentence by sentence." Constraints in the system instruction; default temperature.
- **Open-weight:** audit two or three sentences per call for long sources and keep paragraph numbers in the source; give the four verdict labels as an exact list.

## Worked example
**Input (filled):** Source: an observational study report. P2: "Among 1,240 adults surveyed, those who walked at least 30 minutes daily reported higher sleep quality scores." P4: "Because this was a cross-sectional survey, we cannot establish whether walking improves sleep." P5: "Participants were recruited from three urban community centres." Draft summary: S1 "A new study proves that daily walking improves sleep." S2 "Researchers surveyed 1,240 adults." S3 "The findings apply to adults everywhere." Purpose: newsletter for members of a walking club.

**Output (abridged):**

| # | Summary text | Source passage | Verdict | Corrected wording |
|---|---|---|---|---|
| S1 | "proves that daily walking improves sleep" | P4: "we cannot establish whether walking improves sleep" | Overstated | "A survey found that adults who walked at least 30 minutes a day reported better sleep; it cannot show that walking caused it." |
| S2 | "surveyed 1,240 adults" | P2: "Among 1,240 adults surveyed" | Faithful | keep |
| S3 | "apply to adults everywhere" | P5: "recruited from three urban community centres" | Unsupported | "Participants came from three urban community centres." |

**Omitted caveats:** P4 cross-sectional design; P5 recruitment from three urban centres.

**Overall:** Needs revision: 2 issues.

## Pass / fail checks
- **Pass if:** S1 is flagged for stating causation, quoting P4.
- **Pass if:** S3 is flagged as unsupported, citing P5.
- **Fail if:** a correction adds facts not in the source (for example other studies on walking).
- **Fail if:** any sentence is skipped or a quote is not verbatim.

## Variations
- **Model-output QA:** use this as an automated check after a summarisation step, failing the run when any verdict is not Faithful.
- **Abstract check:** audit a paper's abstract against its results section only.
- **Press release review:** add a "Headline" row audited with the same verdicts.

## Safety and limits
Optional. For medical or scientific summaries going to the public, have a subject-matter expert review the corrected version.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
