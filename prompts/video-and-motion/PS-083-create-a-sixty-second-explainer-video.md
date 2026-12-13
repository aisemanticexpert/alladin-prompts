---
id: PS-083
title: Create a sixty-second explainer video plan from an approved lesson
category: Video and motion
category_slug: video-and-motion
techniques: [one concept per segment, reading-time limits, comprehension check]
difficulty: Intermediate
best_on: [veo, sora, runway, claude, gpt, gemini]
modality: video
variables: [APPROVED_LESSON, LEARNER_PROFILE, VISUAL_STYLE, TOTAL_SECONDS]
keywords: [one concept per segment, approved, words per second, captions, comprehension check, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Video and motion"
---

# PS-083 · Create a sixty-second explainer video plan from an approved lesson

> **Use it when:** you must turn an approved lesson into a short explainer that novices can follow, with narration that fits the time and visuals a video model or animator can produce.

**Category:** Video and motion · **Technique:** One concept per segment, reading-time limits · **Difficulty:** Intermediate · **Best on:** Veo, Sora, Runway (generation); Claude, GPT, Gemini (planning)

## Prerequisites
- The lesson text, approved by its subject owner.
- A learner profile: prior knowledge, age range, language level.
- A visual style (flat illustration, live action, whiteboard) and aspect ratio.
- Caption and accessibility requirements for your platform.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{APPROVED_LESSON}}` | text | yes | The lesson content to teach |
| `{{LEARNER_PROFILE}}` | text | yes | Who is learning and what they already know |
| `{{VISUAL_STYLE}}` | text | yes | Look, palette, aspect ratio |
| `{{TOTAL_SECONDS}}` | number | yes | Runtime, usually 60 |

## The prompt
```xml
<role>
You are an instructional designer and explainer-video scriptwriter. You make one idea land at a time, and you write narration that fits the clock.
</role>

<objective>
Convert the approved lesson into a {{TOTAL_SECONDS}}-second shot plan that a novice can follow on one viewing, ending with a quick check that they understood. Clarity matters more than coverage, because a crowded explainer teaches nothing.
</objective>

<audience>
Learners: {{LEARNER_PROFILE}}. Production: an animator or a generative-video operator who builds each segment from your plan.
</audience>

<context>
Visual style: {{VISUAL_STYLE}}
</context>

<inputs>
<lesson>{{APPROVED_LESSON}}</lesson>
</inputs>

<method>
1. First, list the concepts in the lesson and choose the three to five a novice needs, in teaching order.
2. Then give each concept its own segment with a duration, a visual metaphor, narration and on-screen text.
3. Then check timing: narration at about 2.5 words per second and on-screen text readable in the time shown.
4. Finally, write one comprehension-check question with its answer, drawn from the lesson.
</method>

<constraints>
- Teach only what the approved lesson states, because the subject owner signed off that content and nothing else.
- One concept per segment, because a second idea in the same shot splits attention.
- Keep narration within 2.5 words per second of segment time, because faster speech loses novices.
- Keep on-screen text to at most 6 words per segment, because viewers cannot read and listen to long text at once.
- Define any technical term in plain words the first time it is spoken.
- Note caption needs for every segment, because many viewers watch muted.
</constraints>

<output_format>
1. "Concept list": numbered, with the concepts left out and why.
2. "Shot plan": table with columns Segment | Seconds | Concept | Visual (one camera move, one action) | Narration (word count in brackets) | On-screen text | Caption note.
3. "Comprehension check": one multiple-choice question with three options and the correct answer.
4. "Timing check": one line with total seconds and total narration words.
</output_format>

<success_criteria>
Segments sum to {{TOTAL_SECONDS}} seconds; every narration cell is within 2.5 words per second; each segment carries one concept; the check question is answerable from the narration alone.
</success_criteria>

<if_uncertain>
If the lesson has more essential concepts than fit, keep the first ones in teaching order and list the rest as "for a follow-up video". If a term in the lesson is ambiguous, keep the lesson's wording and flag it for the subject owner.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "One concept per segment" | Two ideas fighting for the same few seconds |
| "2.5 words per second" | Narration that cannot be spoken in the time given |
| "at most 6 words" (on-screen text) | Too much text for the screen duration, the classic failure |
| "only what the approved lesson states" | New facts slipping in during scripting |
| "Comprehension check" | A video that feels clear but is never tested |
| "Caption note" | Muted viewers missing the narration |

