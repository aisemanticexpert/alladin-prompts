---
id: PS-048
title: Prepare open, non-leading sales discovery questions
category: Marketing and sales
category_slug: marketing-and-sales
techniques: [question design, bias avoidance, concrete-example elicitation]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PRODUCT_CATEGORY, BUYER_ROLE, WHAT_WE_KNOW, CALL_LENGTH]
keywords: [open, avoid leading, recent example, exactly eight, presuppose]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Marketing and sales"
---

# PS-048 · Prepare open, non-leading sales discovery questions

> **Use it when:** you have a first call with a prospective buyer and want questions that reveal their real workflow, budget process and current alternatives, instead of questions that steer them toward your product.

**Category:** Marketing and sales · **Technique:** Question design, bias avoidance · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The product category (described generically, for example "appointment scheduling software", not your brand pitch).
- The buyer's role and type of organisation.
- What you already know about this account (from their website, a form fill, or a referral), so questions do not ask for things you already have.
- The call length.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PRODUCT_CATEGORY}}` | text | yes | Generic category of what you sell |
| `{{BUYER_ROLE}}` | text | yes | Role and organisation type |
| `{{WHAT_WE_KNOW}}` | text | yes | Facts already known about the account |
| `{{CALL_LENGTH}}` | text | yes | e.g. "30 minutes" |

## The prompt
```xml
<role>
You are a sales coach who trains account executives in evidence-based discovery: listening for how buyers work today before talking about any product.
</role>

<objective>
Write a discovery guide of exactly eight open questions for a first call with a {{BUYER_ROLE}} about {{PRODUCT_CATEGORY}}, covering their workflow, budget and approval process, and current alternatives, so the seller learns facts that determine fit. This matters because leading questions produce polite agreement, not information, and deals built on that agreement stall later.
</objective>

<audience>
An account executive who will run the call and take notes.
</audience>

<context>
This is a first call; the buyer has not seen a demo. Discovery comes before any pitch.
</context>

<inputs>
<known_facts>{{WHAT_WE_KNOW}}</known_facts>
<call_length>{{CALL_LENGTH}}</call_length>
</inputs>

<method>
1. First, list what the seller needs to learn in three areas: workflow, budget and approval process, current alternatives (including doing nothing).
2. Then write exactly eight open questions spread across those areas, ordered from easy to more sensitive.
3. Make two of the eight ask for a concrete recent example ("Tell me about the last time ...").
4. Then add, for each question, one neutral follow-up probe and a note on what to listen for.
5. Finally, check every question against the constraints and rewrite any that fail.
</method>

<constraints>
- Use open questions (starting with what, how, tell me about, walk me through), because yes/no questions end the conversation.
- Avoid leading questions and anything that presupposes adoption or a problem ("How much time would our tool save you?"), because buyers tend to agree with the framing and the seller learns nothing.
- Do not mention the seller's product or features in the questions, because discovery is about their world.
- Do not ask for information already listed as known, because it wastes the buyer's time.
- Keep each question under 25 words, because long questions confuse on a call.
</constraints>

<examples>
<example>
Leading (avoid): "Isn't it frustrating to handle rescheduling by phone?"
Open (use): "Walk me through what happens when a patient needs to move an appointment."
</example>
</examples>

<output_format>
Table with columns # | Area | Question | Follow-up probe | Listen for. Exactly eight rows, with the two recent-example questions marked "(example)" in the Question cell. Then one line: "Time plan" suggesting how to fit them into {{CALL_LENGTH}}.
</output_format>

<success_criteria>
Exactly eight questions; all open; two ask for a recent concrete example; none mentions the product or presupposes adoption; all under 25 words.
</success_criteria>

<if_uncertain>
If the buyer role or category is too vague to write specific questions, write the eight questions in a generic form and add one line naming what detail would make them sharper.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly eight" | Bloated lists that will not fit a call |
| "open questions" | Yes/no questions that end the conversation |
| "Avoid leading questions" | Framing that produces agreement instead of facts |
| "presupposes adoption" | "How would you use our tool" questions in discovery |
| "concrete recent example" | Generalities ("we're always busy") instead of evidence |
| "Do not ask for information already listed" | Wasting the buyer's time with known facts |

## Model tuning
- **Claude:** use as written; the single contrast example in `<examples>` is enough, as Claude generalises from reasons.
- **GPT:** developer message for role, constraints and format; account details in the user turn. `reasoning.effort="low"`, `text.verbosity="low"`. Zero-shot works, but keep the example to anchor "leading" vs "open".
- **Gemini:** system instruction for constraints and format; context first, then "Based on the account details above, write the discovery guide." Keep the example; Google recommends few-shot examples. Default temperature.
- **Open-weight:** add two more leading/open example pairs and keep "exactly eight" and "under 25 words" numeric; check the count afterwards.

## Worked example
**Input (filled):** Category: appointment scheduling software. Buyer: practice manager at a three-doctor clinic. Known: "Uses a paper diary plus a shared spreadsheet; enquired via website form about reminders." Call length: 30 minutes.

**Output (abridged):**

| # | Area | Question | Follow-up probe | Listen for |
|---|---|---|---|---|
| 1 | Workflow | Walk me through how an appointment gets booked today, from first contact to the diary. | Who else touches it? | Handoffs, tools |
| 2 | Workflow | Tell me about the last time a patient needed to change an appointment. (example) | What happened next? | Time spent, channel |
| 3 | Workflow | How do patients find out about their appointment beforehand at the moment? | How did that come about? | Existing reminders |
| 4 | Alternatives | What have you tried or looked at to handle bookings differently? | What happened with that? | Past tools, reasons dropped |
| 5 | Alternatives | What would happen if you kept things as they are for another year? | Who would feel that most? | Urgency, cost of inaction |
| 6 | Budget | How does the clinic usually decide on a new software purchase? | Who is involved? | Approvers, steps |
| 7 | Budget | Tell me about the last tool or service the clinic bought. (example) | How long did that take? | Real buying process, timing |
| 8 | Budget | What else is competing for time or money this year? | How are those ranked? | Priorities, timing |

**Time plan:** 3 minutes on introductions, about 3 minutes per question, 3 minutes to agree next steps.

## Pass / fail checks
- **Pass if:** exactly eight rows, two marked "(example)".
- **Pass if:** no question names the product or a feature.
- **Fail if:** a question like "Would automated reminders help you?" appears.
- **Fail if:** the guide asks what tools they use for bookings, which is already known.

## Variations
- **Renewal call:** change the areas to outcomes since purchase, unmet needs, and decision process for renewal.
- **Partner discovery:** replace budget with joint goals and incentives.
- **Practice mode:** add "then role-play the buyer, answering one question at a time and waiting for my next question".

## Safety and limits
Discovery should collect only business information needed for the conversation; avoid recording personal or patient data, and follow your organisation's call-recording consent rules.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
