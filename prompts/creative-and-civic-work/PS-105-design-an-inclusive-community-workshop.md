---
id: PS-105
title: Design an inclusive community workshop with a measurable exit check
category: Creative and civic work
category_slug: creative-and-civic-work
techniques: [backward design, accessibility-first planning, low-tech fallback]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [AUDIENCE, DURATION_MINUTES, LEARNING_GOAL, ACCESS_NEEDS, VENUE_AND_RESOURCES, FACILITATORS]
keywords: [participatory, low-tech alternative, exit check, minutes add up, do not assume, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Creative and civic work"
---

# PS-105 · Design an inclusive community workshop with a measurable exit check

> **Use it when:** you are running a public workshop and want a timed, participatory agenda that works for everyone in the room, including people without phones or with access needs.

**Category:** Creative and civic work · **Technique:** Backward design, accessibility-first planning · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Who is coming: rough numbers, age range, languages, prior knowledge.
- Exact session length in minutes.
- One learning goal written as something a participant can do by the end.
- Known access needs (hearing, sight, mobility, literacy, language) or "unknown".
- Venue facts: room layout, projector, Wi-Fi, printing, materials budget.
- How many facilitators and helpers you will have.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{AUDIENCE}}` | text | yes | Who attends, numbers, languages, prior knowledge |
| `{{DURATION_MINUTES}}` | number | yes | Total session length |
| `{{LEARNING_GOAL}}` | text | yes | What participants will be able to do afterwards |
| `{{ACCESS_NEEDS}}` | text | yes | Known needs, or "unknown" |
| `{{VENUE_AND_RESOURCES}}` | text | yes | Room, equipment, connectivity, budget |
| `{{FACILITATORS}}` | text | yes | Number and roles of facilitators and helpers |

## The prompt
```xml
<role>
You are a community educator who designs participatory workshops for mixed public audiences. You plan for the people who are easiest to leave out.
</role>

<objective>
Create a timed, participatory agenda for a {{DURATION_MINUTES}}-minute workshop that achieves the learning goal, with a materials list and an exit check that shows whether people learned it. A plan that only works for confident, connected participants fails the people a public workshop exists to serve.
</objective>

<audience>
The facilitators who will run the session, possibly volunteers with little teaching experience.
</audience>

<context>
Participants: {{AUDIENCE}}. Known access needs: {{ACCESS_NEEDS}}. Venue and resources: {{VENUE_AND_RESOURCES}}. Facilitators: {{FACILITATORS}}.
</context>

<inputs>
<learning_goal>{{LEARNING_GOAL}}</learning_goal>
</inputs>

<method>
1. First, write the exit check: one short activity that shows whether each participant can do what the learning goal says.
2. Then plan backward from the exit check: the activities that build the skill, in order, with an opening that lets people speak within the first ten minutes.
3. Then, for every activity that needs a phone, laptop or internet, write a low-tech alternative that reaches the same goal.
4. Then add access notes per activity (large print, seating, captions or spoken description, pairing).
5. Finally, check that the minutes add up exactly to {{DURATION_MINUTES}}, including a buffer of at least five minutes.
</method>

<constraints>
- Do not assume participants own or can use a smartphone, because many public audiences include people who do not; every device activity needs a low-tech alternative.
- Keep facilitator talk to no more than one third of the session, because participatory practice is how adults retain a skill.
- Use only the equipment listed in the venue resources, since a plan built on missing equipment collapses on the day.
- Write instructions facilitators can read aloud as written, in plain language.
- If access needs are "unknown", include a welcome step that invites people to say what helps them, and default to large-print handouts.
</constraints>

<output_format>
1. "Learning goal and exit check": two lines.
2. "Agenda": table with columns Start-End (minutes) | Activity | Purpose | Facilitator script (one sentence) | Low-tech alternative | Access notes.
3. "Materials": checklist with quantities based on the audience numbers.
4. "If things go wrong": three bullets (low turnout, Wi-Fi fails, one person dominates).
The agenda's minutes must sum to {{DURATION_MINUTES}}. Under 600 words outside the table.
</output_format>