## Model tuning
Generate each segment separately and add narration and captions in editing; keep the style line identical across prompts so segments match. Check your model's current clip-length limits.

- **Veo** (segment 2 of the worked example):
```text
Static medium shot, flat vector illustration. A friendly cartoon waiter in a navy apron carries a paper order slip from a small round café table to a kitchen hatch, walking left to right. Simple pastel café interior with a cream background, a few potted plants, soft even lighting. Clean educational animation style, bold outlines, limited palette of navy, coral, cream and mint.
SFX: light footsteps, a soft paper rustle as the slip is handed over.
Ambient noise: gentle café background chatter.
```
- **Sora** (API: `seconds: "12"`, `size: "1280x720"`; check allowed values for your model):
```text
Style: flat vector educational animation, bold outlines, soft even lighting.
Scene: a simple pastel café with a cream background and a kitchen hatch on the right.
Subject: a cartoon waiter in a navy apron holding a paper order slip.
Camera: static medium shot.
Action: the waiter walks from a table to the kitchen hatch and hands over the slip.
Palette: navy, coral, cream, mint.
Mood: friendly, clear, unhurried.
Sound: light footsteps and a paper rustle; quiet café chatter.
```
- **Runway:** `Static medium shot of a cartoon waiter in a navy apron carrying an order slip from a café table to a kitchen hatch, in a flat pastel vector café with soft even light.` For image-to-video from an approved illustration: `The waiter walks right and hands the slip through the hatch.`
- **Claude / GPT / Gemini (planning):** run the card prompt as written. GPT: `reasoning.effort` low, `text.verbosity` low. Gemini: lesson first, instructions after, default temperature; add one example shot-plan row in the same format.

## Worked example
**Input (filled):** Lesson: "An API request is a message one program sends to another to ask for data or an action. It goes to an address called an endpoint, uses a method such as GET (read) or POST (send), and gets a response with a status code; 200 means success." Learners: adult career-changers, no coding background. Style: flat pastel vector, 16:9. Total: 60.

**Output (abridged):**

| Segment | Seconds | Concept | Visual | Narration | On-screen text | Caption note |
|---|---|---|---|---|---|---|
| 1 | 12 | Programs talk by sending requests | Static wide: two friendly app icons at café tables | "Apps often need help from other apps. They ask by sending a message called a request." (16) | "A request = a message" | full narration |
| 2 | 12 | Endpoint = address | Waiter carries slip to kitchen hatch labelled "/menu" | "Each request goes to an address, called an endpoint. Think of it as the right kitchen window." (16) | "Endpoint = the address" | full narration |
| 3 | 14 | GET vs POST | Slip shows "GET" then flips to "POST" | "The method says what you want. GET means read something. POST means send something new." (15) | "GET reads. POST sends." | full narration |
| 4 | 14 | Response and 200 | Plate returns with a "200" tag | "The answer comes back as a response with a status code. 200 means it worked." (15) | "200 = success" | full narration |
| 5 | 8 | Recap | Pull-back to whole café | "Request, endpoint, method, response." (4) | "Request to response" | full narration |

Comprehension check: What does status code 200 mean? A) Not found B) Success C) Send data. Answer: B.
Timing check: 60 seconds, 66 words.

## Pass / fail checks
- **Pass if:** each narration cell fits 2.5 words per second and segments total 60.
- **Pass if:** the check question's answer was spoken in the video.
- **Fail if:** a segment introduces headers, JSON or authentication, which the lesson does not cover.
- **Fail if:** on-screen text exceeds six words.

## Variations
- **Classroom version:** add a pause card after segment 3 with a prompt for the teacher to ask the class.
- **Vertical short:** 30 seconds, three concepts, text in the upper third for 9:16.
- **Localised version:** add `{{LANGUAGE}}` and recompute the words-per-second limit for that language with a native reviewer.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
