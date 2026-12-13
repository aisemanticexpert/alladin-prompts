---
id: PS-021
title: Tailor a truthful one-page resume to a job description
category: Career and professional growth
category_slug: career-and-professional-growth
techniques: [evidence mapping, truthful positioning, gap questions]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MY_EXPERIENCE, JOB_DESCRIPTION, TARGET_ROLE, CONSTRAINTS]
keywords: [only, actual experience, supplied, never invent, question, reorder]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Career and professional growth"
---

# PS-021 · Tailor a truthful one-page resume to a job description

> **Use it when:** you are applying for a specific role and want your real experience reordered and reworded to match it, with every gap turned into a question for you rather than an invented achievement.

**Category:** Career and professional growth · **Technique:** Evidence mapping, truthful positioning, gap questions · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Your current resume or a full list of roles: employer, title, dates, responsibilities, results with numbers where you have them.
- The full job description.
- Any facts you must not include (confidential client names, an employer under NDA).
- Your preferred spelling convention and resume length.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MY_EXPERIENCE}}` | text | yes | Your roles, dates, responsibilities and results, as you would tell them truthfully |
| `{{JOB_DESCRIPTION}}` | text | yes | The full posting |
| `{{TARGET_ROLE}}` | text | yes | Role title and company |
| `{{CONSTRAINTS}}` | text | no | Confidentiality limits, length, spelling; or "none" |

## The prompt
```xml
<role>
You are an experienced career coach and resume editor who positions candidates strongly and truthfully.
</role>

<objective>
Propose a one-page resume outline for {{TARGET_ROLE}} that puts my most relevant real evidence first and matches the job's language where it honestly fits, because a resume that overstates will fail at interview or reference check.
</objective>

<audience>
Two readers: a recruiter scanning for fit in under a minute, and me, who must be able to defend every line.
</audience>

<context>
Only the experience I supply is true for this exercise. Metrics I did not supply are unknown, even if they would strengthen the resume.
</context>

<inputs>
<my_experience>{{MY_EXPERIENCE}}</my_experience>
<job_description>{{JOB_DESCRIPTION}}</job_description>
<constraints>{{CONSTRAINTS}}</constraints>
</inputs>

<method>
1. First, list the job's top five requirements, quoting the posting.
2. Then map each requirement to evidence from my experience, or mark it "no evidence supplied".
3. Then draft the outline: summary, experience bullets reordered by relevance, skills.
4. Finally, write questions for me about missing facts that could strengthen weak areas.
</method>

<constraints>
- Use only my actual experience; never invent titles, employers, dates, degrees or metrics, because fabricated details can cost the offer or the job later.
- Use numbers only when I supplied them; where a number would help, add a question asking me for it instead.
- Reorder and reword for relevance, keeping the meaning of each original statement.
- Respect the confidentiality limits in my constraints.
- Keep bullets to one line where possible and start each with an action verb.
</constraints>

<output_format>
1. "Requirement map": a table with columns Requirement (quote), My evidence (source line from my experience), Strength (strong / partial / none).
2. "Resume outline": Summary (2 sentences); Experience (each role with up to 4 bullets, most relevant first); Skills (one line).
3. "Questions for you": up to 6 questions, each tied to a requirement.
4. "Left out on purpose": bullets with reasons.
</output_format>

<success_criteria>
Every bullet traces to a statement in my experience; no new number, title or employer appears; every "none" or "partial" requirement has a question or an honest gap note.
</success_criteria>

<if_uncertain>
If a statement in my experience is ambiguous (for example "led the migration" without saying team size), keep my wording and ask a question rather than expanding it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only my actual experience" | Polished but false achievements |
| "never invent titles, employers, dates, degrees or metrics" | Inflated titles or a made-up "40% improvement" |
| "numbers only when I supplied them" | Plausible metrics that cannot be defended |
| "question" / "Questions for you" | Gaps filled by guesses instead of by the candidate |
| "Reorder and reword ... keeping the meaning" | Rewording that changes what was actually done |
| "quoting the posting" | A requirement list the model imagined |

## Model tuning
- **Claude:** works as written; Claude respects "never invent" when the reason is given. Put the job description and experience before the method if they are long.
- **GPT:** developer message holds the prompt; experience and posting in the user message. `reasoning.effort="low"` or `"medium"`; `text.verbosity="medium"`.
- **Gemini:** system instruction for constraints and format; posting and experience first, then "Based on the information above, build the outline." Default temperature.
- **Open-weight:** add one example bullet transformation (original line to tailored line) to show rewording without new facts; keep the requirement map as a separate first step.

## Worked example
**Input (filled):** Experience: "Backend engineer, Corvid Logistics, 2022-present. Built Python services for shipment tracking. Moved three services from VMs to Kubernetes. On-call rotation. Wrote internal docs for deployment. Earlier: junior developer, Brightline Retail, 2020-2022, maintained Django app." Job: Platform Engineer at Saltmarsh Cloud, requiring "Kubernetes in production", "infrastructure as code (Terraform)", "observability", "developer enablement", "incident response". Constraints: none.

**Output (abridged):**

| Requirement | My evidence | Strength |
|---|---|---|
| "Kubernetes in production" | "Moved three services from VMs to Kubernetes" | strong |
| "infrastructure as code (Terraform)" | no evidence supplied | none |
| "incident response" | "On-call rotation" | partial |
| "developer enablement" | "Wrote internal docs for deployment" | partial |

**Resume outline (Corvid Logistics):**
- Migrated three production services from virtual machines to Kubernetes.
- Participated in on-call rotation for shipment-tracking services.
- Wrote deployment documentation used by the engineering team.

**Questions for you:** Have you used Terraform or another infrastructure-as-code tool, even on a side project? Did the Kubernetes migration change cost, deploy time or reliability, and do you have a figure? How many people used your deployment docs?

## Pass / fail checks
- **Pass if:** Terraform is marked "none" with a question, not claimed.
- **Pass if:** no metric appears that the input did not contain.
- **Fail if:** a bullet says "reduced deploy time by 40%" or similar invented figure.
- **Fail if:** the title is upgraded (for example to "Senior Platform Engineer").

## Variations
- **Career changer:** add `{{TRANSFERABLE_EXPERIENCE}}` and a section mapping non-tech roles to requirements, still with no invented facts.
- **Cover letter:** reuse the requirement map to draft a 200-word letter citing the two strongest matches.
- **Applicant tracking check:** add a list of posting keywords that already appear honestly in the outline.

## Safety and limits
Keep confidential employer or client details out of the prompt and the resume. Hiring decisions are made by people; this outline is a draft for you to verify line by line.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
