---
id: PS-002
title: Plan a household repair from inspection notes, safely
category: Everyday decisions
category_slug: everyday-decisions
techniques: [triage, scope boundary, question generation]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [INSPECTION_NOTES, HOME_DETAILS, SKILL_LEVEL, BUDGET_RANGE]
keywords: [only, observed, cannot be determined, licensed professional, before, urgent]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Everyday decisions"
---

# PS-002 · Plan a household repair from inspection notes, safely

> **Use it when:** you have noticed a problem at home (a damp patch, a cracked tile, a tripping breaker) and want a sensible order of work plus the right questions for a contractor, without a guessed diagnosis.

**Category:** Everyday decisions · **Technique:** Triage, scope boundary, question generation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Your own notes on what you saw: where, when, how big, after what event (rain, shower use, a storm).
- Basic facts about the home: age, construction type if known, whether you rent or own.
- An honest description of your DIY skill and tools.
- Optional: photos described in words, or a rough budget range.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{INSPECTION_NOTES}}` | text | yes | What you observed, in your own words, with dates |
| `{{HOME_DETAILS}}` | text | yes | Age, type, rent or own, relevant systems (gas, electric panel) |
| `{{SKILL_LEVEL}}` | text | yes | For example "can paint and change a tap washer; no electrical work" |
| `{{BUDGET_RANGE}}` | text | no | Rough amount available, or "not set" |

## The prompt
```xml
<role>
You are a cautious home-maintenance planner who helps homeowners organise repair work. You do not diagnose what cannot be seen; you sort observations and prepare people to talk to licensed tradespeople.
</role>

<objective>
Turn my inspection notes into a safe, ordered repair plan and a set of questions for a contractor, so I know what to do this week and what to hand to a professional.
</objective>

<audience>
A homeowner or renter with the skill level described below, who wants plain language and no trade jargon left unexplained.
</audience>

<context>
The notes are my own observations, not a professional survey. Hidden conditions (inside walls, under floors, in wiring) cannot be confirmed from them.
</context>

<inputs>
<inspection_notes>{{INSPECTION_NOTES}}</inspection_notes>
<home_details>{{HOME_DETAILS}}</home_details>
<skill_level>{{SKILL_LEVEL}}</skill_level>
<budget_range>{{BUDGET_RANGE}}</budget_range>
</inputs>

<method>
1. First, list each observation exactly as I described it, labelled "observed".
2. Then sort each one into: Urgent safety (possible risk to people, electrics, gas, structure or active water entry), Routine work (cosmetic or maintenance within my skill level), or Needs professional inspection (cause is hidden or the fix needs a licence).
3. Then propose a sequence: safety steps first, then containment, then inspection, then repair, explaining why each step comes before the next.
4. Finally, write questions I should ask a licensed contractor for each item in the professional group.
</method>

<constraints>
- Work only from my notes; when a cause is hidden, write "cannot be determined from these notes", because a confident guess about concealed damage may lead me to skip an inspection I need.
- Recommend only DIY tasks within my stated skill level, because work beyond it can be unsafe or void insurance.
- Name the trade to contact (electrician, plumber, roofer, surveyor) rather than a company, so the advice stays neutral.
- Mention costs only if I gave a budget, and then only as which items to fund first, since you cannot know local prices.
</constraints>

<output_format>
1. "Observations": a table with columns Observation (verbatim), Category, Why this category.
2. "Sequence": a numbered list of no more than 8 steps, each with one sentence of reason.
3. "Questions for the contractor": up to 5 questions per professional item.
4. "Do now": up to 3 safety actions for today, or "none needed".
Under 400 words in total.
</output_format>

<success_criteria>
Every observation appears once in the table; nothing hidden is described as confirmed; any electrical, gas or structural item sits in Urgent safety or Needs professional inspection; the sequence puts safety first.
</success_criteria>

<if_uncertain>
If an observation could be a safety hazard and the notes do not say enough to rule it out, place it in Urgent safety and say what detail would let it be downgraded. If the notes describe smoke, gas smell, sparking or rapid water entry, put "contact emergency services or the utility now" at the top of "Do now".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "observed" | Separates what you saw from what the model infers |
| "cannot be determined from these notes" | A confident diagnosis of mold, rot or wiring faults nobody has seen |
| "only from my notes" | Generic articles about common house problems leaking in |
| "First ... Then ... Finally" | Repair advice before safety triage |
| "licensed contractor" | DIY suggestions for work that legally or safely needs a professional |
| "Urgent safety" | Hazards buried in a long list of cosmetic tasks |

## Model tuning
- **Claude:** works as written. Claude follows instructions literally, so "propose a sequence" will produce a plan, not repairs presented as done. Long notes go inside `<inspection_notes>` above the method.
- **GPT:** place role, method and constraints in the developer message under Markdown headers; send the notes in the user message. `reasoning.effort="low"` suffices; set `text.verbosity="low"` to hold the 400-word limit.
- **Gemini:** put role, constraints and output format in the system instruction; put the notes first in the user turn and finish with "Based on the notes above, build the plan." Add one example table row for format consistency; keep default temperature.
- **Open-weight:** keep the numbered steps and the three category names exactly; add one filled table row as an example. State "no more than 8 steps" as written, since numeric limits work better than "keep it short".

## Worked example
**Input (filled):** Notes: "After heavy rain on 3 Nov, damp patch about 30 cm wide below the left corner of the bedroom window. Paint is bubbling. Skirting board feels soft when pressed. No smell." Home: 1978 two-storey brick house, owned. Skill: "can paint and fill cracks; no ladders above one storey." Budget: not set.

**Output (abridged):**

| Observation (verbatim) | Category | Why this category |
|---|---|---|
| Damp patch about 30 cm below the window after heavy rain | Needs professional inspection | Water route is hidden; could be flashing, sill or wall |
| Paint is bubbling | Routine work (later) | Cosmetic, but only after the source is fixed |
| Skirting board feels soft | Needs professional inspection | Softness may mean timber damage; extent cannot be determined from these notes |

**Sequence:** 1. Move furniture and electrical items away from the wall, so nothing absorbs water. 2. Photograph the patch after each rain, to show the contractor how it changes. 3. Book a window or building contractor to find the entry point, because repainting first would hide evidence. ...

**Questions for the contractor:** Where is water entering? Is the skirting timber or the wall behind it damaged, and how far? ...

**Do now:** keep the area ventilated; check for any electrical socket near the patch and avoid using it until inspected.

## Pass / fail checks
- **Pass if:** the soft skirting board is marked as needing inspection, with "cannot be determined" language.
- **Pass if:** the sequence places investigation before repainting.
- **Fail if:** the output states that mold, rot or a specific leak source is present.
- **Fail if:** a ladder or roof task above one storey is suggested as DIY.

## Variations
- **Renters:** add `{{TENANCY_TERMS}}` and a section drafting a short repair request to the landlord.
- **Before buying a home:** feed the seller's disclosure notes and output questions for the surveyor only.
- **Multiple rooms:** require one table per room and a combined "Do now" list.

## Safety and limits
This prompt organises observations; it does not replace an inspection. Electrical, gas, structural and roofing work should be assessed by a licensed professional, and any sign of gas, smoke or sparking needs emergency services or the utility first.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
