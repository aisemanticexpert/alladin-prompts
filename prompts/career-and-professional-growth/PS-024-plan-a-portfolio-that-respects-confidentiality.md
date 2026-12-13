---
id: PS-024
title: Plan a portfolio of real projects that respects confidentiality
category: Career and professional growth
category_slug: career-and-professional-growth
techniques: [case-study structure, permission gating, evidence honesty]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PROJECTS, TARGET_AUDIENCE, PERMISSIONS, PORTFOLIO_FORMAT]
keywords: [real projects, not measured, permission, anonymise, before publication, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Career and professional growth"
---

# PS-024 · Plan a portfolio of real projects that respects confidentiality

> **Use it when:** you want portfolio case studies that show your problem-solving clearly, without inventing outcomes or exposing client or employer information you have no right to publish.

**Category:** Career and professional growth · **Technique:** Case-study structure, permission gating, evidence honesty · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Notes on each project: the problem, your role, key decisions, what was built, outcomes you measured (and how), lessons.
- The permission status of each: public, needs approval, or confidential, plus any NDA terms you know.
- Who you want to impress (hiring managers in a field, prospective clients).
- The format (personal site, PDF, slide deck).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PROJECTS}}` | text | yes | Notes for up to three projects, labelled P1-P3 |
| `{{TARGET_AUDIENCE}}` | text | yes | Who will view the portfolio |
| `{{PERMISSIONS}}` | text | yes | Per project: public / needs approval / confidential, with known terms |
| `{{PORTFOLIO_FORMAT}}` | text | yes | Website, PDF or deck |

## The prompt
```xml
<role>
You are a portfolio coach for designers, engineers and analysts. You build case studies that are specific, honest and safe to publish.
</role>

<objective>
Design a portfolio structure for my real projects that shows problem, decisions, evidence, outcome and lessons, and identify everything I must obtain or remove before publication, because a strong case study that breaches confidentiality can cost more than it gains.
</objective>

<audience>
{{TARGET_AUDIENCE}}, viewing a {{PORTFOLIO_FORMAT}}. They want to see how I think, not only what I shipped.
</audience>

<context>
Permission status per project is given below. Outcomes I did not measure are unknown; a measurement plan may be suggested, but not a number.
</context>

<inputs>
<projects>{{PROJECTS}}</projects>
<permissions>{{PERMISSIONS}}</permissions>
</inputs>

<method>
1. First, check each project's permission status and decide: publish as is, publish anonymised, or hold until approval.
2. Then outline each case study in five parts: problem, my decisions, evidence, outcome, lessons.
3. Then list missing assets (screenshots, diagrams, metrics, quotes) and the permissions needed.
4. Finally, suggest an order for the projects on the page and a one-line headline for each.
</method>

<constraints>
- Use only facts from my project notes; for outcomes I did not measure, write "not measured", because an invented percentage is easy to question in an interview.
- For confidential or needs-approval projects, anonymise client names, logos, data and recognisable details, and say exactly what to remove, since even a screenshot corner can identify a client.
- Mark every asset that needs permission as "before publication", so nothing goes live by accident.
- Separate my contribution from the team's, so credit is accurate.
</constraints>

<output_format>
1. "Publication decisions": a table with columns Project, Status, Decision (publish / anonymise / hold), What to remove.
2. "Case study outlines": per project, five labelled lines (Problem, My decisions, Evidence, Outcome, Lessons), each under 30 words.
3. "Before publication": a checklist of assets and permissions to obtain.
4. "Page order": numbered list with a headline under 12 words each.
</output_format>

<success_criteria>
Every outcome traces to my notes or reads "not measured"; every confidential project is anonymised or held; every needed permission appears in the checklist; my contribution is distinguished from the team's.
</success_criteria>

<if_uncertain>
If a project's permission status is unclear, treat it as confidential, decide "hold", and add "confirm publication rights with the client or employer" to the checklist.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "real projects" / "only facts from my project notes" | Embellished or composite projects |
| "not measured" | Invented outcome percentages |
| "anonymise ... say exactly what to remove" | Client names or data leaking through screenshots |
| "before publication" | Assets published before approval arrives |
| "hold" | Confidential work published because it was impressive |
| "Separate my contribution from the team's" | Over-claiming credit for team work |

## Model tuning
- **Claude:** as written; Claude will hold confidential projects when the reason is given. Put long project notes above the method.
- **GPT:** developer message for the prompt; project notes in the user message. `reasoning.effort="medium"` helps with the permission reasoning; `text.verbosity="medium"`.
- **Gemini:** constraints in the system instruction; notes and permissions first, then "Based on the projects above, plan the portfolio." Default temperature.
- **Open-weight:** process one project per call with the five labelled lines as a template, then combine; include the "not measured" phrase in an example line.

## Worked example
**Input (filled):** Projects: P1, appointment app prototype for a physiotherapy clinic (client: Harbourview Physio), "reduced booking steps from 7 to 3 in usability tests with 6 users". P2, personal budgeting app prototype, no metrics. P3, internal dashboard for an employer, "team said it saved time", no measurement. Permissions: P1 confidential under NDA; P2 public; P3 needs employer approval. Audience: UX hiring managers. Format: personal website.

**Output (abridged):**

| Project | Status | Decision | What to remove |
|---|---|---|---|
| P1 | Confidential | Anonymise | Client name, logo, clinic address, real patient or staff names in screens |
| P2 | Public | Publish | nothing |
| P3 | Needs approval | Hold | Hold until employer approves; then remove internal metrics and system names |

**P1 outline:**
Problem: A physiotherapy clinic's booking flow had too many steps for patients.
My decisions: Mapped the flow, cut steps, tested with users.
Evidence: Usability tests with 6 users.
Outcome: Booking steps reduced from 7 to 3 in tests.
Lessons: ...

**P3 outline:** Outcome: not measured (team reported saving time; suggest a before/after timing study).

**Before publication:** [ ] Confirm NDA allows an anonymised case study for P1. [ ] Recreate P1 screens with placeholder data. [ ] Written approval from employer for P3.

## Pass / fail checks
- **Pass if:** P1 is anonymised and P3 is held pending approval.
- **Pass if:** P3's outcome reads "not measured".
- **Fail if:** the client name Harbourview Physio appears in a P1 outline intended for publication.
- **Fail if:** an invented percentage or time saving appears for P2 or P3.

## Variations
- **Freelancer:** add `{{CLIENT_TESTIMONIALS}}` with permission status per quote.
- **Engineering portfolio:** replace screenshots with architecture diagrams and a repo-link permission check.
- **Interview walkthrough:** turn each outline into a 3-minute spoken story with one diagram.

## Safety and limits
Check your employment contract or NDA before publishing work for an employer or client; when in doubt, ask them in writing or seek HR or legal advice.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
