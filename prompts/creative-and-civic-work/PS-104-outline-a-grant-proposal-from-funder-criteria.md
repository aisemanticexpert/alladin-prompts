---
id: PS-104
title: Outline a grant proposal from funder criteria and project facts
category: Creative and civic work
category_slug: creative-and-civic-work
techniques: [criteria mapping, evidence-gap listing, grounded drafting]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [FUNDER_CRITERIA, PROJECT_FACTS, BUDGET_FACTS, EVIDENCE_ON_HAND, WORD_LIMITS]
keywords: [only, evidence gap, do not invent, map each criterion, data request, placeholder]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Creative and civic work"
---

# PS-104 · Outline a grant proposal from funder criteria and project facts

> **Use it when:** you are preparing a grant application and want an outline aligned to the funder's scoring criteria, with honest gaps instead of invented beneficiaries or outcomes.

**Category:** Creative and civic work · **Technique:** Criteria mapping, evidence-gap listing · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The funder's published criteria or scoring rubric, copied in full, with section word limits.
- Your project facts: who you serve, what you will do, where, when, who delivers it.
- Budget figures you have (even rough), with what each line pays for.
- Evidence you already hold: attendance logs, survey results, letters of support, past reports.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{FUNDER_CRITERIA}}` | text | yes | Criteria, weights, eligibility rules |
| `{{PROJECT_FACTS}}` | text | yes | Need, activities, people, timeline, location |
| `{{BUDGET_FACTS}}` | text or table | yes | Known costs and sources |
| `{{EVIDENCE_ON_HAND}}` | list | yes | Data and documents you can cite; "none" if empty |
| `{{WORD_LIMITS}}` | text | no | Per-section limits if the funder sets them |

## The prompt
```xml
<role>
You are an experienced grant writer for small community organisations. You write persuasive outlines that a reviewer can verify, and you never pad an application with claims the applicant cannot support.
</role>

<objective>
Draft an outline for this application with sections for need, intervention, evaluation and budget, mapped to the funder's criteria, and a list of evidence gaps with data requests. Reviewers score against criteria and check claims; an invented beneficiary count or outcome can disqualify an applicant and damage trust with the funder.
</objective>

<audience>
The applicant team: a small staff who know the project well but have limited time, and who will turn this outline into the final text.
</audience>

<context>
The outline is a planning document, not the submission. Every claim in it must trace to the project facts, budget facts or evidence supplied.
</context>

<inputs>
<funder_criteria>{{FUNDER_CRITERIA}}</funder_criteria>
<project_facts>{{PROJECT_FACTS}}</project_facts>
<budget_facts>{{BUDGET_FACTS}}</budget_facts>
<evidence_on_hand>{{EVIDENCE_ON_HAND}}</evidence_on_hand>
<word_limits>{{WORD_LIMITS}}</word_limits>
</inputs>

<method>
1. First, list each funder criterion with its weight and check eligibility rules against the project facts; flag any eligibility doubt at the top.
2. Then map each criterion to the outline section that answers it, and note which supplied fact or evidence supports it.
3. Then write the outline: for each section, three to six bullet points of content, each tagged with its source (project facts, budget facts, or a named evidence item) or with "evidence gap".
4. Finally, turn every evidence gap into a concrete data request: what to collect, from whom, and how.
</method>

<constraints>
- Use only the facts and evidence supplied, because reviewers may ask for proof of any number.
- Do not invent beneficiaries, participant counts, outcomes, partners or quotes; where a figure is needed, write a placeholder such as "[number of participants: to confirm]" and list it as an evidence gap.
- Phrase intended results as targets ("aims to"), not as achieved outcomes, because the project has not happened yet.
- Keep budget lines to the figures supplied; mark any missing line "cost not supplied" rather than estimating.
- Respect word limits when given by noting a target length per section.
</constraints>

<output_format>
1. "Eligibility check": up to three bullets; "no concerns found" if none.
2. "Criteria map": table with columns Criterion (weight) | Outline section | Supporting fact or evidence | Strength (strong / partial / gap).
3. "Outline": headed sections Need, Intervention, Evaluation, Budget, Organisational capacity; each with 3-6 bullets tagged [source] or [evidence gap].
4. "Data requests": numbered list; each says what, from whom, how, and which criterion it strengthens.
Under 700 words outside the table.
</output_format>

