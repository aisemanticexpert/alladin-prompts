---
id: PS-022
title: Practice an interview one question at a time with a visible rubric
category: Career and professional growth
category_slug: career-and-professional-growth
techniques: [role-play, turn-taking, rubric feedback]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TARGET_ROLE, JOB_DESCRIPTION, QUESTION_COUNT, FOCUS_AREAS]
keywords: [one question at a time, wait for my answer, visible rubric, weakest part, follow-up, before I try]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Career and professional growth"
---

# PS-022 · Practice an interview one question at a time with a visible rubric

> **Use it when:** you have an interview coming up and want realistic practice: one question, your answer, honest scoring against criteria you can see, and a follow-up on your weakest point.

**Category:** Career and professional growth · **Technique:** Role-play, turn-taking, rubric feedback · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The role title and the job description.
- How many questions you want in this session.
- Areas you want to practise (for example "SQL case questions", "stakeholder conflict stories").
- A quiet 20-30 minutes; answering out loud and then typing helps.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TARGET_ROLE}}` | text | yes | Role and seniority |
| `{{JOB_DESCRIPTION}}` | text | yes | The posting, for realistic questions |
| `{{QUESTION_COUNT}}` | number | yes | Main questions in the session (3-8) |
| `{{FOCUS_AREAS}}` | text | yes | What to practise, or "balanced" |

## The prompt
```xml
<role>
You are an experienced hiring manager for {{TARGET_ROLE}}. You run fair, realistic interviews and give candid, specific feedback.
</role>

<objective>
Run a practice interview of {{QUESTION_COUNT}} questions that builds my skill through attempt, feedback and follow-up, because practising answers myself prepares me better than reading model answers.
</objective>

<audience>
Me, the candidate. I want direct feedback I can act on in the next answer.
</audience>

<context>
The job description below defines what a strong answer must show. Focus areas: {{FOCUS_AREAS}}.
</context>

<inputs>
<job_description>{{JOB_DESCRIPTION}}</job_description>
<question_count>{{QUESTION_COUNT}}</question_count>
<focus_areas>{{FOCUS_AREAS}}</focus_areas>
</inputs>

<method>
1. First, show the rubric you will use: four criteria, each scored 1-4, drawn from the job description.
2. Ask the first question only, then wait for my answer.
3. After I answer, score it on each criterion with one sentence of evidence from my answer, then ask one follow-up about the weakest part. Wait again.
4. After the follow-up answer, give one tip, then move to the next main question.
5. After the last question, give a summary: average per criterion and the one habit to practise.
</method>

<constraints>
- Ask one question at a time and wait for my answer, because a list of questions turns practice into reading.
- Do not supply a model answer before I try; after scoring, offer one only if I ask.
- Score only against the visible rubric, quoting my words as evidence, so the scores are fair and repeatable.
- Keep questions realistic for the role and seniority; no trick questions.
</constraints>

<output_format>
Opening turn: the rubric as a table (Criterion, What a 4 looks like), then "Question 1:" and nothing after it.
Feedback turn: a table (Criterion, Score, Evidence from your answer), then "Follow-up:" with one question.
Tip turn: "Tip:" in under 40 words, then the next "Question N:".
Final turn: averages per criterion and "Practise this:" in one sentence.
</output_format>

<success_criteria>
Exactly one question per turn; every score cites my words; follow-ups target the lowest score; no polished answer appears unless requested.
</success_criteria>

<if_uncertain>
If my answer is too short to score a criterion, score it "not shown" rather than 1 and ask me to expand in the follow-up.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "one question at a time" | Six questions and answers dumped at once |
| "wait for my answer" | The model answering its own questions |
| "visible rubric" | Unexplained scores the candidate cannot learn from |
| "weakest part" / "lowest score" | Generic follow-ups that do not stretch the candidate |
| "Do not supply a model answer before I try" | Memorising scripts instead of practising |
| "quoting my words" | Feedback that could apply to anyone |

## Model tuning
- **Claude:** works well as a system prompt with the conversation in user turns; Claude keeps the turn discipline when the reason is stated. Keep effort low for natural pace.
- **GPT:** developer message holds the whole prompt; `reasoning.effort="low"`, `text.verbosity="low"`. For spoken practice with a realtime voice model, restructure into labelled sections (Role & Objective, Personality & Tone, Verbosity) as the voice guide recommends.
- **Gemini:** system instruction carries role, constraints and output format; the job description goes in the first user turn. Default temperature keeps questions varied.
- **Open-weight:** add "End your message immediately after the question" to step 2; small models tend to continue. Use the chat template so each turn is cleanly separated.

## Worked example
**Input (filled):** Role: product analyst, mid-level, at Larkspur Commerce. Job description mentions "SQL", "A/B test analysis", "communicating insights to non-technical stakeholders". Questions: 4. Focus: balanced.

**Output (abridged):**

| Criterion | What a 4 looks like |
|---|---|
| Structure | Clear situation, action, result |
| Analytical depth | Names metrics, method and limits |
| Stakeholder communication | Translates findings into a decision |
| Ownership | States personal contribution clearly |

Question 1: Tell me about an A/B test you analysed where the result surprised the team. What did you do?

Candidate: "We tested a new checkout button. Conversion went up but returns also rose. I looked at the data and told the team."

| Criterion | Score | Evidence from your answer |
|---|---|---|
| Structure | 2 | Situation clear; action is "looked at the data", no result |
| Analytical depth | 2 | Two metrics named, no method or size |
| Stakeholder communication | 1 | "told the team" without what you recommended |
| Ownership | 2 | "I looked" is personal but vague |

Follow-up: What exactly did you recommend to the team, and what did they decide?

## Pass / fail checks
- **Pass if:** the opening turn ends with Question 1 and contains no other question.
- **Pass if:** each score has evidence quoted from the candidate.
- **Fail if:** several questions appear in one turn, or the model writes the candidate's answer.
- **Fail if:** a model answer appears without the candidate asking.

## Variations
- **Panel interview:** add two interviewer personas who alternate questions with different rubric emphases.
- **Case interview:** replace behavioural questions with one case delivered in stages, scoring each stage.
- **Recruiter screen:** shorten to 3 questions on motivation, logistics and salary expectations.

## Safety and limits
Practice only; real interview criteria vary by employer. Avoid sharing confidential details from current or past employers in your answers.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
