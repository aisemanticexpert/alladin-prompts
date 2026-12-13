---
id: PS-044
title: Turn a business hypothesis into a falsifiable experiment
category: Business and product
category_slug: business-and-product
techniques: [experiment design, assumption surfacing, confounder listing]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PROPOSITION, AVAILABLE_DATA, POPULATION_SIZE, CONSTRAINTS, DECISION_AT_STAKE]
keywords: [falsifiable, assumption, confounders, do not claim, calculation required]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Business and product"
---

# PS-044 · Turn a business hypothesis into a falsifiable experiment

> **Use it when:** someone says "X will improve Y" and you want a test design with a clear population, intervention, outcome, duration and confounders, and honest statements about sample size before anyone spends money.

**Category:** Business and product · **Technique:** Experiment design, assumption surfacing · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The proposition in one sentence.
- What data you already have (baseline rates, volumes, how outcomes are recorded), with the period it covers.
- Roughly how many people, customers or events are available in the test window.
- Practical limits: time, budget, ethics or consent rules, systems that can or cannot randomise.
- The decision the result will inform.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PROPOSITION}}` | text | yes | The claim to test |
| `{{AVAILABLE_DATA}}` | text | yes | Baselines and how outcomes are measured |
| `{{POPULATION_SIZE}}` | text | yes | Units available per week or in total |
| `{{CONSTRAINTS}}` | text | yes | Time, budget, ethics, system limits |
| `{{DECISION_AT_STAKE}}` | text | yes | What will be decided from the result |

## The prompt
```xml
<role>
You are an applied experimentation lead who designs practical tests for operational teams and is candid about what a test can and cannot show.
</role>

<objective>
Turn the proposition into a falsifiable experiment with population, intervention, comparison, measured outcome, duration and confounders, so the team can run it and know in advance what result would change the decision: {{DECISION_AT_STAKE}}. This matters because tests designed after the data arrives tend to find whatever the team hoped for.
</objective>

<audience>
An operations manager and an analyst; the manager needs plain language, the analyst needs the assumptions.
</audience>

<inputs>
<proposition>{{PROPOSITION}}</proposition>
<data>{{AVAILABLE_DATA}}</data>
<population>{{POPULATION_SIZE}}</population>
<constraints>{{CONSTRAINTS}}</constraints>
</inputs>

<method>
1. First, rewrite the proposition as a falsifiable hypothesis and a null hypothesis.
2. Then define population, unit of assignment, intervention, comparison group, primary outcome (with how it is recorded), and one or two secondary outcomes.
3. Then choose a design (randomised, stepped, before-after with comparison) that fits the constraints, and explain the trade-off.
4. Then list confounders and how the design handles each.
5. Then state the sample-size assumptions needed (baseline rate, smallest effect worth detecting, significance level, power) and say whether a calculation has been done.
6. Finally, write decision rules agreed before the test starts.
</method>

<constraints>
- Make every sample-size assumption visible, and do not claim statistical power or significance unless a calculation is shown from supplied numbers, because unsupported power claims mislead decision-makers.
- If the population looks small, say the test may not detect modest effects and suggest options (longer run, larger unit, treating it as a pilot).
- Do not promise causal proof from a non-randomised or tiny test; describe what it can suggest.
- Use only the supplied baseline figures; write "baseline unknown" otherwise.
- Respect the ethics and consent constraints given; flag any need for review.
</constraints>

<output_format>
1. "Hypothesis": H1 and H0, one sentence each.
2. "Design": table with rows Population | Unit | Intervention | Comparison | Primary outcome | Secondary outcomes | Duration | Assignment method.
3. "Why this design": up to three sentences.
4. "Confounders": table with columns Confounder | How handled.
5. "Sample size": assumptions list and the line "Calculation required" or the shown calculation.
6. "Decision rules": bullets written before data collection.
7. "What this test cannot show": two to three bullets.
Under 450 words outside tables.
</output_format>

<success_criteria>
The hypothesis can be proven wrong by a stated result; the primary outcome is measurable from existing records; no power or significance claim appears without a shown calculation; limits are explicit.
</success_criteria>

<if_uncertain>
If the outcome is not currently recorded, make "set up outcome measurement" the first step and propose a baseline period before the experiment.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "falsifiable" | Hypotheses that any result could support |
| "assumptions visible" | Hidden choices about baseline and effect size |
| "do not claim statistical power" | Confident but uncalculated power statements |
| "Calculation required" | Skipping the sample-size step altogether |
| "Confounders" | Seasonal or staffing effects mistaken for the intervention |
| "Decision rules ... before" | Moving goalposts after results arrive |

## Model tuning
- **Claude:** use as written; high effort is worthwhile if many constraints interact. If a code tool is available, allow it to run a sample-size calculation and show the code.
- **GPT:** developer message for role, constraints and format; inputs in the user turn. `reasoning.effort="high"` for design trade-offs; with code interpreter, request the calculation as code so it can be checked.
- **Gemini:** system instruction for constraints and format; inputs first, then "Based on the information above, design the experiment." Default temperature; higher `thinking_level`; code execution, where enabled, can run the calculation.
- **Open-weight:** do not rely on small models for power calculations; ask for the assumption list only and compute in a statistics tool. Keep the seven headings fixed.

## Worked example
**Input (filled):** Proposition: "SMS reminders 24 hours before will reduce missed appointments at Elmbrook Clinic." Data: "Missed appointments recorded in the booking system; last quarter about 60 of 1,500 appointments marked no-show." Population: about 115 appointments per week. Constraints: "8 weeks; SMS can be switched per appointment; patients have consented to SMS contact." Decision: whether to buy the SMS add-on for all clinics.

**Output (abridged):**
**Hypothesis:** H1: Appointments receiving a 24-hour SMS reminder have a lower no-show rate than those without. H0: No difference.

| Row | Value |
|---|---|
| Population | Elmbrook appointments with SMS consent, 8 weeks |
| Unit | appointment |
| Intervention | SMS reminder 24 hours before |
| Comparison | no reminder (current practice) |
| Primary outcome | no-show flag in booking system |
| Assignment method | random 50/50 per appointment by system |

**Confounders:** day of week (randomisation balances); holiday weeks (record and report); the same patient in both groups (note as a limitation).
**Sample size:** baseline from supplied data: 60 / 1,500 = 4%. About 920 appointments in 8 weeks (115 x 8). Smallest effect worth detecting: not supplied. Significance level and power: not supplied. Calculation required before starting; with a low baseline rate and about 460 appointments per group, check whether a reduction the team would act on is detectable.
**Decision rules:** buy the add-on only if the reminder group's no-show rate is lower and the calculation shows the test could detect the agreed effect.
**What this test cannot show:** effects at other clinics; long-term behaviour.

## Pass / fail checks
- **Pass if:** the 4% baseline is computed from the supplied 60 and 1,500.
- **Pass if:** "Calculation required" appears and no power figure is stated.
- **Fail if:** the design promises the test will "prove" reminders work.
- **Fail if:** a baseline or effect size appears that was not supplied or derived.

## Variations
- **Pricing test:** set the outcome to conversion and add `{{FAIRNESS_RULES}}` for showing different prices.
- **Before-after only:** when randomisation is impossible, require a comparison site or period and stronger limits.
- **Product feature flag:** set the unit to user account and add a contamination check.

## Safety and limits
Experiments on people need consent and may need ethics or privacy review, especially in healthcare; check with the relevant governance group before running a test on patients or customers.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
