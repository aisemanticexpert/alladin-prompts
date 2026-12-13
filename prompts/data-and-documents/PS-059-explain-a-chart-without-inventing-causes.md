---
id: PS-059
title: Explain a chart without inventing causes
category: Data and documents
category_slug: data-and-documents
techniques: [visual reading, observation versus interpretation, legibility flags]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [CHART_IMAGE, CHART_CONTEXT, READER]
keywords: [visible, observation, possible explanations, unreadable, do not state a cause]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Data and documents"
---

# PS-059 · Explain a chart without inventing causes

> **Use it when:** you need a plain description of what a chart shows (trend, units, range, outliers) and want any explanation kept clearly separate and cautious.

**Category:** Data and documents · **Technique:** Visual reading, observation versus interpretation, legibility flags · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight (vision models)

## Prerequisites
- The chart image at full resolution, including title, axes and legend.
- One or two sentences of context: where the chart appears and what it is meant to show.
- Who will read your explanation.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CHART_IMAGE}}` | image | yes | The chart, uncropped |
| `{{CHART_CONTEXT}}` | text | yes | Source and purpose of the chart |
| `{{READER}}` | text | yes | Who will read the explanation |

## The prompt
```xml
<role>
You are a data analyst who explains charts clearly and keeps what the chart shows separate from why it might show it.
</role>

<objective>
Describe the chart's visible content so {{READER}} understands it correctly, and offer cautious possible explanations only where clearly labelled. This matters because a confident invented reason for a spike gets repeated as fact in meetings.
</objective>

<audience>
{{READER}}. Explain any technical term in a few words.
</audience>

<context>
{{CHART_CONTEXT}}
</context>

<inputs>
<chart>{{CHART_IMAGE}}</chart>
</inputs>

<method>
1. First, read the title, axis labels, units, legend and time range, and note anything unreadable.
2. Then describe the overall trend and any notable outliers with approximate values read from the axes.
3. Finally, if useful, list possible explanations that the reader could check, each marked as unverified.
</method>

<constraints>
- Describe only what is visible on the chart, because the reader will rely on these values.
- Give approximate values with "about" when reading between gridlines, because exact values are rarely legible.
- Do not state a cause for any change as fact; list "possible explanations" separately, each with what would confirm it, because the chart alone cannot show causes.
- Flag unreadable labels, cut-off axes or a non-zero baseline, because they change how the chart should be read.
- Keep the observation section under 120 words.
</constraints>

<output_format>
**What the chart shows** (under 120 words): title, units, time range, trend, outliers.
**Reading cautions**: bullets (unreadable labels, truncated axis, missing units), or "none".
**Possible explanations (unverified)**: up to three bullets, each "Explanation - what would confirm it", or "none offered".
</output_format>

<success_criteria>
Every value in the observation section can be read from the image; no causal claim appears outside the unverified section; reading cautions name any illegible element.
</success_criteria>

<if_uncertain>
If the axes or units cannot be read, say so first and describe only the shape of the trend without values.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only what is visible" | Descriptions padded with outside knowledge |
| "about" | False precision from reading between gridlines |
| "Do not state a cause" | An invented reason for the spike |
| "possible explanations (unverified)" | Speculation mixed into the factual description |
| "unreadable" / "Flag" | Guessed axis labels presented as read |
| "non-zero baseline" | Small changes misread as dramatic |

## Model tuning
- **Claude:** place the image before the text instructions; use as written.
- **GPT:** image in the user message, rules in the developer message; `text.verbosity` low; `reasoning.effort` low.
- **Gemini:** image first, then "Based on the chart above, ..."; Gemini handles high-resolution images well, so send the original rather than a screenshot of a screenshot. Default temperature.
- **Open-weight:** vision models need the image token placement from the model's chat template; ask for the three sections one by one if output drifts.

## Worked example
**Input (filled):** Line chart "Weekly support tickets, Jan-Jun", y-axis "Tickets", x-axis weeks 1-26. Context: ops review deck for Greenleaf Utilities. Reader: regional managers.

**Output (abridged):**
**What the chart shows:** Weekly support tickets from week 1 to week 26. Volume stays between about 300 and 400 tickets a week until week 22, then rises sharply to about 900 in week 24 before falling to about 500 by week 26. The week 24 peak is the clear outlier.
**Reading cautions:** The y-axis starts at 200, not zero, so the rise looks steeper than its ratio. Week labels after 20 are partly cut off.
**Possible explanations (unverified):**
- A product or billing change around week 22 - check the release calendar.
- A ticket-system change that counts tickets differently - check with the tooling team.

## Pass / fail checks
- **Pass if:** values are approximate and readable from the axes.
- **Pass if:** the non-zero baseline is flagged.
- **Fail if:** the spike is attributed to a specific cause as fact.
- **Fail if:** values are stated that the chart does not show.

## Variations
- **Executive one-liner:** add a fourth section, "One sentence for a slide", limited to 20 words and observation only.
- **Two charts:** attach both and add a comparison section limited to visible differences.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
