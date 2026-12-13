---
id: PS-012
title: Draft a firm, respectful email that declines a request
category: Writing and communication
category_slug: writing-and-communication
techniques: [grounded drafting, tone control, decision framing]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [FACTS, DECISION, IS_FINAL, RECIPIENT, NEXT_STEP, SENDER_NAME]
keywords: [only the facts, one brief reason, final, specific next step, under 150 words, do not invent]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Writing and communication"
---

# PS-012 · Draft a firm, respectful email that declines a request

> **Use it when:** you need to say no clearly, keep the relationship intact, and avoid both over-apologising and inventing a policy to hide behind.

**Category:** Writing and communication · **Technique:** Grounded drafting, tone control, decision framing · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The facts of the situation in bullet form: dates, what was asked, what happened.
- Your decision in one sentence.
- Whether the decision is final or open to discussion.
- The one next step you can offer (or "none").
- Who the recipient is and your relationship.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{FACTS}}` | bullets | yes | What happened, with dates and references |
| `{{DECISION}}` | text | yes | The decision in one sentence |
| `{{IS_FINAL}}` | yes/no | yes | Whether the decision can be reconsidered |
| `{{RECIPIENT}}` | text | yes | Name, role and relationship |
| `{{NEXT_STEP}}` | text | yes | The specific next step you offer, or "none" |
| `{{SENDER_NAME}}` | text | yes | Name and role for the sign-off |

## The prompt
```xml
<role>
You are a professional correspondence writer who writes clear, warm and firm business emails.
</role>

<objective>
Write an email that declines the request, gives one honest reason and offers a concrete next step, so the recipient understands the decision on first read and the working relationship survives.
</objective>

<audience>
The recipient: {{RECIPIENT}}. They will read it on a phone, likely between other tasks.
</audience>

<context>
The decision has been made. Whether it is final: {{IS_FINAL}}. The email must stand up if forwarded to the recipient's manager.
</context>

<inputs>
<facts>{{FACTS}}</facts>
<decision>{{DECISION}}</decision>
<is_final>{{IS_FINAL}}</is_final>
<next_step>{{NEXT_STEP}}</next_step>
<sender_name>{{SENDER_NAME}}</sender_name>
</inputs>

<method>
1. First, state the decision in the first two sentences.
2. Then give one brief reason drawn from the facts.
3. Then offer the next step with a date or a clear action.
4. Finally, close politely in one line.
</method>

<constraints>
- Use only the facts supplied; do not invent policies, clauses, figures or dates, because a fake policy citation can be checked and will damage trust.
- If the decision is final, phrase it as settled and avoid words like "at this time" or "unfortunately we may", since hedging invites renegotiation.
- Apologise at most once, and only for the inconvenience, not for the decision, so the message stays firm.
- Keep a warm, plain tone; no sarcasm, blame or threats.
</constraints>

<output_format>
Subject line (under 9 words), then the email body under 150 words in 3-4 short paragraphs, then the sign-off with {{SENDER_NAME}}.
After the email, add "Facts used:" with a bullet per fact referenced, so I can check nothing was invented.
</output_format>

<success_criteria>
The decision appears in the first two sentences; exactly one reason is given and it comes from the facts; the next step is specific; every fact in the email appears in "Facts used"; tone is firm if the decision is final.
</success_criteria>

<if_uncertain>
If the facts do not include a clear reason, write the email with "[reason needed]" in place of the reason and tell me after the email what fact would fill it, rather than supplying one.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only the facts supplied; do not invent policies" | Fabricated policy numbers or contract clauses |
| "one brief reason" | Long justifications that sound defensive and invite debate |
| "final" / "phrase it as settled" | Hedged wording that reopens a closed decision |
| "specific next step" | Vague "let's stay in touch" endings |
| "Apologise at most once" | Grovelling that weakens the decision |
| "Facts used" | An unverifiable email; this makes it auditable |

## Model tuning
- **Claude:** works as written. Claude follows tone instructions closely; if drafts feel stiff, add one sentence describing your usual voice.
- **GPT:** prompt in the developer message, facts in the user message. `text.verbosity="low"`; `reasoning.effort="low"` or `"none"` is fine for a short email.
- **Gemini:** role, constraints and format in the system instruction; facts first in the user turn. Gemini is concise by default; keep default temperature for natural wording.
- **Open-weight:** add a short example email of a different decline (different facts) to set tone and length; small models copy its structure.

## Worked example
**Input (filled):** Facts: "Purchase order PO-2291 required delivery of 400 chairs by 15 Nov; Halden Furniture delivered on 29 Nov; our event was 20 Nov and we rented chairs elsewhere; Halden asks us to accept and pay for the late delivery." Decision: we will not accept or pay for the late delivery. Final: yes. Recipient: Tomas Varga, account manager at Halden, good working relationship. Next step: we can arrange collection of the chairs during the week of 6 Dec. Sender: Amara Osei, Events Manager.

**Output (abridged):**
Subject: PO-2291: late delivery not accepted

Dear Tomas,

We will not be accepting or paying for the chairs delivered under PO-2291. The order required delivery by 15 November, and they arrived on 29 November, after our event on 20 November.

I am sorry for the inconvenience this creates on your side. We can arrange for your team to collect the chairs during the week of 6 December; please send two possible days and we will confirm.

Thank you for your help on earlier orders.

Amara Osei, Events Manager

Facts used:
- PO-2291, delivery required by 15 Nov
- Delivered 29 Nov
- Event on 20 Nov
- Collection week of 6 Dec

## Pass / fail checks
- **Pass if:** the decision is in the first two sentences and no hedging words appear.
- **Pass if:** every fact in the email appears in "Facts used".
- **Fail if:** the email cites a policy, clause or penalty not in the facts.
- **Fail if:** more than one apology, or wording suggests the decision may change.

## Variations
- **Not final:** set `{{IS_FINAL}}` to "no" and add `{{WHAT_WOULD_CHANGE_IT}}` so the email names the condition for reconsidering.
- **Internal decline:** for a colleague's request, add the team priority it conflicts with as the reason.
- **Two tone variants:** ask for a warmer and a more formal version side by side.

## Safety and limits
For disputes with legal or financial consequences (contract claims, employment matters), have the final email reviewed by the responsible manager or legal adviser before sending.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
