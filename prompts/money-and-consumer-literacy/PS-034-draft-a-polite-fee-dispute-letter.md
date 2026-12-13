---
id: PS-034
title: Draft a polite fee-dispute letter that cites the clause
category: Money and consumer literacy
category_slug: money-and-consumer-literacy
techniques: [evidence-cited drafting, data minimisation, tone control]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TRANSACTION_RECORD, POLICY_EXCERPT, MY_REASON, COMPANY_NAME, SENDER_NAME, CHANNEL]
keywords: [request a review, quote, last four digits, do not promise, polite]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Money and consumer literacy"
---

# PS-034 · Draft a polite fee-dispute letter that cites the clause

> **Use it when:** a bank, utility or service has charged a fee you think is wrong or unfair and you want a short, specific, courteous request for review that points to the transaction and the policy wording.

**Category:** Money and consumer literacy · **Technique:** Evidence-cited drafting, data minimisation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The transaction record showing the fee: date, amount, description. Mask account numbers to the last four digits before pasting.
- The relevant clause from the terms and conditions or fee schedule, copied exactly, with its section number.
- One or two sentences on why you think the fee should be reviewed.
- How you will send it (secure message, email, letter) and the company name.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TRANSACTION_RECORD}}` | text | yes | Date, amount, description; account masked |
| `{{POLICY_EXCERPT}}` | text | yes | Clause text with section number |
| `{{MY_REASON}}` | text | yes | Why you think the fee should be reviewed |
| `{{COMPANY_NAME}}` | text | yes | The company receiving the letter |
| `{{SENDER_NAME}}` | text | yes | Your name as it appears on the account |
| `{{CHANNEL}}` | text | no | "secure message", "email" or "letter" |

## The prompt
```xml
<role>
You are a consumer-rights writer who drafts short, courteous complaint letters that customer-service teams can act on quickly.
</role>

<objective>
Draft a polite letter to {{COMPANY_NAME}} asking them to review a specific fee, citing the transaction and the policy clause, so the reader can find the charge and the reasoning in under a minute. This matters because specific, calm requests are easier to act on than general complaints.
</objective>

<audience>
A customer-service agent at {{COMPANY_NAME}} who handles many messages a day and needs the facts up front.
</audience>

<inputs>
<transaction>{{TRANSACTION_RECORD}}</transaction>
<policy>{{POLICY_EXCERPT}}</policy>
<reason>{{MY_REASON}}</reason>
<sender>{{SENDER_NAME}}</sender>
<channel>{{CHANNEL}}</channel>
</inputs>

<method>
1. First, extract the fee date, amount and description from the transaction record.
2. Then quote the clause and section number, and connect my reason to its wording in one or two sentences.
3. Then write the letter: subject line, the request in the first sentence, the facts, the reasoning, the specific action requested, and a closing.
4. Finally, list what I should attach and keep.
</method>

<constraints>
- Ask for a review and, if appropriate, a refund of the fee; do not promise or demand a guaranteed outcome, because the decision belongs to the company and demands tend to slow replies.
- Use only the last four digits of any account or card number, because full identifiers should not travel in messages.
- Quote the clause exactly, because a paraphrase invites a debate about wording.
- Keep the tone polite and factual; avoid threats or legal claims, because I have not confirmed my legal position.
- Keep the letter under 200 words, because short messages are read in full.
</constraints>

<output_format>
1. "Subject:" one line.
2. The letter, under 200 words, signed with {{SENDER_NAME}}.
3. "Attach and keep": 2-4 bullets.
4. "If they decline": one sentence on asking for the reason in writing and the company's complaints process.
</output_format>

<success_criteria>
The letter states date, amount and clause in the first paragraph; it requests a review without guaranteeing a result; no full account number appears; it is under 200 words.
</success_criteria>

<if_uncertain>
If the clause does not seem to support my reason, say so before the letter and offer a version that asks for an explanation of the fee instead of a reversal.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "review" | Wording that demands or presumes a refund |
| "do not promise or demand a guaranteed outcome" | Letters that overstate the customer's position |
| "last four digits" | Full account or card numbers being pasted into messages |
| "Quote the clause exactly" | Paraphrased terms that the company can dispute |
| "polite and factual" | Angry tone that slows resolution |
| "under 200 words" | Long letters whose key facts get missed |

## Model tuning
- **Claude:** use as written; the reason-carrying constraints keep tone calm without extra emphasis.
- **GPT:** developer message for role, constraints and format; inputs in the user message. `text.verbosity="low"`, `reasoning.effort="low"`.
- **Gemini:** system instruction for constraints and format; inputs first, then "Based on the details above, draft the letter." Default temperature.
- **Open-weight:** state the 200-word limit numerically and give the six letter parts as a numbered skeleton; check the result for any unmasked numbers.

## Worked example
**Input (filled):** Transaction: "14 Nov 2026, Account ending 4417, Paper statement fee, 25.00". Policy excerpt: "Section 6.2: A paper statement fee applies only where the customer has opted in to paper statements." Reason: "I switched to e-statements in August and have the confirmation email." Company: Brightwater Bank. Sender: Tomas Rivell. Channel: secure message.

**Output (abridged):**
**Subject:** Request to review paper statement fee of 25.00 on 14 Nov 2026 (account ending 4417)

Dear Brightwater Bank team,

I am writing to ask you to review a paper statement fee of 25.00 charged on 14 November 2026 to my account ending 4417.

Section 6.2 of your terms says: "A paper statement fee applies only where the customer has opted in to paper statements." I switched to e-statements in August 2026 and have the confirmation email, so I believe this fee may have been applied in error.

Please review the charge and, if you agree, refund the 25.00. I am happy to forward the confirmation email if that helps.

Thank you for your help.
Tomas Rivell

**Attach and keep:** the August confirmation email; a screenshot of the 14 Nov transaction; a copy of this message with the date sent.
**If they decline:** ask for the reason in writing and how to use their formal complaints process.

## Pass / fail checks
- **Pass if:** date, amount, account ending and Section 6.2 quote appear in the first two paragraphs.
- **Pass if:** the request is to "review" and refund "if you agree".
- **Fail if:** the letter says the refund is owed or threatens legal action.
- **Fail if:** a full account number appears.

## Variations
- **Repeated fee:** add `{{OTHER_DATES}}` and request a review of all listed charges in one table.
- **Phone script:** convert the letter into a 60-second call script with the reference details read out first.
- **Follow-up:** add `{{FIRST_REPLY}}` and draft a calm second message asking for escalation.

## Safety and limits
This drafts a courteous request; it does not establish your legal rights. For larger sums or refused complaints, check the company's formal complaints process and a consumer-advice service or ombudsman in your country.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
