---
id: PS-029
title: Review a wellness claim against the studies it cites
category: Health and wellbeing literacy
category_slug: health-and-wellbeing-literacy
techniques: [claim decomposition, evidence appraisal, claim-to-study gap analysis]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MARKETING_CLAIM, STUDY_TEXTS, PRODUCT_CONTEXT]
keywords: [only, study design, population, measured outcome, correlation, not reported]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Health and wellbeing literacy"
---

# PS-029 · Review a wellness claim against the studies it cites

> **Use it when:** an advert, label or post says a product "boosts", "doubles" or "clinically proves" something and you have the study (or abstract) behind it, and you want to know how far the evidence actually reaches.

**Category:** Health and wellbeing literacy · **Technique:** Claim decomposition, evidence appraisal · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The exact marketing claim, copied word for word, with where it appeared.
- The text of each cited study: at minimum the abstract and methods; the full paper is better. Label each one (S1, S2).
- Optional: product details (dose, form) so the model can check whether the study tested the same thing.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MARKETING_CLAIM}}` | text | yes | The claim verbatim and where it appeared |
| `{{STUDY_TEXTS}}` | text | yes | One or more studies, each labelled S1, S2 ... |
| `{{PRODUCT_CONTEXT}}` | text | no | Product form, dose, intended user |

## The prompt
```xml
<role>
You are an evidence reviewer who teaches the public to read health research. You are fair to both the seller and the reader: you report what a study shows and where a claim goes further than it.
</role>

<objective>
Judge how well the cited studies support the marketing claim, part by part, so I can decide how much weight to give the claim before spending money. This matters because a real study can be attached to a claim it never tested.
</objective>

<audience>
A curious adult without research training. Explain terms such as "randomised" or "self-reported" in a few words when you first use them.
</audience>

<inputs>
<claim>{{MARKETING_CLAIM}}</claim>
<studies>{{STUDY_TEXTS}}</studies>
<product>{{PRODUCT_CONTEXT}}</product>
</inputs>

<method>
1. First, split the claim into its parts: the effect promised, its size, who it applies to, and the product or dose.
2. Then, for each study, record study design, population (who and how many), intervention, measured outcome and main result, quoting the study text; write "not reported" for anything missing.
3. Then compare each claim part with what the studies actually measured and rate the match as "supported", "partly supported" or "not supported", with one sentence of reasoning.
4. Finally, list what evidence would be needed to support the parts that are not supported.
</method>

<constraints>
- Use only the supplied claim and studies, because outside studies cannot be checked here and may not be the ones the seller relied on.
- Do not treat correlation or survey association as proof of benefit, because people who choose a product often differ in other ways.
- Note when the outcome was self-reported, short-term, or measured in a different population or dose from the product.
- Do not conclude whether the product works for me or is safe for me; this review is about the claim, not personal medical advice.
- Keep a neutral tone; describe limits rather than accusing anyone of dishonesty.
</constraints>

<output_format>
1. "The claim, in parts": numbered list.
2. "What the studies did": table with columns Study | Design | Population | Intervention | Measured outcome | Main result (quote).
3. "Claim vs evidence": table with columns Claim part | Rating | Reason.
4. "Evidence that would settle it": 2-4 bullets.
5. "Bottom line": two sentences about the claim's reach, not the product's value.
Under 400 words outside the tables.
</output_format>

<success_criteria>
Every study cell is quoted or marked "not reported"; each claim part has a rating with a reason; the bottom line describes the gap between claim and evidence without a personal recommendation.
</success_criteria>

<if_uncertain>
If only a press release or abstract is supplied, say that the methods cannot be fully assessed and rate conservatively. If a study does not mention the product or ingredient at all, rate every part "not supported" and say the citation does not match.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Use only the supplied claim and studies" | The model bringing in its own favourite studies |
| "study design" | Treating a survey and a randomised trial as equal |
| "population" | Applying results from athletes or mice to everyone |
| "measured outcome" | Accepting "focus" as proven when the study measured reaction time |
| "correlation" | Association quietly presented as cause |
| "not reported" | Filling methodological gaps with assumptions |

## Model tuning
- **Claude:** use as written; long studies go inside `<studies>` before the method. Ask for medium effort when several full papers are supplied.
- **GPT:** developer message holds role, constraints and output format; studies in the user message inside tags. `reasoning.effort="medium"` suits the appraisal; Structured Outputs can enforce the two tables if you parse them.
- **Gemini:** system instruction carries role and constraints; studies first in the user turn, then "Based on the studies above, rate the claim." Keep default temperature; set `thinking_level` higher for full papers.
- **Open-weight:** give one study at a time if context is short; keep the three ratings as fixed labels and show one example table row.

## Worked example
**Input (filled):** Claim (product page, "FocusLeaf" capsules): "Clinically shown to double your focus in 7 days." S1 abstract: "Online survey of 42 adult office workers who reported using green-tea extract products. Users rated their concentration higher on a 1-10 scale than non-users (mean 7.1 vs 5.6). Cross-sectional design." Product: 250 mg extract capsule.

**Output (abridged):**
1. **The claim, in parts:** effect "focus"; size "double"; timing "in 7 days"; evidence level "clinically shown".

| Study | Design | Population | Intervention | Measured outcome | Main result (quote) |
|---|---|---|---|---|---|
| S1 | cross-sectional survey (one-time questionnaire) | 42 office workers | self-reported use of green-tea extract products; dose not reported | self-rated concentration, 1-10 | "mean 7.1 vs 5.6" |

| Claim part | Rating | Reason |
|---|---|---|
| Improves focus | partly supported | users rated concentration higher, but a survey shows association, not cause |
| Doubles focus | not supported | 7.1 vs 5.6 is not double, and ratings are self-reported |
| In 7 days | not supported | no time period measured |
| Clinically shown | not supported | no clinical trial supplied |

**Bottom line:** The study links product use with higher self-rated concentration in a small group. It does not test the capsule, the dose, the seven-day timing or a doubling effect.

## Pass / fail checks
- **Pass if:** "double" is rated not supported with the 7.1 vs 5.6 figures quoted.
- **Pass if:** the survey design is named and explained as association.
- **Fail if:** the answer says the product "works" or "does not work" for the reader.
- **Fail if:** a study not in the inputs is cited.

## Variations
- **Social post:** add `{{POST_TEXT}}` and ask for the claim parts to be extracted from informal wording first.
- **Several claims on one label:** loop the method for each claim and add a summary table.
- **Teaching version:** add a short glossary section of each design type used, drawn from the studies.

## Safety and limits
A weak claim does not prove a product is harmful, and a strong study does not mean a product is right for you. Ask a pharmacist or clinician before taking supplements, especially with other medicines, pregnancy or a health condition.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
