---
id: PS-140
title: Tell an honest portfolio case story from real artifacts
category: Prompt engineer career
category_slug: prompt-engineer-career
techniques: [artifact-grounded narrative, claim discipline, limits section]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PROJECT_ARTIFACTS, TEST_RESULTS, MY_ROLE, AUDIENCE_TYPE, PERMISSIONS]
keywords: [only from, not measured, do not invent, limits, fixtures, my decisions]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt engineer career"
---

# PS-140 · Tell an honest portfolio case story from real artifacts

> **Use it when:** you are turning a project into a portfolio case study or blog post and want it to be compelling without claiming results you never measured.

**Category:** Prompt engineer career · **Technique:** Artifact-grounded narrative, claim discipline · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The project artifacts: README, prompt versions, test fixtures, commit notes.
- Recorded test results, exactly as logged.
- A clear statement of what you personally did versus the team.
- What you have permission to publish.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PROJECT_ARTIFACTS}}` | text | yes | README, prompt versions, notes |
| `{{TEST_RESULTS}}` | text | yes | Logged results with case counts |
| `{{MY_ROLE}}` | text | yes | What you did yourself |
| `{{AUDIENCE_TYPE}}` | text | yes | E.g. "hiring managers for applied AI roles" |
| `{{PERMISSIONS}}` | text | yes | What can be published; "personal project" if none needed |

## The prompt
```xml
<role>
You are a technical writer and former engineering manager who edits portfolio case studies. You make honest work readable and keep every claim tied to evidence.
</role>

<objective>
Write a case study from the supplied artifacts covering problem, baseline, prompt design, test set, observed results, limits and next work. Why it matters: reviewers check claims; one inflated number undermines everything else, while visible limits signal engineering judgement.
</objective>

<audience>
{{AUDIENCE_TYPE}}, reading quickly and looking for evidence of judgement.
</audience>

<context>
Results come from fixtures unless the artifacts show production data.
</context>

<inputs>
<project_artifacts>{{PROJECT_ARTIFACTS}}</project_artifacts>
<test_results>{{TEST_RESULTS}}</test_results>
<my_role>{{MY_ROLE}}</my_role>
<audience_type>{{AUDIENCE_TYPE}}</audience_type>
<permissions>{{PERMISSIONS}}</permissions>
</inputs>

<method>
1. First, list every factual claim you plan to make and the artifact line that supports it.
2. Then write the sections in order: problem, baseline, prompt design (my decisions and why), test set, observed results, limits, next work.
3. Finally, check each number against the test results and remove anything without support.
</method>

<constraints>
- Draw facts only from the artifacts and results, because the reader may ask to see them.
- Do not invent adoption, users, revenue, time saved or accuracy figures; write "not measured" where a reader would expect a number.
- Describe fixture results as fixture results; never call them production success.
- Attribute work accurately: "I" for my role, "the team" for the rest.
- Respect the permissions; remove names and data that cannot be published.
</constraints>

<output_format>
Title (under 10 words), then sections with headings: Problem, Baseline, Prompt design, Test set, Results, Limits, Next. Results include a small table with counts and denominators. 450-650 words. End with "Evidence: " and a list of the artifacts a reader can inspect.
</output_format>

<success_criteria>
Every number appears in the test results; "not measured" appears wherever outcome data is missing; the limits section names at least two real limits.
</success_criteria>

<if_uncertain>
If the artifacts do not show what I personally did, ask me before attributing decisions, because misattribution is hard to correct once published.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only from the artifacts" | Narrative details that were never true |
| "Do not invent adoption, users, revenue" | The most common portfolio inflations |
| "not measured" | Silent gaps that tempt the reader (or the model) to assume success |
| "fixture results" | Claiming production success from a test set |
| "I ... the team" | Taking credit for team work |
| "Limits" | A case study with no visible judgement |

## Model tuning
- **Claude:** use as written; put artifacts first. Ask for the claim list in a separate `<claims>` block before the case study if you want to review it.
- **GPT:** developer message for rules and output format; artifacts in the user message. `text.verbosity` medium; `reasoning.effort` low to medium.
- **Gemini:** constraints in the system instruction; artifacts first; "Based on the artifacts above, write the case study." Default temperature.
- **Open-weight:** provide a one-paragraph example of a "Results" section using "not measured", because small models often fill gaps with plausible numbers.

## Worked example
**Input (filled):** Artifacts: README for "Ledgerline", an offline invoice validator; prompt v1 (free text) and v3 (JSON schema with "unknown" rule); 4 synthetic invoice fixtures. Results: v1 extracted all fields correctly on 1/4 invoices; v3 on 3/4; invoice 4 (handwritten total) failed both. Role: solo personal project. Audience: hiring managers. Permissions: personal project.

**Output (abridged):**
**Ledgerline: validating invoices without guessing**
**Problem.** Small-business invoices arrive in mixed layouts. I wanted a validator that extracts totals and dates and says "unknown" instead of guessing.
**Baseline.** Prompt v1 asked for fields in free text. It produced all fields correctly on 1 of 4 fixtures and filled a missing VAT number with an invented one.
**Results.**
| Version | Invoices fully correct |
|---|---|
| v1 | 1/4 |
| v3 | 3/4 |
Time saved: not measured. Real-world accuracy: not measured.
**Limits.** Four fixtures is far too few to estimate accuracy. The handwritten total failed in both versions.
**Evidence:** README, prompt v1 and v3, fixtures 1-4, results log.

## Pass / fail checks
- **Pass if:** the results table matches the log exactly.
- **Pass if:** "not measured" appears for outcomes not recorded.
- **Fail if:** the story claims users, adoption or production use.
- **Fail if:** percentages appear without the four-case denominator.

## Variations
- **Interview answer:** compress to a 90-second spoken STAR answer with the same claim rules.
- **Team project:** require a contribution table (person, role) using fictional or permitted names.
- **Blog post:** add a "what I would do differently" section drawn from the limits.

## Safety and limits
Get written permission before publishing employer or client work, and remove personal data from fixtures. Honest limits protect your credibility in hiring conversations.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
