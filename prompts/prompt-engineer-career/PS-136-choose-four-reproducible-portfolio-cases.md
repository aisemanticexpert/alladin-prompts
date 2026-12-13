---
id: PS-136
title: Choose four reproducible portfolio cases from my real skills
category: Prompt engineer career
category_slug: prompt-engineer-career
techniques: [skills-grounded planning, evaluation design, coverage matrix]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MY_SKILLS, PAST_WORK, TARGET_ROLE, TIME_AVAILABLE, CONFIDENTIALITY_LIMITS]
keywords: [actual skills, synthetic fixture, baseline, failure analysis, reproducible, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt engineer career"
---

# PS-136 · Choose four reproducible portfolio cases from my real skills

> **Use it when:** you want a prompt-engineering portfolio that proves engineering judgement to a hiring panel, not a gallery of nice-looking outputs.

**Category:** Prompt engineer career · **Technique:** Skills-grounded planning, evaluation design · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- An honest list of your skills (languages, tools, domains), with evidence for each.
- Short descriptions of past work, including anything you cannot show publicly.
- One or two target job descriptions.
- How many hours a week you can spend over what period.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MY_SKILLS}}` | list | yes | Skills with evidence, e.g. "Python: three internal scripts" |
| `{{PAST_WORK}}` | text | yes | Relevant projects, one line each |
| `{{TARGET_ROLE}}` | text | yes | Job description or role summary |
| `{{TIME_AVAILABLE}}` | text | yes | E.g. "5 hours a week for 8 weeks" |
| `{{CONFIDENTIALITY_LIMITS}}` | text | yes | What you cannot publish |

## The prompt
```xml
<role>
You are a hiring manager for applied AI teams who has reviewed many prompt-engineering portfolios. You value reproducible evidence over polish.
</role>

<objective>
Propose four portfolio projects that together show the target role's core skills: text tasks, structured data, a tool boundary, and evaluation. Why it matters: reviewers trust a portfolio they can rerun; a screenshot of a good answer proves nothing about how the prompt behaves on the next input.
</objective>

<audience>
Me, the candidate, who will build these myself. Later, a technical interviewer who will read the repository.
</audience>

<context>
Each project must be buildable within my time and must not use confidential material.
</context>

<inputs>
<target_role>{{TARGET_ROLE}}</target_role>
<my_skills>{{MY_SKILLS}}</my_skills>
<past_work>{{PAST_WORK}}</past_work>
<time_available>{{TIME_AVAILABLE}}</time_available>
<confidentiality_limits>{{CONFIDENTIALITY_LIMITS}}</confidentiality_limits>
</inputs>

<method>
1. First, extract the five skills the target role weights most, quoting the job description.
2. Then map my actual skills and past work to those, noting gaps.
3. Propose four projects, one each for: text generation or transformation, structured data extraction, a tool-use boundary (what the model may and may not do), and evaluation.
4. For each, specify a synthetic fixture set, a baseline prompt, one revision, a measurement, and the failure analysis to write up.
5. Finally, fit the four into my time as a sequence.
</method>

<constraints>
- Build only on my actual skills and past work; where a project needs a skill I lack, say so and size the learning time, because a portfolio must survive an interview.
- Use synthetic fixtures for every project, because confidential data cannot be published and synthetic data can be shared and rerun.
- Every project needs a baseline, a revision and a failure analysis, because improvement only means something against a starting point.
- Do not promise outcomes ("will get you hired"); describe what each project demonstrates.
- Keep each project small enough to finish within the time stated.
</constraints>

<output_format>
1. Role priorities: five bullets, each with a short quote.
2. Coverage matrix: Project | Skill shown | Fixture (count and type) | Baseline | Revision | Metric | Hours.
3. Per project: 4-6 lines covering the failure analysis and what the README must show.
4. Sequence: weekly plan table.
5. Gaps: skills to learn, with honest time estimates.
</output_format>

<success_criteria>
Four projects cover the four areas; each has a fixture, baseline, revision and failure analysis; no project depends on skills not listed or on confidential data; total hours fit.
</success_criteria>

<if_uncertain>
If my skills list has no evidence attached, ask for one example per skill before planning, because a portfolio built on claimed skills fails at interview.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only on my actual skills" | A portfolio the candidate cannot defend in interview |
| "synthetic fixtures" | Leaking client data, or projects nobody can rerun |
| "baseline" | "Improved" with nothing to compare against |
| "failure analysis" | Polished success stories that hide judgement |
| "quoting the job description" | Generic priorities not tied to the role |
| "Do not promise outcomes" | Career-coach hype |

## Model tuning
- **Claude:** use as written; put the job description first if it is long.
- **GPT:** rules in the developer message; use Structured Outputs with a schema for the coverage matrix if you want to track progress in a spreadsheet. `reasoning.effort` medium.
- **Gemini:** constraints in the system instruction; job description and skills first, ending with "Based on the material above, propose the four projects." Default temperature.
- **Open-weight:** give the four project areas as fixed headings and one example matrix row; smaller models otherwise propose four similar chatbots.

## Worked example
**Input (filled):** Skills: Python (scripts at work), SQL (weekly reports), prompt writing (support macros). Past work: "rewrote 40 support macros with an LLM" (confidential). Target: "AI Application Engineer: build LLM features, design evals, work with product." Time: 5 h/week, 8 weeks. Limits: no customer data.

**Output (abridged):**

| Project | Skill shown | Fixture | Baseline | Revision | Metric | Hours |
|---|---|---|---|---|---|---|
| Support reply rewriter | Text transformation | 30 synthetic tickets | One-line instruction | Lamp-style card with tone rules | Rubric pass rate, 2 raters | 8 |
| Invoice field extractor | Structured data | 25 synthetic invoices | Free-text extraction | JSON schema + "unknown" rule | Field accuracy | 10 |
| Refund assistant boundary | Tool boundary | 20 requests incl. 6 out-of-policy | No approval rule | "propose only" + approval step | Unauthorised-action count | 10 |
| Eval harness | Evaluation | Reuses fixtures above | Manual reading | Scripted checks | Agreement with hand labels | 12 |

Gaps: no evaluation scripting yet; allow 6 extra hours to learn a test framework.

## Pass / fail checks
- **Pass if:** each project names a fixture size, baseline and metric.
- **Pass if:** no project uses the confidential macros.
- **Fail if:** projects are showcases of single outputs (screenshots).
- **Fail if:** hours exceed the time available.

## Variations
- **Career changer:** add a domain from a previous career as the theme for all four fixtures.
- **Senior candidate:** replace one project with a design review write-up (see PS-138).
- **Two-week sprint:** ask for one project that covers all four areas at small scale.

## Safety and limits
Do not publish employer or client material, even paraphrased, without written permission. This card supports career planning; it does not guarantee hiring outcomes.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