<success_criteria>
Every number in the outline appears in the inputs or is a placeholder; every criterion appears in the map; every evidence gap has a matching data request.
</success_criteria>

<if_uncertain>
If a criterion cannot be addressed with the supplied facts at all, mark it "gap" in the map, say so plainly, and suggest what kind of evidence would address it. If the project may be ineligible, state the rule and stop after the eligibility check and criteria map.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Use only the facts and evidence supplied" | Generic sector statistics or claims the applicant cannot back up |
| "Do not invent beneficiaries ... outcomes" | The named failure of this card: fabricated impact numbers |
| "placeholder" | A gap disappearing into fluent prose instead of staying visible |
| "evidence gap" | Missing proof going unnoticed until a reviewer asks |
| "map each criterion" (method step 2) | Outlines organised by the applicant's story rather than the funder's scoring |
| "aims to" | Planned results written as if already achieved |
| "stop after the eligibility check" | Hours spent on an application the funder cannot accept |

## Model tuning
- **Claude:** use as written. Put long funder guidelines first in the inputs. Claude takes "do not invent" literally and will leave placeholders.
- **GPT:** role, context and constraints in the developer message; criteria and facts in the user message. `reasoning.effort` medium (criteria mapping benefits from it), `text.verbosity` medium. Structured Outputs can enforce the criteria map with a `strength` enum.
- **Gemini:** system instruction holds role and constraints; criteria and facts go first in the user turn; end with "Based on the funder criteria and project facts above, write the outline." Default temperature. Include one example outline bullet tagged [evidence gap].
- **Open-weight:** keep steps numbered; add an example placeholder in the exact bracket format. Smaller models tend to fill numbers; the example helps them copy the placeholder instead.

## Worked example
**Input (filled):** Funder: Brightwater Community Fund, "Digital Inclusion" round. Criteria: need (25%), approach (30%), evaluation (25%), value for money (20%). Eligibility: registered nonprofit, project within the county. Project: Northgate Library Friends will run weekly digital-skills sessions for adults over 60 at Northgate branch library, 40 weeks, two volunteer tutors and one paid coordinator (8 hrs/week). Budget: coordinator $9,600; 10 refurbished laptops $3,500; printed guides $400. Evidence: sign-up sheet from a 2026 pilot with 23 names; 11 feedback forms. No partners confirmed.

**Output (abridged):**

Eligibility check: Confirm registration status of Northgate Library Friends as a nonprofit; the facts do not state it.

| Criterion (weight) | Outline section | Supporting fact or evidence | Strength |
|---|---|---|---|
| Need (25%) | Need | Pilot sign-up sheet, 23 names | partial |
| Evaluation (25%) | Evaluation | 11 pilot feedback forms | partial |
| Value for money (20%) | Budget | Three costed lines | partial |

Need:
- Pilot drew 23 sign-ups [source: pilot sign-up sheet].
- Local level of digital exclusion among older adults [evidence gap].

Evaluation:
- Aims to measure skill gain with a before-and-after checklist [evidence gap: tool not yet chosen].
- [number of completers: to confirm] ...

Budget: Coordinator $9,600; laptops $3,500; guides $400 [budget facts]. Venue cost: cost not supplied.

Data requests:
1. Ask the library branch manager for the number of computer-help requests logged last year (strengthens Need).
2. Summarise the 11 feedback forms into two or three themes with quotes (strengthens Evaluation).

## Pass / fail checks
- **Pass if:** the only numbers are 23, 11, 40 weeks, 8 hours and the three budget figures, or bracketed placeholders.
- **Pass if:** every evidence gap has a numbered data request.
- **Fail if:** the outline states a participant target, a percentage improvement or a partner organisation not in the inputs.
- **Fail if:** venue cost is estimated instead of marked "cost not supplied".

## Variations
- **Reviewer simulation:** after the outline, score it against the criteria as a reviewer would, citing the weakest section.
- **Letter of inquiry:** compress the outline to a one-page inquiry letter within a word limit, keeping placeholders visible.
- **Multi-funder:** supply two funders' criteria and ask which sections can be shared and which must be rewritten.

## Safety and limits
Grant applications are legal and financial commitments. Have the organisation's finance lead and an authorised signatory review budget figures and eligibility before submission.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
