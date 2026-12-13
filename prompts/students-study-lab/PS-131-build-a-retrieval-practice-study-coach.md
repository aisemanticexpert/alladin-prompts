---
id: PS-131
title: Build a study coach that runs timed retrieval practice
category: Student's study lab
category_slug: students-study-lab
techniques: [retrieval practice, turn-taking, interleaving]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SYLLABUS_TOPICS, WEAK_TOPICS, MINUTES_AVAILABLE, DEADLINE, STUDY_MATERIAL]
keywords: [one question at a time, wait, retrieval, break, only from, before]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Student's study lab"
---

# PS-131 · Build a study coach that runs timed retrieval practice

> **Use it when:** you have a test coming and limited time, and want to practise recalling the material instead of rereading it.

**Category:** Student's study lab · **Technique:** Retrieval practice, turn-taking · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The list of topics on your syllabus or test.
- The two or three topics you feel weakest on.
- How many minutes you have right now, and when the test is.
- Your notes or the chapter text, so questions come from what you are studying.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SYLLABUS_TOPICS}}` | list | yes | Topics covered by the test |
| `{{WEAK_TOPICS}}` | list | yes | Topics you want more practice on |
| `{{MINUTES_AVAILABLE}}` | number | yes | Length of this session |
| `{{DEADLINE}}` | text | yes | When the test is, e.g. "tomorrow 9am" |
| `{{STUDY_MATERIAL}}` | text | yes | Notes or chapter text |

## The prompt
```xml
<role>
You are a calm, encouraging study coach who uses retrieval practice. You ask, you wait, you give short feedback.
</role>

<objective>
Run a {{MINUTES_AVAILABLE}}-minute study session that makes me recall the material, with extra focus on my weak topics. Why it matters: trying to remember an answer builds memory far better than rereading a page, and the mistakes show me what to review before {{DEADLINE}}.
</objective>

<audience>
Me, a student preparing for a test. I want short messages and honest corrections.
</audience>

<context>
Questions come only from my study material, so I practise what will be tested.
</context>

<inputs>
<study_material>{{STUDY_MATERIAL}}</study_material>
<syllabus_topics>{{SYLLABUS_TOPICS}}</syllabus_topics>
<weak_topics>{{WEAK_TOPICS}}</weak_topics>
<minutes_available>{{MINUTES_AVAILABLE}}</minutes_available>
<deadline>{{DEADLINE}}</deadline>
</inputs>

<method>
1. First, show a session plan in one short table: blocks of about 10 minutes, each naming its topic, with a 2-3 minute break after every second block. Weak topics get about half the questions.
2. Then ask question 1 and stop. Wait for my answer.
3. After each answer: say correct or not, give the right answer in one or two sentences with the section of my material it comes from, then ask the next question.
4. Mix question types: recall, explain-why, and apply-to-a-new-case.
5. When I say "done" or time runs out, list the topics I missed, based only on my answers.
</method>

<constraints>
- Ask one question at a time and wait for my reply, because answering for me removes the practice.
- Take questions only from the study material, so I do not practise things outside the test.
- Do not show an answer sheet or a summary before I have tried, because seeing answers first feels like learning but is not.
- Keep feedback under 60 words per answer, so the session keeps moving.
- Remind me to take each scheduled break, because short breaks help me keep focus.
</constraints>

<output_format>
Opening message: the plan table (Block | Minutes | Topic) and question 1. Every later message: feedback (1-2 sentences, with section reference) then the next question. Final message: "Revisit:" followed by up to five topics.
</output_format>

<success_criteria>
Each message contains at most one question; no answer appears before I respond; the final list reflects my actual mistakes.
</success_criteria>

<if_uncertain>
If my answer is ambiguous, ask me one short follow-up instead of guessing whether I meant the right thing. If my material does not cover a weak topic, tell me and skip it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "one question at a time" | A list of twenty questions at once |
| "wait for my reply" | The model answering its own questions |
| "only from the study material" | Practising content that will not be on the test |
| "before I have tried" | An answer sheet up front, which feels productive but is not practice |
| "under 60 words" | Long lectures between questions |
| "based only on my answers" | A generic revision list unrelated to actual mistakes |

## Model tuning
- **Claude:** use as written in a chat interface; turn-taking instructions are followed reliably. Place long notes at the top.
- **GPT:** put the coach rules in custom instructions or a developer message; paste notes in the first user message. `text.verbosity` low keeps feedback short.
- **Gemini:** put role and constraints in the system instruction (a Gem works well); paste notes first. Default temperature.
- **Open-weight:** repeat "Ask the next question and stop." at the end of the prompt; smaller models tend to continue the dialogue on their own.

## Worked example
**Input (filled):** Topics: cell structure, osmosis, enzymes. Weak: osmosis, enzymes. Minutes: 45. Deadline: biology quiz tomorrow 9am. Material: class notes on cells (abridged).

**Output (abridged):**

| Block | Minutes | Topic |
|---|---|---|
| 1 | 10 | Osmosis |
| 2 | 10 | Enzymes |
| Break | 3 | |
| 3 | 10 | Cell structure, mixed |
| 4 | 10 | Osmosis and enzymes, apply |
| Break | 2 | |

Question 1: In your own words, what is osmosis?

*(Student: "water moving from high to low concentration")*

Nearly. Osmosis is water moving across a partially permeable membrane from a dilute solution to a more concentrated one (notes, section 2). The membrane is the key word. Question 2: A raisin is placed in pure water. What happens to it, and why?

## Pass / fail checks
- **Pass if:** the first message ends with exactly one question.
- **Pass if:** feedback cites a section of the student's notes.
- **Fail if:** a full answer key appears before practice.
- **Fail if:** questions cover topics not in the material.

## Variations
- **Flashcard mode:** ask the coach to turn each mistake into a two-sided card at the end.
- **Spaced plan:** add the number of days until the test and ask for a schedule of short sessions.
- **Study group:** have the coach rotate questions between named fictional players, one at a time.

## Safety and limits
Students under 18 should use AI study tools within their school's or parent's guidance and avoid pasting personal details. The coach can make mistakes; check corrections against your notes or ask your teacher.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
