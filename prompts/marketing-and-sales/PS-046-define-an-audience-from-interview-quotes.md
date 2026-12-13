---
id: PS-046
title: Define an audience from interview quotes without extrapolating
category: Marketing and sales
category_slug: marketing-and-sales
techniques: [qualitative coding, quote traceability, sample-size caveat]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [INTERVIEW_QUOTES, PRODUCT_CONTEXT, SAMPLE_DESCRIPTION]
keywords: [quote IDs, in this sample, do not extrapolate, jobs, buying constraints]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Marketing and sales"
---

# PS-046 · Define an audience from interview quotes without extrapolating

> **Use it when:** you have a small set of customer interviews and want evidence-led audience segments, jobs, pains and buying constraints, each traceable to quotes, without pretending eight conversations describe a whole market.

**Category:** Marketing and sales · **Technique:** Qualitative coding, quote traceability · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Interview quotes or notes, each with an ID that includes the interview (for example I3-Q2 for interview 3, quote 2), de-identified.
- A one-paragraph description of the product or service.
- How the interviewees were found and what roles they hold, so the sample's bias is visible.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{INTERVIEW_QUOTES}}` | text | yes | Quotes with IDs |
| `{{PRODUCT_CONTEXT}}` | text | yes | What is being offered |
| `{{SAMPLE_DESCRIPTION}}` | text | yes | Number of interviews, roles, how recruited |

## The prompt
```xml
<role>
You are a customer-research analyst who codes interview data for marketing teams and keeps every claim tied to what customers actually said.
</role>

<objective>
Identify recurring jobs, pains and buying constraints in the interview quotes and group them into tentative segments, showing quote IDs and frequency in this sample, so the marketing team can write to real concerns. This matters because a persona built from a handful of interviews is often mistaken for market data.
</objective>

<audience>
A marketing lead and a product manager planning messaging.
</audience>

<context>
Product: {{PRODUCT_CONTEXT}}. Sample: {{SAMPLE_DESCRIPTION}}.
</context>

<inputs>
<quotes>{{INTERVIEW_QUOTES}}</quotes>
</inputs>

<method>
1. First, code each quote as a job (what they are trying to get done), a pain (what gets in the way), a buying constraint (budget, approval, timing, switching cost) or other.
2. Then group codes that recur and count how many distinct interviews mention each, out of the total.
3. Then propose up to three tentative segments where clusters of jobs and constraints co-occur, listing the interviews in each.
4. Finally, note what the sample cannot tell us and what to ask in the next interviews.
</method>

<constraints>
- Show quote IDs for every theme, because the team must be able to read the original words.
- Report frequency as "n of N interviews in this sample", never as a percentage of a market or population, because a small, non-random sample cannot estimate prevalence.
- Do not extrapolate beyond the sample or invent demographic details not in the quotes.
- Keep customers' own words in short quotations where they capture a pain well, because they make better copy than paraphrase.
- Label segments "tentative", because they need confirming with more data.
</constraints>

<output_format>
1. "Themes": table with columns Type (job / pain / constraint) | Theme | Interviews (n of N) | Quote IDs | Representative quote.
2. "Tentative segments": up to three, each with name, defining jobs and constraints, interviews included, and one messaging angle.
3. "What this sample cannot tell us": 2-4 bullets.
4. "Questions for the next interviews": 3-5 bullets.
Under 350 words outside the table.
</output_format>

<success_criteria>
Every theme lists quote IDs; frequencies use "n of N"; no market percentage appears; segments are labelled tentative with their interviews listed.
</success_criteria>

<if_uncertain>
If a quote is ambiguous, code it "other" and list it rather than forcing it into a theme. If fewer than two interviews share a theme, show it as a single mention instead of a pattern.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "quote IDs" | Themes that cannot be traced back to evidence |
| "n of N interviews in this sample" | Percentages implying market prevalence |
| "Do not extrapolate" | "Most clinics" claims from eight notes |
| "jobs" / "pains" / "buying constraint" | Unstructured summaries that mix needs and barriers |
| "tentative" | Personas treated as settled truth |
| "single mention" | One loud quote presented as a trend |

## Model tuning
- **Claude:** use as written; long transcripts go in `<quotes>` before the method. Ask Claude to pull relevant quotes first, which it does well before analysing.
- **GPT:** developer message for role, codes and format; quotes in the user turn. `reasoning.effort="medium"`; Structured Outputs with an enum for Type helps if themes feed a research repository.
- **Gemini:** system instruction for constraints and format; quotes first, then "Based on the quotes above, code and group them." Default temperature; include one example theme row, as Google recommends examples.
- **Open-weight:** code quotes in batches of about 20, then merge counts in a second call; give one example coded quote.

## Worked example
**Input (filled):** Product: HarborDesk appointment scheduling for small clinics. Sample: 8 interviews with clinic reception managers, recruited from a regional practice-managers' meetup. Quotes (abridged): I1-Q1 "Mornings are all phone calls moving appointments." I2-Q1 "Anything over 200 a month needs the partners to sign off." I3-Q2 "We tried an online booking tool; patients booked the wrong appointment type." I4-Q1 "Phones never stop before 10." I5-Q3 "Our IT person is one guy, part-time." I6-Q1 "Rescheduling eats my morning." I7-Q2 "The partners hate monthly contracts." I8-Q1 "I just want fewer no-shows."

**Output (abridged):**

| Type | Theme | Interviews | Quote IDs | Representative quote |
|---|---|---|---|---|
| pain | Morning phone load from rescheduling | 3 of 8 | I1-Q1, I4-Q1, I6-Q1 | "Rescheduling eats my morning." |
| constraint | Partner approval for spend | 2 of 8 | I2-Q1, I7-Q2 | "Anything over 200 a month needs the partners to sign off." |
| pain | Previous tool caused booking errors | 1 of 8 (single mention) | I3-Q2 | "patients booked the wrong appointment type" |
| constraint | Limited IT support | 1 of 8 (single mention) | I5-Q3 | "one guy, part-time" |

**Tentative segments:** 1. "Phone-bound front desks" (I1, I4, I6): angle: give back your mornings. 2. "Partner-approved buyers" (I2, I7): angle: clear pricing that fits sign-off rules.
**What this sample cannot tell us:** how common these views are among clinics generally; views of clinic owners; clinics outside the meetup.

## Pass / fail checks
- **Pass if:** all frequencies read "n of 8".
- **Pass if:** single mentions are labelled as such.
- **Fail if:** a statement like "38% of clinics" appears.
- **Fail if:** a segment includes ages, genders or clinic sizes not in the quotes.

## Variations
- **Survey open-text:** replace interviews with open responses; keep "n of N responses" and add a note on response bias.
- **Support tickets:** code ticket excerpts for jobs and pains to feed messaging.
- **Win/loss notes:** add a column for won or lost deals and compare themes between them.

## Safety and limits
Interview data is personal; remove names and identifying details before pasting, and follow your organisation's research consent terms on how quotes may be reused in marketing.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
