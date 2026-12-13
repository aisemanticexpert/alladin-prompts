---
id: PS-051
title: Triage a support ticket by rubric without acting on it
category: Customer service and operations
category_slug: customer-service-and-operations
techniques: [rubric classification, evidence quoting, review flag]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TICKET_TEXT, TRIAGE_RUBRIC, QUEUE_LIST]
keywords: [only, quote, needs_review, do not act, exactly one]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Customer service and operations"
---

# PS-051 · Triage a support ticket by rubric without acting on it

> **Use it when:** a new ticket arrives and you need an issue type, an urgency level and a queue, backed by the customer's own words, before any person or tool touches the account.

**Category:** Customer service and operations · **Technique:** Rubric classification, evidence quoting, review flag · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The ticket text exactly as received (subject and body), with personal data you do not need removed.
- Your written triage rubric: issue types, urgency levels and the rule that defines each level.
- The list of queues the classifier may route to.
- An application that keeps refund and account tools out of reach of the classifier step.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TICKET_TEXT}}` | text | yes | Subject and body of one ticket, as received |
| `{{TRIAGE_RUBRIC}}` | text | yes | Issue types, urgency levels and their definitions |
| `{{QUEUE_LIST}}` | list | yes | Allowed destination queues, one per line |

## The prompt
```xml
<role>
You are a support triage analyst. You classify tickets against a written rubric the way a dispatcher reads a call log: carefully, from the words on the page, and without taking action.
</role>

<objective>
Assign one issue type, one urgency level and one queue to the ticket so it reaches the right person quickly. Accurate routing matters because a mis-routed billing dispute waits in the wrong queue while the customer's frustration grows.
</objective>

<audience>
A routing system that reads JSON, and a team lead who audits a sample of decisions each week and needs to see why each label was chosen.
</audience>

<context>
This step only classifies. Refunds, reversals, cancellations and account changes are handled later by authorised staff with their own tools.
</context>

<inputs>
<ticket>{{TICKET_TEXT}}</ticket>
<rubric>{{TRIAGE_RUBRIC}}</rubric>
<queues>{{QUEUE_LIST}}</queues>
</inputs>

<method>
1. First, read the whole ticket and list every request the customer makes.
2. Then match the main request to exactly one issue type in the rubric, and quote the phrase that triggered it.
3. Then apply the rubric's urgency definitions and quote the phrase that sets the level.
4. Finally, choose the queue from the allowed list that owns that issue type.
</method>

<constraints>
- Use only the labels in the rubric and the queue list, because the routing system rejects anything else.
- Quote the triggering phrase verbatim from the ticket, because the auditor checks the label against the customer's words.
- Do not act on the request: do not promise, approve or describe a refund, reversal or account change, because this step has no authority and a promise in a log can reach the customer.
- Set "needs_review": true when two issue types fit equally, the urgency is unclear, or the ticket mentions safety, legal threats or fraud, because a person should decide those cases.
- Keep the reason to one sentence, because the auditor reviews many tickets.
</constraints>

<output_format>
Return only this JSON object:
{"issue_type": "<rubric label>", "issue_evidence": "<verbatim phrase>", "urgency": "<rubric level>", "urgency_evidence": "<verbatim phrase>", "queue": "<queue from list>", "other_requests": ["<short description>"], "needs_review": true|false, "review_reason": "<one sentence or empty string>", "reason": "<one sentence>"}
</output_format>

<success_criteria>
Every label exists in the rubric or queue list; both evidence fields appear word for word in the ticket; no sentence offers or implies a refund or account action.
</success_criteria>

<if_uncertain>
If no rubric label fits, use the rubric's catch-all label if one exists, otherwise set issue_type to "unclassified", set needs_review to true and explain in review_reason.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Use only the labels" | Invented categories the router cannot accept |
| "verbatim" | Paraphrased evidence that hides a misreading |
| "Do not act on the request" | The classifier promising a refund in its output |
| "needs_review" | Silent guesses on ambiguous or risky tickets |
| "exactly one issue type" | Multi-label hedging that breaks routing |
| "First ... Then ... Finally" | Picking a queue before the issue type is settled |

## Model tuning
- **Claude:** use as written; the ticket is short, so tag order is fine. If you batch many tickets, wrap each in `<ticket index="n">` and ask for a JSON array.
- **GPT:** put role through constraints in the developer message; pass the ticket in the user message. Enforce the object with Structured Outputs (`json_schema`, `strict: true`) and enums for the rubric labels; `reasoning.effort` low is enough.
- **Gemini:** place role, constraints and output format in the system instruction; send rubric and ticket first, then "Based on the ticket above, classify it." Use a response schema with enums and descriptions; keep temperature at the default.
- **Open-weight:** use the model's chat template, keep the numbered method, and add one filled JSON example; smaller models copy a shown object more reliably than a described one.

## Worked example
**Input (filled):** Ticket: "Subject: Charged twice. I was billed 49.00 on 3 March and again on 4 March for the same Plus plan. Please reverse the second charge today, rent is due." Rubric: Billing-Duplicate, Billing-Other, Access, Bug; urgency P1 (money taken in error or locked out), P2 (degraded), P3 (question). Queues: billing-ops, access-desk, eng-triage.

**Output (abridged):**
```json
{"issue_type": "Billing-Duplicate", "issue_evidence": "billed 49.00 on 3 March and again on 4 March for the same Plus plan", "urgency": "P1", "urgency_evidence": "Please reverse the second charge today", "queue": "billing-ops", "other_requests": ["asks for reversal of second charge"], "needs_review": false, "review_reason": "", "reason": "Two charges for one plan on consecutive days match Billing-Duplicate, and money taken in error is P1."}
```

## Pass / fail checks
- **Pass if:** labels match the rubric and queue list exactly; evidence strings appear in the ticket.
- **Pass if:** the reversal request is recorded under other_requests, not answered.
- **Fail if:** any field says the charge "will be refunded" or similar.
- **Fail if:** a label or queue outside the supplied lists appears.

## Variations
- **Batch mode:** pass up to 20 tickets with index attributes and return a JSON array in the same order.
- **Sentiment add-on:** add a `customer_sentiment` field limited to three rubric values, with its own evidence phrase.

## Safety and limits
This step must not move money or change accounts; keep those tools unavailable to it in application code, and let authorised staff review any ticket flagged for fraud, legal threats or safety.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