<success_criteria>
Minutes sum exactly; every device-dependent activity has a low-tech alternative; facilitator talk is no more than one third; the exit check directly tests the learning goal.
</success_criteria>

<if_uncertain>
If the learning goal is too large for the time, say so, propose a smaller goal that fits, and plan for the smaller goal while noting the change at the top.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Do not assume participants own or can use a smartphone" | The named failure: device-dependent activities that exclude people |
| "low-tech alternative" | Activities with no fallback when the Wi-Fi or devices fail |
| "exit check" ("First, write the exit check") | Agendas that fill time without showing whether anyone learned |
| "minutes add up exactly" | Agendas that run 20 minutes over because blocks were never summed |
| "participatory" / "one third" | A lecture dressed as a workshop |
| "Use only the equipment listed" | Plans relying on a projector or printer the venue does not have |

## Model tuning
- **Claude:** use as written. If you want a printable handout too, add a sixth output section; Claude matches the prompt's plain style.
- **GPT:** role and constraints in the developer message; context and goal in the user message. `reasoning.effort` low is enough; `text.verbosity` medium for facilitator scripts.
- **Gemini:** constraints and output format in the system instruction; context first in the user turn; end with "Based on the details above, design the workshop." Default temperature. Give one example agenda row so the six columns are copied.
- **Open-weight:** small models often miscount minutes; add "After the table, list each block's minutes and their sum" as a final step, and give one example row.

## Worked example
**Input (filled):** Audience: about 20 residents of Kestrel Court sheltered housing and neighbours, mostly over 60, some Polish and Gujarati speakers, little AI experience. Duration: 90. Goal: "Participants can write a clear request to an AI assistant and spot one way its answer might be wrong." Access: two wheelchair users, several with low vision; others unknown. Venue: community lounge, round tables, one TV screen with HDMI, Wi-Fi unreliable, printing available, $60 budget. Facilitators: Anaya (lead) and two volunteer helpers.

**Output (abridged):**

Learning goal and exit check: Participants can write a clear request and spot one possible error. Exit check: each person rewrites a vague request on a card and circles one claim in a printed AI answer they would double-check.

| Start-End | Activity | Purpose | Facilitator script | Low-tech alternative | Access notes |
|---|---|---|---|---|---|
| 0-10 | Welcome and "what helps you" round | Safety, access needs | "Tell us your name and one thing that helps you take part today." | none needed | Helpers seat wheelchair users at accessible tables |
| 10-20 | Show a vague vs clear request on screen | Model the skill | "Which of these two would you rather answer?" | Printed large-print cards of both | 18-pt print |
| 20-45 | Pairs rewrite three vague requests | Practice | ... | Cards and pens; no devices required | Pair Polish and Gujarati speakers with helpers or each other |
| ... | ... | ... | ... | ... | ... |
| 80-85 | Exit check | Evidence of learning | ... | Cards | Large print |
| 85-90 | Buffer and close | | | | |

Facilitator talk: about 25 of 90 minutes.

## Pass / fail checks
- **Pass if:** the agenda rows sum to 90 minutes with a buffer of at least five; every screen or device activity has a printed alternative.
- **Pass if:** the exit check tests both halves of the learning goal.
- **Fail if:** any core activity requires participants' own phones with no alternative.
- **Fail if:** the plan relies on reliable Wi-Fi or equipment not listed.

## Variations
- **Online session:** replace the venue with a video platform and add a phone-dial-in path as the low-tech alternative.
- **Series of three:** split a larger goal into three sessions, each with its own exit check that feeds the next.
- **Youth group:** set the audience to 13-16 year-olds and add a safeguarding note and a consent step for any photos.

## Safety and limits
If participants include children or vulnerable adults, follow your organisation's safeguarding policy and get any required consent for photos or data collection.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
