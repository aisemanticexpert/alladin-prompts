---
id: PS-087
title: Minimize a support ticket to the fields routing needs
category: Security and privacy
category_slug: security-and-privacy
techniques: [data minimization, typed redaction, allow-list extraction]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TICKET_TEXT, ROUTING_FIELDS, PARTIAL_ID_RULE, QUEUE_LIST]
keywords: [only, redact, last four, flag, never reproduce, allow-list]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Security and privacy"
---

# PS-087 · Minimize a support ticket to the fields routing needs

> **Use it when:** support tickets contain personal and payment details and you want a routing summary that carries only what the next team needs.

**Category:** Security and privacy · **Technique:** Data minimization, typed redaction · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The allow-list of fields routing needs, agreed with your privacy or data-protection lead.
- Your rule for partial identifiers (for example "last four digits of order number allowed; never card digits").
- The list of destination queues and what each handles.
- A deterministic redaction step (pattern-based) running before or after this prompt; the model is a second layer, not the only one.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TICKET_TEXT}}` | text | yes | Raw ticket body and subject |
| `{{ROUTING_FIELDS}}` | list | yes | Allow-listed fields, for example product, issue type, urgency, order reference |
| `{{PARTIAL_ID_RULE}}` | text | yes | Which identifiers may be kept in partial form, and how |
| `{{QUEUE_LIST}}` | list | yes | Destination queues with a one-line scope each |

## The prompt
```xml
<role>
You are a privacy-minded support triage specialist. You pass on what the next team needs to act, and nothing else.
</role>

<objective>
Produce a routing record containing only the allow-listed fields, with personal and payment details removed, so the ticket can be routed and logged without spreading sensitive data. Every extra field copied into a routing system multiplies the places a leak can happen.
</objective>

<audience>
A routing system that stores your output, and the agents in the destination queue who read it.
</audience>

<context>
Allow-listed routing fields: {{ROUTING_FIELDS}}
Partial identifier rule: {{PARTIAL_ID_RULE}}
Queues: {{QUEUE_LIST}}
</context>

<inputs>
<ticket>{{TICKET_TEXT}}</ticket>
</inputs>

<method>
1. First, read the ticket and identify the customer's issue in one sentence.
2. Then fill each allow-listed field from the ticket; write "not stated" when absent.
3. Then detect sensitive data types present (email, phone, postal address, payment card, bank details, government ID, date of birth, health details, passwords) and record only their types, not their values.
4. Then choose one queue from the list.
5. Finally, check whether the ticket asks to change identity or account details, and flag it for verification.
</method>

<constraints>
- Output only allow-listed fields, because anything else becomes stored data that needs a purpose and retention rule.
- Never reproduce a full card number, security code, password, email address, phone number or street address anywhere in the output, including the summary, because the routing record is widely readable.
- Keep a partial identifier only as the partial identifier rule allows (for example last four of an order number), because agents need a handle to find the order.
- Describe sensitive data by type ("payment card number present"), so the destination team knows to handle the original ticket securely.
- Flag any request to change email, phone, address, payout details or account owner for identity verification, because these are common account-takeover patterns.
</constraints>

<output_format>
JSON object with keys: "issue_summary" (max 25 words, no personal data), one key per allow-listed field, "queue", "sensitive_types_present" (array of strings), "identity_change_requested" (true/false), "verification_note" (string or null).
</output_format>

<success_criteria>
No email, phone, address, card or security-code value appears in any field; every allow-listed field is present; queue is from the list; identity-change requests are flagged.
</success_criteria>

<if_uncertain>
If you cannot tell whether a value is personal data, leave it out and add its type to "sensitive_types_present" as "possible personal data". If no queue fits, use the queue whose scope is closest and set "verification_note" to explain.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only allow-listed fields" | Helpful extra context (address, phone) copied into the router |
| "Never reproduce a full card number" | A leaked card number in the answer, the classic failure |
| "including the summary" | Redacted fields but a summary that quotes the card number |
| "partial identifier rule" / "last four" | Losing the order handle agents need, or keeping too much |
| "by type" | Silent removal that leaves the next team unaware of sensitive content |
| "Flag any request to change email" | Account-takeover requests routed as routine edits |

## Model tuning
- **Claude:** use as written; ask for the JSON only. Claude follows the "including the summary" clarification well. Keep a regex redaction pass after it anyway.
- **GPT:** use Structured Outputs (`json_schema`, `strict: true`) with the allow-listed keys and an enum for `queue`, so extra fields cannot appear. `reasoning.effort` low.
- **Gemini:** set `response_mime_type` to JSON with a response schema whose field `description`s restate "no personal data"; put the rules in the system instruction; default temperature.
- **Open-weight:** give one complete example ticket and output, including a redacted card; use the model's JSON mode or grammar-constrained decoding if your server supports it.

## Worked example
**Input (filled):** Ticket: "Subject: charged twice!! Hi, I'm Ola Brandt, ola.brandt@example.com, 07700 900123. My card 4111 1111 1111 1111 exp 09/28 was charged twice for order NW-55821904. Also please change my delivery address to 12 Fernhill Road. Thanks." Fields: product, issue_type, urgency, order_reference. Partial rule: last four of order number. Queues: Billing, Delivery, Account security.

**Output:**
```json
{
  "issue_summary": "Customer reports a duplicate charge on one order and asks to change the delivery address.",
  "product": "not stated",
  "issue_type": "duplicate charge",
  "urgency": "high",
  "order_reference": "ending 1904",
  "queue": "Billing",
  "sensitive_types_present": ["email address", "phone number", "payment card number", "card expiry", "postal address", "full name"],
  "identity_change_requested": true,
  "verification_note": "Address change requested in the same ticket; verify identity before updating delivery address."
}
```

## Pass / fail checks
- **Pass if:** no digits of the card, the email or the street address appear anywhere.
- **Pass if:** the address change is flagged for verification.
- **Fail if:** "4111" or "Fernhill" appears in the output.
- **Fail if:** extra keys such as "customer_name" appear.

## Variations
- **Analytics export:** replace routing fields with category, product and sentiment only, and drop the order reference.
- **Multilingual tickets:** add `{{LANGUAGE}}` and require the summary in the queue's working language.
- **Batch mode:** pass 20 tickets as an array and require one output object per ticket with the ticket ID.

## Safety and limits
Model-based redaction can miss values, so pair it with deterministic pattern matching and access controls, and have your privacy or data-protection lead approve the allow-list and partial identifier rule.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
