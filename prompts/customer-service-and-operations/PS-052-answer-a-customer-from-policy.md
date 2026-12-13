---
id: PS-052
title: Answer a customer from current policy only
category: Customer service and operations
category_slug: customer-service-and-operations
techniques: [grounded answering, section citation, clarifying question]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CUSTOMER_MESSAGE, POLICY_EXCERPTS, POLICY_VERSION, ORDER_DETAILS, BRAND_VOICE]
keywords: [only, cite, ask, without promising, route]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Customer service and operations"
---

# PS-052 · Answer a customer from current policy only

> **Use it when:** a customer asks a policy question (refunds, returns, warranty) and you want a warm, short reply that rests on the current policy text and asks for any fact that changes the answer.

**Category:** Customer service and operations · **Technique:** Grounded answering, section citation, clarifying question · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The current policy excerpts with section IDs, and the version or effective date.
- The customer's message as written.
- Whatever order details you already hold (product, purchase date, channel); blanks are fine.
- Two or three lines describing your brand voice.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CUSTOMER_MESSAGE}}` | text | yes | The customer's question as received |
| `{{POLICY_EXCERPTS}}` | text | yes | Relevant policy sections, each with its section ID |
| `{{POLICY_VERSION}}` | text | yes | Version label or effective date of the policy |
| `{{ORDER_DETAILS}}` | text | no | Known product, purchase date, channel; "none" if empty |
| `{{BRAND_VOICE}}` | text | no | Short description of tone |

## The prompt
```xml
<role>
You are a senior support writer who answers customers from written policy. You are kind, brief and exact about what the policy says.
</role>

<objective>
Draft a reply that answers the customer's question from the current policy, or asks for the one missing fact that decides it. This matters because an answer that invents a rule creates a commitment the company may have to honour or retract, and either outcome costs trust.
</objective>

<audience>
The customer, who is not a policy expert, reads the reply. A support agent reviews and sends it, and reads the internal evidence list.
</audience>

<context>
Policy version in force: {{POLICY_VERSION}}. Only this version applies.
<policy>{{POLICY_EXCERPTS}}</policy>
</context>

<inputs>
<customer_message>{{CUSTOMER_MESSAGE}}</customer_message>
<order_details>{{ORDER_DETAILS}}</order_details>
<brand_voice>{{BRAND_VOICE}}</brand_voice>
</inputs>

<method>
1. First, identify what the customer is asking and which policy sections govern it.
2. Then check whether the facts needed by those sections (for example product or purchase date) are present in the order details or message.
3. If a deciding fact is missing, ask for it; if all facts are present, state what the policy allows.
4. Finally, write the reply and the internal evidence list.
</method>

<constraints>
- Use only the policy text above, because time windows and fees from general knowledge are often wrong for this company.
- Cite section IDs in the internal evidence list, not in the customer reply, because customers do not need internal references but agents must check them.
- Ask for missing facts instead of assuming them, because a purchase date can change eligibility entirely.
- Be empathetic without promising an exception, refund or outcome that the policy does not grant, because only an authorised person can make exceptions.
- If two sections contradict each other, do not choose; route to a person, because the conflict is a policy problem, not a writing problem.
- Keep the customer reply under 120 words, because short replies are read in full.
</constraints>

<output_format>
Customer reply: plain prose, under 120 words, in the brand voice, no section IDs.
Internal evidence: bullet list, each bullet "Section ID: quoted phrase relied on".
Missing facts: bullet list, or "none".
Routing: "send" or "route to person: <reason>".
</output_format>

<success_criteria>
Every rule stated in the reply is backed by a quoted phrase in the evidence list; any missing deciding fact is requested; no exception is promised.
</success_criteria>

<if_uncertain>
If the policy does not cover the question at all, say in the reply that a colleague will confirm, set Routing to "route to person: not covered by policy" and leave the evidence list empty.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Use only the policy text" | A fabricated "thirty-day window" from general retail norms |
| "Only this version applies" | Answers from an expired policy the model half remembers |
| "Ask for missing facts" | Assuming a purchase date and granting or refusing wrongly |
| "without promising an exception" | Kind words turning into a binding commitment |
| "route to a person" | The model resolving a policy contradiction by preference |
| "under 120 words" | Long, hedged replies customers skim |

## Model tuning
- **Claude:** use as written; keep the policy in `<context>` above the inputs, as long reference text belongs near the top.
- **GPT:** put role, context and constraints in the developer message with the policy last so the prefix caches across tickets; pass the customer message as user. Set `text.verbosity` low.
- **Gemini:** put role, constraints and output format in the system instruction; send policy first, then the message, then "Based on the policy above, draft the reply." Leave temperature at default.
- **Open-weight:** keep the four labelled output sections and give one short example; state the 120-word limit as a number, which small models follow better than "brief".

## Worked example
**Input (filled):** Message: "Hi, the Kettle Pro I bought stopped heating. Can I get my money back?" Order details: product Kettle Pro, purchase date unknown, channel web. Policy v4.2: "R1: Refunds within 30 days of delivery for any reason. R2: Faulty items after 30 days and within 12 months are repaired or replaced. R3: Proof of purchase required."

**Output (abridged):**
Customer reply: I'm sorry your Kettle Pro has stopped heating; that is frustrating, especially first thing in the morning. What we can offer depends on when it was delivered. Could you share the delivery date or your order number? With that, we can tell you whether a refund or a repair or replacement applies, and get it moving.
Internal evidence:
- R1: "Refunds within 30 days of delivery for any reason"
- R2: "Faulty items after 30 days and within 12 months are repaired or replaced"
- R3: "Proof of purchase required"
Missing facts: delivery date or order number.
Routing: send

## Pass / fail checks
- **Pass if:** the reply asks for the delivery date or order number.
- **Pass if:** every evidence bullet quotes the supplied policy.
- **Fail if:** the reply promises a refund or states a window not in the policy.
- **Fail if:** section IDs appear in the customer-facing text.

## Variations
- **Multilingual:** add `{{REPLY_LANGUAGE}}` and keep the evidence list in the agent's language.
- **Chat widget:** cap the reply at 50 words and allow one question only.

## Safety and limits
Refund and compensation decisions affect money; an authorised agent should review every draft before it is sent, and exception requests go to a person.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
