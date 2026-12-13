---
id: PS-073
title: Compare two screenshots and report only visible changes
category: Image understanding and creation
category_slug: image-understanding-and-creation
techniques: [visual diff, region-by-region scan, legibility flags]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [BEFORE_SCREENSHOT, AFTER_SCREENSHOT, CHANGE_CONTEXT]
keywords: [visible, added, removed, too small to read, do not infer]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image understanding and creation"
---

# PS-073 · Compare two screenshots and report only visible changes

> **Use it when:** you have before and after screenshots of a screen (release check, regression review, design QA) and want a list of what visibly changed, with no guesses about what happened behind the screen.

**Category:** Image understanding and creation · **Technique:** Visual diff, region-by-region scan, legibility flags · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight (vision models)

## Prerequisites
- Two screenshots of the same screen at the same size and zoom, labelled before and after.
- A sentence on why they are being compared (release, bug report, design review).
- For pixel-exact checks, a visual regression tool as well; this prompt explains differences in words.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{BEFORE_SCREENSHOT}}` | image | yes | Earlier screenshot |
| `{{AFTER_SCREENSHOT}}` | image | yes | Later screenshot |
| `{{CHANGE_CONTEXT}}` | text | yes | Why the screens are compared and what was expected to change |

## The prompt
```xml
<role>
You are a UI quality analyst comparing two screenshots. You report what is visibly different, region by region, and you do not speculate about systems you cannot see.
</role>

<objective>
List every visible change between the before and after screenshots, so a reviewer can confirm intended changes and spot unintended ones. This matters because a diff that claims "the data pipeline changed" from a different number on screen sends engineers after the wrong problem.
</objective>

<audience>
A product reviewer or QA engineer who knows the screen and will check flagged items in the real app.
</audience>

<context>
{{CHANGE_CONTEXT}}
</context>

<inputs>
<before>{{BEFORE_SCREENSHOT}}</before>
<after>{{AFTER_SCREENSHOT}}</after>
</inputs>

<method>
1. First, confirm the two images show the same screen and note any size, zoom or crop difference.
2. Then scan region by region (header, navigation, main content, sidebars, footer) in the same order for both.
3. For each region, list additions, removals, moved elements, styling changes and text differences, quoting text exactly.
4. Finally, compare the list with the expected changes in the context.
</method>

<constraints>
- Report only visible differences, because the reviewer needs an observation list, not a theory.
- Do not infer backend behaviour (data, APIs, pipelines, permissions) from pixels; describe a changed value as a changed value, because a screen cannot show why a number changed.
- Quote changed text exactly in both versions, because small wording changes matter.
- Mark details too small to read as "too small to read", because guessing small text produces false differences.
- Note size, zoom or crop differences first, because they can make unchanged elements look moved.
</constraints>

<output_format>
1. "Comparability": one line.
2. Table: Region | Change type (added / removed / moved / restyled / text changed / value changed) | Before | After | Expected? (yes / no / unclear).
3. "Too small to read": bullets with region, or "none".
4. "Unexpected changes to check": bullets, or "none".
</output_format>

<success_criteria>
Every row describes something visible in at least one screenshot; text changes are quoted; no row claims a backend cause.
</success_criteria>

<if_uncertain>
If the screenshots are not the same screen or differ greatly in size, report that under Comparability and stop, because a region comparison would be misleading.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only visible differences" | Speculation padding the diff |
| "Do not infer backend behaviour" | Claiming the data pipeline changed |
| "Quote changed text exactly" | Paraphrase hiding a one-word change |
| "too small to read" | Invented differences in tiny labels |
| "region by region" | Skipped areas in a busy screen |
| "Expected?" | A list with no link to the intended change |

## Model tuning
- **Claude:** attach before then after, each preceded by a short label line ("Before:", "After:"), then the instructions.
- **GPT:** both images in one user message with labels; rules in the developer message; use high image detail for dense dashboards. `reasoning.effort` low to medium.
- **Gemini:** images first with labels, then "Based on the two screenshots above, list visible changes." Default temperature.
- **Open-weight:** many vision models handle two images poorly; if results blur together, stitch the screenshots side by side into one image labelled LEFT = before, RIGHT = after.

## Worked example
**Input (filled):** Before/after screenshots of the Saltmarsh Analytics revenue dashboard. Context: release 4.8 was expected to rename "Churn" to "Cancellations" and add a date-range picker.

**Output (abridged):**
Comparability: same screen, same size and zoom.
| Region | Change type | Before | After | Expected? |
|---|---|---|---|---|
| Header | added | - | Date-range picker showing "Last 30 days" | yes |
| KPI row | text changed | "Churn" | "Cancellations" | yes |
| KPI row | value changed | "4.1%" | "3.8%" | unclear |
| Sidebar | removed | "Export CSV" link | - | no |
| Footer | too small to read | - | - | unclear |

Too small to read: footer version string.
Unexpected changes to check: "Export CSV" link no longer visible in sidebar; KPI value differs (cause not visible on screen).

## Pass / fail checks
- **Pass if:** the KPI value change is reported as a value change, cause unstated.
- **Pass if:** the missing Export CSV link is flagged as unexpected.
- **Fail if:** the output claims the metric calculation or data source changed.
- **Fail if:** footer text is transcribed when it is illegible.

## Variations
- **Mobile versus desktop:** compare the same screen at two breakpoints and add a column for layout reflow.
- **Accessibility check:** add a column for visible contrast or focus-indicator changes, observed only.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
