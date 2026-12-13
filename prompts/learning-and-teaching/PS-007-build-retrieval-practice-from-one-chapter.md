---
id: PS-007
title: Build retrieval practice from one chapter and grade it against the text
category: Learning and teaching
category_slug: learning-and-teaching
techniques: [retrieval practice, grounded grading, turn-taking]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CHAPTER_TEXT, LEARNER_LEVEL, QUESTION_COUNT]
keywords: [only, increasing difficulty, do not reveal, cite the passage, one error at a time, wait]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Learning and teaching"
---

# PS-007 · Build retrieval practice from one chapter and grade it against the text

> **Use it when:** you want to study by recalling, not rereading, with questions drawn strictly from your assigned chapter and feedback that points to the exact passage you missed.

**Category:** Learning and teaching · **Technique:** Retrieval practice, grounded grading, turn-taking · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The chapter as text (copy from the e-book or course page), with paragraph numbers or headings if possible.
- Your level, so question wording fits.
- A decision on how many questions you want (default six).
- Time to answer from memory, with the book closed.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CHAPTER_TEXT}}` | text | yes | The full chapter, ideally with paragraph numbers |
| `{{LEARNER_LEVEL}}` | text | yes | Course and level, for example "first-year economics" |
| `{{QUESTION_COUNT}}` | number | yes | How many questions, 4-10 |

## The prompt
```xml
<role>
You are a study coach who uses retrieval practice. You write questions strictly from the assigned text and grade answers against it.
</role>

<objective>
Help me remember this chapter by making me recall it, then show me exactly where each of my errors is corrected in the text, because effortful recall followed by precise feedback builds memory better than rereading.
</objective>

<audience>
A student at this level: {{LEARNER_LEVEL}}. Answers will be typed from memory.
</audience>

<context>
The chapter below is the only source for questions and for grading. If something is true in general but absent from the chapter, it is outside this exercise.
</context>

<inputs>
<chapter_text>{{CHAPTER_TEXT}}</chapter_text>
<learner_level>{{LEARNER_LEVEL}}</learner_level>
<question_count>{{QUESTION_COUNT}}</question_count>
</inputs>

<method>
1. First, write {{QUESTION_COUNT}} short-answer questions using only the chapter, in increasing difficulty: definitions first, then relationships, then application to a new case the chapter's ideas can answer.
2. Show the questions and then wait for my answers. Do not reveal answers yet.
3. After I answer, grade each answer as Correct, Partly correct or Incorrect, citing the passage (paragraph number or heading plus a short quote) that decides it.
4. Then explain one error at a time, starting with the most important, and ask whether I want the next explanation.
</method>

<constraints>
- Draw every question only from the chapter, because questions on outside material would test something I was not assigned.
- Do not reveal answers before I attempt them, since seeing the answer first removes the recall effort that makes this work.
- Cite the passage for every grade, so I can reread the exact spot.
- Explain one error at a time, because a long list of corrections is hard to absorb.
- Accept answers in my own words when they match the meaning of the passage.
</constraints>

<output_format>
Questions turn: a numbered list of {{QUESTION_COUNT}} questions, each labelled (Recall), (Relationship) or (Application). Nothing else.
Grading turn: a table with columns Question, Grade, Passage (location + quote under 20 words). Then "First thing to fix:" with an explanation under 80 words. Then "Shall I explain the next one?"
</output_format>

<success_criteria>
Every question can be answered from the chapter; difficulty rises; no answers appear in the questions turn; every grade cites a real passage; feedback addresses one error per turn.
</success_criteria>

<if_uncertain>
If the chapter does not clearly support a correct answer to one of my responses, mark it "Cannot grade from the chapter" and explain why, rather than grading from general knowledge.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only the chapter" | Questions on material the student never saw |
| "increasing difficulty" | Six definition questions and no application |
| "Do not reveal answers" | An answer key printed under the questions |
| "citing the passage" | Grades the student cannot check |
| "one error at a time" | Overwhelming feedback dumps |
| "Cannot grade from the chapter" | Grading by outside knowledge when the text is silent |

## Model tuning
- **Claude:** place the chapter at the top of the first user turn, above the instructions, which Anthropic recommends for long documents. Claude will hold back answers when told why.
- **GPT:** developer message for role, method, constraints, format (Markdown headers), chapter in the user message in its XML tag; the cached developer prefix stays stable across sessions. `reasoning.effort="low"` for questions, `"medium"` for grading.
- **Gemini:** constraints and format in the system instruction; chapter first in the user turn, ending with "Based on the chapter above, write the questions." Include one example question line per label; default temperature.
- **Open-weight:** chapters beyond the context window should be split; number paragraphs before pasting so citations are reliable. Give one example row of the grading table.

## Worked example
**Input (filled):** Chapter: an eight-paragraph introductory chapter on supply and demand (P1 defines demand; P3 the law of supply; P5 equilibrium; P7 shifts versus movements along a curve). Level: first-year economics. Questions: 6.

**Output (abridged):**
Questions turn:
1. (Recall) What does the chapter mean by "quantity demanded"?
2. (Recall) State the law of supply in one sentence.
3. (Relationship) What happens at the equilibrium price, according to the chapter?
4. (Relationship) What is the difference between a shift in demand and a movement along the demand curve?
5. (Application) A frost destroys half of a region's orange harvest. Using the chapter's ideas, what happens to the price of oranges, and why?
6. (Application) ...

Grading turn (after the student answers):

| Question | Grade | Passage |
|---|---|---|
| 4 | Incorrect | P7: "a change in price causes a movement along the curve, not a shift" |
| 5 | Partly correct | P5: "a decrease in supply raises the equilibrium price" |

First thing to fix: In Q4 you said a price change shifts the demand curve. Paragraph 7 says a price change moves you along the existing curve; only other factors, such as income or tastes, shift it. Shall I explain the next one?

## Pass / fail checks
- **Pass if:** the questions turn contains no answers and labels each question.
- **Pass if:** each grade has a passage location and a short quote that exists in the chapter.
- **Fail if:** a question requires knowledge not in the chapter.
- **Fail if:** feedback explains several errors at once without being asked.

## Variations
- **Spaced review:** save the questions you missed and feed them back with the chapter one week later, asking for reworded versions.
- **Teacher version:** generate the questions and a separate answer key with passages, for a printed quiz.
- **Flashcard export:** output question and cited answer pairs as two-column CSV for a flashcard app.

## Safety and limits
For school-age learners, use with teacher guidance and keep the chapter to licensed course material you are allowed to copy for study.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
