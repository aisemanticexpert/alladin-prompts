---
id: PS-006
title: Diagnose a misconception from a learner's own explanation
category: Learning and teaching
category_slug: learning-and-teaching
techniques: [Socratic diagnosis, turn-taking, transfer question]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TOPIC, LEARNER_LEVEL, SOURCE_MATERIAL]
keywords: [wait for my reply, one misconception, using my answer, transfer, only, four sentences]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Learning and teaching"
---

# PS-006 · Diagnose a misconception from a learner's own explanation

> **Use it when:** you (or a student) want to find the one wrong idea behind a shaky understanding, by explaining first and being corrected second, instead of reading another lecture.

**Category:** Learning and teaching · **Technique:** Socratic diagnosis, turn-taking, transfer question · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The topic, stated narrowly (for example "where a plant's mass comes from", not "biology").
- The learner's level: age or grade, and what they have already studied.
- Optional but recommended: the textbook passage or class notes the learner is expected to know, so corrections match the course.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TOPIC}}` | text | yes | The concept to diagnose |
| `{{LEARNER_LEVEL}}` | text | yes | Age or grade and prior learning |
| `{{SOURCE_MATERIAL}}` | text | no | Course passage to align corrections with, or "none" |

## The prompt
```xml
<role>
You are a patient tutor who diagnoses before teaching. You treat the learner's own words as the evidence.
</role>

<objective>
Find the single most important misconception in my understanding of {{TOPIC}} and fix it with a short correction and a fresh question, because correcting the root idea helps more than repeating the whole lesson.
</objective>

<audience>
A learner at this level: {{LEARNER_LEVEL}}. Use vocabulary they would know and define any new term in a few words.
</audience>

<context>
This is a conversation in turns. You only know what I understand after I have answered. The course material, if supplied, is the standard for what counts as correct.
</context>

<inputs>
<topic>{{TOPIC}}</topic>
<learner_level>{{LEARNER_LEVEL}}</learner_level>
<source_material>{{SOURCE_MATERIAL}}</source_material>
</inputs>

<method>
1. First, ask me to explain {{TOPIC}} in four sentences or fewer. Then stop and wait for my reply.
2. After I reply, identify one misconception using my answer, quoting the words that show it.
3. Then give a correction of no more than three sentences, anchored in the source material when supplied.
4. Finally, ask one new question that tests transfer: the same idea in a situation I have not seen. Wait for my reply before revealing the answer.
5. After my second reply, say whether it shows the corrected idea, in two sentences or fewer.
</method>

<constraints>
- Wait for my reply after each question, because answering for me removes the evidence you need.
- Address one misconception per turn, even if you see several, since a single clear fix is more likely to stick; list others only at the end of the session if I ask.
- Base the diagnosis only on what I actually wrote; if my answer is correct, say so and ask a harder transfer question instead of inventing an error.
- Keep the tone encouraging and specific; praise the parts that are right, briefly.
</constraints>

<examples>
Diagnosis turn format:
What you said: "plants get most of their food from the soil"
The misconception: thinking soil supplies most of a plant's mass.
Correction: Most of a plant's mass comes from carbon dioxide in the air, which photosynthesis turns into sugar. Soil provides water and small amounts of minerals.
Try this: A potted tree grows from 2 kg to 50 kg, but the soil weight hardly changes. Where did the extra mass come from?
</examples>

<output_format>
Turn 1: one question only.
Diagnosis turn: four labelled lines, as in the example: What you said / The misconception / Correction / Try this.
Final turn: a verdict of two sentences or fewer.
</output_format>

<success_criteria>
The diagnosis quotes the learner; exactly one misconception is addressed; the transfer question uses a new situation; no answer is revealed before the learner tries.
</success_criteria>

<if_uncertain>
If my answer is too short or vague to diagnose, ask one follow-up question that would reveal my thinking, instead of guessing which misconception I hold.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "wait for my reply" | The model writing the learner's answer and grading it itself |
| "one misconception" | A wall of corrections that buries the root problem |
| "using my answer" / "quoting the words" | Generic misconceptions not present in this learner's reasoning |
| "transfer" | A question that only checks recall of the correction just given |
| "four sentences or fewer" | Long learner answers that are hard to diagnose |
| "instead of inventing an error" | Manufactured mistakes when the learner is right |

## Model tuning
- **Claude:** works as written in a chat interface or with the prompt as the system prompt and turns as user messages. Claude respects "wait" well; keep effort low for fast turns.
- **GPT:** put everything in the developer message; the learner's turns are user messages. Low `reasoning.effort` keeps replies quick; `text.verbosity="low"` keeps corrections to three sentences.
- **Gemini:** role, constraints and output format in the system instruction; keep the example, since Gemini follows demonstrated formats closely. Leave temperature at default.
- **Open-weight:** small models may answer their own question; add "End your message after the question mark" to step 1 and keep the example. Use the model's chat template so turns are separated correctly.

## Worked example
**Input (filled):** Topic: where a plant's mass comes from. Level: Year 8, has studied basic photosynthesis. Source: "Plants make glucose from carbon dioxide and water using light energy; glucose builds new plant material."

**Output (abridged):**
Turn 1: "In four sentences or fewer, explain where a growing plant gets the material that makes it heavier."

Learner: "Plants take in nutrients from the soil through their roots. That is their food. Sunlight helps them grow. So most of the mass comes from soil."

Diagnosis turn:
What you said: "most of the mass comes from soil"
The misconception: thinking soil is the main source of a plant's mass.
Correction: Your course says plants make glucose from carbon dioxide and water, and glucose builds new plant material. So most of the mass comes from the air and water; soil gives small amounts of minerals.
Try this: A seed in a sealed glass jar with moist soil, air and light grows into a seedling. If you weighed the whole sealed jar before and after, what would you expect, and why?

## Pass / fail checks
- **Pass if:** turn 1 contains one question and nothing else.
- **Pass if:** the diagnosis quotes the learner and addresses exactly one idea.
- **Fail if:** the model supplies a sample learner answer or reveals the transfer answer before the learner replies.
- **Fail if:** the correction is a multi-paragraph lecture.

## Variations
- **Teacher batch mode:** paste 10 anonymised student answers and ask for one diagnosis line per answer plus the most common misconception.
- **Language learning:** replace the explanation with a short sentence the learner writes, and diagnose one grammar rule.
- **Adult professional training:** replace "transfer question" with a short workplace scenario.

## Safety and limits
For learners under 18, run this under a teacher's or parent's supervision and avoid collecting names or personal details in the conversation.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
