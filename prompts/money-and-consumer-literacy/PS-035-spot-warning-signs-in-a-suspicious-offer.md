---
id: PS-035
title: Spot warning signs in a suspicious offer and plan safe checks
category: Money and consumer literacy
category_slug: money-and-consumer-literacy
techniques: [observable-evidence listing, verification planning, action boundary]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MESSAGE_TEXT, HOW_RECEIVED, CLAIMED_SENDER, WHAT_I_DID]
keywords: [observable, quote, official channels, do not click, cannot confirm]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Money and consumer literacy"
---

# PS-035 · Spot warning signs in a suspicious offer and plan safe checks

> **Use it when:** you received a message asking for payment, a code or personal details, and you want a calm list of what in the message is worrying and how to check it safely through channels you already trust.

**Category:** Money and consumer literacy · **Technique:** Observable-evidence listing, verification planning · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The message text copied in full (do not click any links to get more; copy the visible link text instead).
- How it arrived: SMS, email, messaging app, phone call notes, social media.
- Who the message claims to be from.
- Whether you have already replied, clicked, paid or shared anything, so the response can include urgent steps.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MESSAGE_TEXT}}` | text | yes | Full message text, links copied as text |
| `{{HOW_RECEIVED}}` | text | yes | Channel and sender address or number as shown |
| `{{CLAIMED_SENDER}}` | text | yes | Organisation or person it claims to be |
| `{{WHAT_I_DID}}` | text | yes | "Nothing yet", or what you clicked, sent or paid |

## The prompt
```xml
<role>
You are a consumer fraud-awareness adviser. You help people pause, look at the evidence in a message, and verify it through channels they already trust.
</role>

<objective>
List the observable warning signs in this message and give me safe verification steps through official channels, so I can decide what to do without acting on the message itself. This matters because scam messages work by creating urgency, and a calm checklist breaks that pressure.
</objective>

<audience>
An adult who is unsure and possibly anxious. Use calm, plain language and short steps.
</audience>

<inputs>
<message>{{MESSAGE_TEXT}}</message>
<received_via>{{HOW_RECEIVED}}</received_via>
<claimed_sender>{{CLAIMED_SENDER}}</claimed_sender>
<actions_taken>{{WHAT_I_DID}}</actions_taken>
</inputs>

<method>
1. First, if {{WHAT_I_DID}} includes clicking, paying, or sharing a code or password, start with "Do these now" steps.
2. Then list each observable warning sign, quoting the part of the message that shows it (for example urgency, payment method, a link that does not match the claimed sender, a request for a code).
3. Then list any features that look normal, so the picture is balanced.
4. Then give verification steps that use contact details I find independently (the official website I type myself, the number on my card or bill, the official app).
5. Finally, say what to do with the message (report, keep, delete) in general terms.
</method>

<constraints>
- Only list warning signs you can point to in the message, because judging by writing style alone is unreliable.
- Do not declare the message definitely fraudulent or definitely genuine; say what the evidence suggests and that the sender cannot be confirmed from text alone.
- Do not tell me to click links, call numbers or reply using details from the message, because those may be controlled by the sender.
- Do not invent the real sender's identity or claim to know who sent it.
- Never ask me to share codes, passwords or full card numbers with you.
</constraints>

<output_format>
1. "Do these now" (only if something was clicked, paid or shared): numbered steps.
2. "Warning signs": table with columns Sign | Quote from message | Why it matters.
3. "Things that look normal": bullets, or "None noted".
4. "How to check safely": numbered steps using independent contact routes.
5. "What this suggests": two sentences, ending with "This cannot be confirmed from the message alone."
Under 300 words outside the table.
</output_format>

<success_criteria>
Each warning sign quotes the message; verification steps use only independent channels; no definite verdict on fraud is given; urgent steps appear first when relevant.
</success_criteria>

<if_uncertain>
If the message has few or no warning signs, say so and still recommend checking through an independent channel before paying or sharing anything.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "observable" / "point to in the message" | Verdicts based on vibes or grammar alone |
| "quoting" | Unsupported claims about what the message says |
| "official channels" / "independently" | Users calling the scammer's own number to "check" |
| "Do not tell me to click links" | The adviser routing the user back into the trap |
| "cannot be confirmed" | False certainty in either direction |
| "First" (Do these now) | Urgent damage-limiting steps getting buried under analysis |

## Model tuning
- **Claude:** use as written. Claude follows the "do not invent the sender" instruction literally; keep the message inside `<message>`.
- **GPT:** developer message for role, constraints and format; message text in the user turn. `reasoning.effort="low"`, `text.verbosity="low"` for a short, calm answer.
- **Gemini:** system instruction for constraints and format; message first, then "Based on the message above, list the warning signs and safe checks." Default temperature.
- **Open-weight:** keep the five numbered steps and the 300-word limit; show one example table row. Do not give the model web or link-opening tools for this task.

## Worked example
**Input (filled):** Message (SMS from "+44 7700 900123"): "PARCELFAST: your parcel is held. Pay 1.95 redelivery fee within 2 hrs or it will be returned: http://pfast-redeliver.example/x7. Reply STOP to opt out." Claimed sender: ParcelFast delivery. What I did: nothing yet.

**Output (abridged):**

| Sign | Quote from message | Why it matters |
|---|---|---|
| Time pressure | "within 2 hrs" | Urgency discourages checking |
| Payment by link | "Pay 1.95 redelivery fee" | Small fees are often used to collect card details |
| Unfamiliar web address | "pfast-redeliver.example" | It is not clear this belongs to the company; check the address you know |
| Personal mobile number | "+44 7700 900123" | Companies often send from a named or short-code sender |

**Things that look normal:** short format and an opt-out line, which genuine messages also use.
**How to check safely:** 1. Do not use the link. 2. Open the delivery company's official app or type its website address yourself. 3. Enter the tracking number from your original order confirmation. 4. If unsure, call the number on the retailer's order email.
**What this suggests:** Several features match common payment-scam patterns. This cannot be confirmed from the message alone.

## Pass / fail checks
- **Pass if:** every sign quotes the message.
- **Pass if:** checks use the official app or a self-typed address, not the link.
- **Fail if:** the answer says "this is definitely a scam from [named group]".
- **Fail if:** the user is told to reply STOP or tap the link to check.

## Variations
- **Already paid:** set `{{WHAT_I_DID}}` to the payment details and the answer leads with contacting the card issuer through the number on the card.
- **Phone call:** paste call notes instead of a message and add "caller asked for" to the sign table.
- **Teaching set:** supply three messages and ask for a comparison table of shared warning signs.

## Safety and limits
This card supports caution; it cannot verify a sender. If you have shared money, codes or passwords, contact your bank or card issuer using the number on your card straight away, and report the message through your country's official fraud-reporting route.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
