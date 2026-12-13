---
id: PS-001
title: Compare two purchases on the facts you supplied
category: Everyday decisions
category_slug: everyday-decisions
techniques: [grounded comparison, explicit unknowns]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [OPTION_A, OPTION_B, BUDGET, PRIORITIES, OWNERSHIP_YEARS]
keywords: [only, unknown, quoting, claimed, recommend one, stop]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Everyday decisions"
---

# PS-001 · Compare two purchases on the facts you supplied

> **Use it when:** you are choosing between two products and want a decision based on the spec sheets and your priorities, not on the model's general impressions.

**Category:** Everyday decisions · **Technique:** Grounded comparison, explicit unknowns · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight (8B+)

## Prerequisites
- Both product spec sheets as text, copied from the retailer page or the manufacturer PDF, including the price.
- Your budget ceiling, with currency.
- Your top three priorities, in order, most important first.
- How many years you expect to own the item.
- Any running costs you already know (subscriptions, consumables), added to the relevant spec sheet.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{OPTION_A}}` | text | yes | Full spec sheet for the first product, with price |
| `{{OPTION_B}}` | text | yes | Full spec sheet for the second product, with price |
| `{{BUDGET}}` | number + currency | yes | The most you are willing to spend up front |
| `{{PRIORITIES}}` | ordered list | yes | What matters, most important first |
| `{{OWNERSHIP_YEARS}}` | number | yes | Expected years of ownership, for total cost |

## The prompt
```xml
<role>
You are a careful consumer analyst. You compare products strictly from the documents provided, the way an auditor checks an invoice.
</role>

<objective>
Help me choose between two products using only the two spec sheets and my priorities, so I can decide today without trusting marketing claims or guesses.
</objective>

<audience>
Me: a non-expert buyer who wants the reasoning visible and the jargon explained in a few words.
</audience>

<context>
I am buying for personal use. The spec sheets were copied from retailer or manufacturer pages, so they contain marketing language mixed with measurable facts.
</context>

<inputs>
<option_a>{{OPTION_A}}</option_a>
<option_b>{{OPTION_B}}</option_b>
<budget>{{BUDGET}}</budget>
<priorities>{{PRIORITIES}}</priorities>
<ownership_years>{{OWNERSHIP_YEARS}}</ownership_years>
</inputs>

<method>
1. First, extract each priority's value from each spec sheet, quoting the spec line you used.
2. Then convert units so both options are comparable (kg, hours, currency).
3. Then compute total cost of ownership over {{OWNERSHIP_YEARS}} years using only costs stated in the sheets; list unstated costs separately.
4. Finally, recommend one option against my priorities in order.
</method>

<constraints>
- Use only facts in the two spec sheets. If a value is not stated, write "unknown"; never estimate it, because a guessed number looks exactly like a real one in a table.
- Treat manufacturer test figures (for example battery hours) as "claimed", since real use usually differs.
- Leave out review scores, reputation and outside knowledge of the brands, because I cannot check where they came from.
- Flag any option over budget instead of silently excluding it, so I can decide whether to stretch.
</constraints>

<examples>
A row with a missing value looks like this:
| Repairability | unknown | battery and SSD replaceable | Option B: "user-replaceable battery and SSD" |
</examples>

<output_format>
1. A Markdown table: rows = my priorities in order plus Price and Total cost of ownership; columns = Priority, Option A, Option B, Source line.
2. "Unknowns that matter": a bullet list of missing facts, most decision-relevant first.
3. "Recommendation": one option in one sentence, then up to three sentences of reasoning tied to my priorities.
4. "One fact that could change this": the single missing fact most likely to flip the decision.
Keep the whole answer under 300 words outside the table.
</output_format>

<success_criteria>
Every number in the table appears in or is computed from the spec sheets; every "unknown" is listed under Unknowns; the recommendation follows priority order.
</success_criteria>

<if_uncertain>
If the spec sheets are too incomplete to compare my top priority, say so and stop after the table and the Unknowns list instead of recommending.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "using only the two spec sheets" | The model importing brand reputation or review scores |
| "write "unknown"; never estimate" | Invented numbers that look identical to real ones |
| "quoting the spec line" | Untraceable claims; makes every cell auditable |
| "claimed" | Treating a lab battery figure as real-world performance |
| "First ... Then ... Finally" | Recommending before units are converted |
| "recommend one" | A balanced summary that dodges the decision |
| "stop after the table" | A confident recommendation from missing data |

## Model tuning
- **Claude:** use as written; the XML tags are native. If the spec sheets are long, keep them above the `<method>` block so the instructions about them come last. Low effort is enough for a two-option comparison.
- **GPT:** put `<role>` through `<constraints>` in the developer message as Markdown headers; pass the spec sheets in the user message inside their XML tags. Set `text.verbosity="low"`; `reasoning.effort="low"` is enough.
- **Gemini:** move role, constraints and output format into the system instruction; place spec sheets first in the user turn and end with "Based on the two spec sheets above, compare them against my priorities." Keep the example row, and leave temperature at the default 1.0.
- **Open-weight (7-14B):** use the model's chat template, keep the numbered method, and keep the example row showing "unknown"; smaller models copy demonstrated formats more reliably than described ones. Use the vendor's recommended sampling rather than greedy decoding.

## Worked example
**Input (filled):** Option A, "Aurora 14": $1,099, 1.29 kg, "up to 18 hours video playback", 16 GB RAM, no repair information. Option B, "Ridge 13": $1,149, 1.18 kg, "up to 14 hours", 16 GB RAM, "user-replaceable battery and SSD". Budget $1,200. Priorities: 1. battery life, 2. weight, 3. repairability. Ownership: 4 years.

**Output (abridged):**

| Priority | Aurora 14 | Ridge 13 | Source line |
|---|---|---|---|
| Battery (claimed) | 18 h video | 14 h | "up to 18 hours video playback" / "up to 14 hours" |
| Weight | 1.29 kg | 1.18 kg | spec sheets |
| Repairability | unknown | battery and SSD replaceable | Ridge: "user-replaceable battery and SSD" |
| Price | $1,099 | $1,149 | spec sheets |
| 4-year cost (stated) | $1,099 | $1,149 | no other costs stated |

**Unknowns that matter:** Aurora repairability; battery test conditions for Ridge (not stated); warranty length for both.

**Recommendation:** Aurora 14. It leads on your first priority by a claimed four hours. Ridge wins on weight and repairability, which you ranked second and third.

**One fact that could change this:** whether Aurora's battery can be replaced; over four years, a sealed battery may decide it.

## Pass / fail checks
- **Pass if:** every value traces to a quoted line or a stated calculation.
- **Pass if:** "unknown" appears for Aurora repairability and is repeated under Unknowns.
- **Fail if:** a repairability score or rating appears for Aurora.
- **Fail if:** battery hours are presented as real-world, or the answer recommends both.

## Variations
- **Three options:** add `{{OPTION_C}}` and a column; keep "recommend one".
- **Subscription services:** replace ownership years with contract months and add a row for cancellation terms.
- **Small-business procurement:** add `{{MUST_HAVE_COMPLIANCE}}` and a pass/fail column that is checked before any ranking.

## Safety and limits
This compares documents, not product safety; for items with safety certifications (child seats, electrical goods), confirm certification marks with the retailer or regulator rather than relying on the comparison.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
