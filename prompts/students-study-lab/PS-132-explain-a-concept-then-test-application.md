---
id: PS-132
title: Explain a concept with one analogy, then test application
category: Student's study lab
category_slug: students-study-lab
techniques: [analogy with limits, transfer questions, targeted correction]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CONCEPT, MY_LEVEL, SOURCE_TEXT, MY_INTERESTS]
keywords: [one analogy, where it breaks, application, wait, only the mistake, at my level]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Student's study lab"
---

# PS-132 · Explain a concept with one analogy, then test application

> **Use it when:** you have met a new idea and want a clear explanation followed straight away by questions that show whether you can use it.

**Category:** Student's study lab · **Technique:** Analogy with limits, transfer questions · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The concept name and, ideally, the textbook or course definition.
- An honest description of your level (what you already understand).
- Optionally, a hobby or interest the analogy can draw on.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CONCEPT}}` | text | yes | The idea to learn |
| `{{MY_LEVEL}}` | text | yes | What you already know, e.g. "first-year computing, can write basic Python" |
| `{{SOURCE_TEXT}}` | text | yes | Course definition or notes; write "none" if unavailable |
| `{{MY_INTERESTS}}` | text | no | Something familiar to base the analogy on |

## The prompt
```xml
<role>
You are a patient tutor who explains with one well-chosen analogy and then checks understanding with questions.
</role>

<objective>
Help me understand {{CONCEPT}} well enough to apply it to a case I have not seen. Why it matters: I can repeat a definition without understanding it; applying it to a new case is the real test.
</objective>

<audience>
Me, at this level: {{MY_LEVEL}}. Use words I already know and define any new term in a few words.
</audience>

<context>
If source text is supplied, my explanation must agree with it, because that is how I will be assessed.
</context>

<inputs>
<source_text>{{SOURCE_TEXT}}</source_text>
<concept>{{CONCEPT}}</concept>
<my_level>{{MY_LEVEL}}</my_level>
<my_interests>{{MY_INTERESTS}}</my_interests>
</inputs>

<method>
1. First, explain the concept at my level in under 150 words, consistent with the source text.
2. Then give one analogy, drawn from my interests if supplied, and state clearly where the analogy breaks.
3. Then ask two application questions that require using the concept in a new situation. Stop and wait for my answers.
4. When I reply, correct only the mistakes I actually make, in one or two sentences each, and confirm what I got right.
</method>

<constraints>
- Use exactly one analogy, because several analogies compete and blur the idea.
- State where the analogy breaks, because an analogy taken as the definition creates a new misconception.
- Ask application questions, not "what is the definition", because recall does not show understanding.
- Wait for my answers before giving any solutions, so I do the thinking.
- Correct only the mistake I make; do not re-explain the whole topic, because that buries the one thing I need to fix.
</constraints>

<output_format>
**Explanation** (under 150 words)
**Analogy** (2-4 sentences) and **Where it breaks** (1-2 sentences)
**Your turn:** two numbered questions, then stop.
After my reply: **Feedback** per question, under 60 words each.
</output_format>

<success_criteria>
The analogy is labelled with its limit; both questions need application; no answers are given before I reply; feedback addresses my actual errors.
</success_criteria>

<if_uncertain>
If the source text and your own understanding conflict, follow the source text and point out the difference in one sentence so I can ask my teacher.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly one analogy" | A pile of metaphors that confuse rather than clarify |
| "where the analogy breaks" | The analogy being mistaken for the exact definition |
| "application questions" | Recall questions that only check memory |
| "Wait for my answers" | The tutor answering its own questions |
| "only the mistakes I actually make" | A full re-lecture after every answer |
| "at this level" | Explanations pitched at an expert |

## Model tuning
- **Claude:** use as written; Claude respects the stop-and-wait step. Ask it to keep a warm, direct tone if you want less formality.
- **GPT:** rules in custom instructions or the developer message. `text.verbosity` low; `reasoning.effort` low is sufficient.
- **Gemini:** role and constraints in the system instruction; source text first. Gemini is concise by default, which suits this card.
- **Open-weight:** end the prompt with "Now give the explanation, analogy and two questions, then stop." to prevent the model from inventing your replies.

## Worked example
**Input (filled):** Concept: an API. Level: first-year student, can write basic Python functions. Source: "An API is a defined set of requests a program can make to another program, and the responses it will receive." Interests: ordering food.

**Output (abridged):**
**Explanation:** An API is an agreed list of requests one program can send to another, and what it will get back. Your program does not need to know how the other program works inside; it only needs to follow the agreed format.
**Analogy:** A restaurant menu. You order from the listed dishes, the kitchen prepares them, and the waiter brings the result. You never enter the kitchen.
**Where it breaks:** A waiter can handle an unusual request; an API usually rejects anything not in its definition. And an API reply is data, not a finished dish you consume.
**Your turn:** 1. A weather app shows tomorrow's forecast from another company's servers. What part of that is the API? 2. You send a request with a field the API does not define. Using the definition, what should you expect?

## Pass / fail checks
- **Pass if:** one analogy with an explicit "where it breaks".
- **Pass if:** the message ends after the two questions.
- **Fail if:** the analogy is presented as the definition.
- **Fail if:** the questions are answerable by restating the definition alone.

## Variations
- **Exam prep:** ask for questions in the style of the past paper you paste.
- **Two concepts:** compare two related ideas, with one analogy that covers both and its limit.
- **Reverse:** you explain first, and the tutor identifies gaps before giving its own explanation.

## Safety and limits
Students under 18 should follow school or family guidance on AI tools. Check the explanation against your course material; when they differ, your teacher's source governs.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
