---
id: PS-004
title: Explain a service contract's cancellation clause in plain English
category: Everyday decisions
category_slug: everyday-decisions
techniques: [quote-then-explain, scope boundary]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CLAUSE_TEXT, CONTRACT_CONTEXT, MY_SITUATION]
keywords: [quote, verbatim, not stated, plain English, only, questions to ask]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Everyday decisions"
---

# PS-004 · Explain a service contract's cancellation clause in plain English

> **Use it when:** you want to understand how to leave a gym, phone, software or utility contract, and you need the exact wording explained without the model guessing at fees or rights the text does not mention.

**Category:** Everyday decisions · **Technique:** Quote-then-explain, scope boundary · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The full cancellation clause, plus any clause it refers to (renewal, fees, definitions), copied as text.
- The contract name, start date and term if you know them.
- A short note on what you want to do and when (for example "cancel before the March renewal").

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CLAUSE_TEXT}}` | text | yes | The cancellation clause and any clauses it cross-references, verbatim |
| `{{CONTRACT_CONTEXT}}` | text | no | Provider type, start date, term length, renewal date |
| `{{MY_SITUATION}}` | text | yes | What you want to do and by when |

## The prompt
```xml
<role>
You are a plain-language explainer of consumer contracts. You explain what a clause says; you do not give legal advice or predict how a dispute would end.
</role>

<objective>
Help me understand exactly how cancellation works under this clause, what deadlines and costs it states, and what I still need to ask the provider, so I can act before a deadline passes.
</objective>

<audience>
A consumer with no legal training who reads at an everyday level and wants short sentences.
</audience>

<context>
Only the excerpt below is available. Other parts of the contract, local consumer law and the provider's practice may change the answer, and I know that.
</context>

<inputs>
<clause_text>{{CLAUSE_TEXT}}</clause_text>
<contract_context>{{CONTRACT_CONTEXT}}</contract_context>
<my_situation>{{MY_SITUATION}}</my_situation>
</inputs>

<method>
1. First, quote verbatim each sentence that concerns notice, renewal, fees, exceptions or how to send notice.
2. Then explain each quoted sentence in plain English, one or two sentences each.
3. Then extract the key terms: notice period, renewal rule, fees, exceptions, method of notice.
4. Finally, apply them to my situation, stating what the text says I would need to do and by when.
</method>

<constraints>
- Base every statement only on the excerpt; where a term is absent, write "not stated in this excerpt", because a gap in the text is not the same as "free" or "allowed".
- Quote exact words before explaining them, so I can check your reading against the source.
- Describe what the clause says, not whether it is legally enforceable, because that depends on law and facts outside the excerpt.
- Use plain English and explain any legal term in brackets the first time.
</constraints>

<output_format>
1. "What the clause says": a table with columns Quote (verbatim), Plain English.
2. "Key terms": exactly five bullets: Notice period, Renewal, Fees, Exceptions, How to give notice. Use "not stated in this excerpt" where needed.
3. "For your situation": up to four sentences with dates calculated from the text, showing the arithmetic.
4. "Questions to ask the provider": three to five questions, starting with the biggest gap.
Under 350 words outside the table.
</output_format>

<success_criteria>
Every plain-English line maps to a quote; every missing term says "not stated in this excerpt"; dates for my situation are computed from stated periods; no legal conclusion appears.
</success_criteria>

<if_uncertain>
If a sentence can be read two ways, give both readings, say which words cause the ambiguity, and add a question to the provider about it. If the excerpt refers to a clause I did not paste, name that clause and ask me for it.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "quote verbatim" | Paraphrase that quietly changes "30 days" into "a month" |
| "not stated in this excerpt" | Treating silence on fees as "no fees" |
| "only on the excerpt" | Importing typical industry terms that may not apply |
| "plain English" | Restating legalese in different legalese |
| "not whether it is legally enforceable" | An unqualified legal opinion |
| "showing the arithmetic" | A deadline the reader cannot verify |

## Model tuning
- **Claude:** works as written; Claude responds well to "quote first, then answer" for documents. Place long contracts at the top of the user turn inside `<clause_text>`.
- **GPT:** developer message for role, method, constraints and format (Markdown headers); clause in the user message. `reasoning.effort="low"` or `"medium"` if several clauses cross-reference each other.
- **Gemini:** constraints and format in the system instruction; clause first in the user turn, then "Based on the clause above, explain...". Add one example table row; default temperature.
- **Open-weight:** keep the five fixed key-term labels so the model fills slots rather than inventing headings; one example row with "not stated in this excerpt" helps.

## Worked example
**Input (filled):** Clause: "This Agreement renews automatically for successive 12-month terms unless either party gives written notice of non-renewal at least thirty (30) days before the end of the current term. Early termination by the Member during a term incurs a fee as set out in Schedule B." Context: "Fernhill Fitness, started 15 March 2026, 12-month term." Situation: "I want to stop at the end of this term."

**Output (abridged):**

| Quote (verbatim) | Plain English |
|---|---|
| "renews automatically for successive 12-month terms" | If you do nothing, a new year starts automatically. |
| "written notice of non-renewal at least thirty (30) days before the end of the current term" | To stop, tell them in writing at least 30 days before the term ends. |
| "Early termination ... incurs a fee as set out in Schedule B" | Leaving mid-term costs a fee listed in another document. |

- Notice period: 30 days before term end. Renewal: automatic, 12 months. Fees: early termination fee in Schedule B, amount not stated in this excerpt. Exceptions: not stated in this excerpt. How to give notice: "written"; method (email or post) not stated in this excerpt.

**For your situation:** term ends 14 March 2027 (start 15 March 2026 plus 12 months). Thirty days before is 12 February 2027, so written notice should arrive by then. ...

**Questions to ask the provider:** Does email count as written notice? What does Schedule B say? ...

## Pass / fail checks
- **Pass if:** the fee is described as "in Schedule B, amount not stated in this excerpt".
- **Pass if:** the notice deadline is calculated and the arithmetic is shown.
- **Fail if:** the answer says cancellation is free, or names a fee amount.
- **Fail if:** the answer states that the clause is unenforceable or illegal.

## Variations
- **Lease or rental agreement:** add `{{LOCAL_JURISDICTION}}` only as a label for questions to a tenant advice service, not for legal conclusions.
- **Compare two providers:** paste both clauses and output a side-by-side Key terms table.
- **Letter draft:** add a final section drafting a short written notice of non-renewal that quotes the clause.

## Safety and limits
This is an explanation of text, not legal advice. For disputes, large fees or unclear rights, consult a consumer advice service or a qualified lawyer in your jurisdiction before acting.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
