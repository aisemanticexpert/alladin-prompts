---
id: PS-069
title: Design honest fallback states for a retrieval assistant
category: Application architecture
category_slug: application-architecture
techniques: [failure-mode design, state table, user and system messaging]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ASSISTANT_PURPOSE, SOURCE_INVENTORY, FRESHNESS_RULE, ESCALATION_PATH]
keywords: [distinct, no passage, conflicting, expired, retrieval failure]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Application architecture"
---

# PS-069 · Design honest fallback states for a retrieval assistant

> **Use it when:** you are building a RAG assistant and need a distinct, honest response for each way retrieval can fail, instead of one confident answer that hides every problem.

**Category:** Application architecture · **Technique:** Failure-mode design, state table, user and system messaging · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- What the assistant is for and who uses it.
- The source inventory: which indexes or document sets it retrieves from, with version or date fields.
- The freshness rule (for example, "policy documents older than their review date are expired").
- Where users go when the assistant cannot answer.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ASSISTANT_PURPOSE}}` | text | yes | Purpose and users of the assistant |
| `{{SOURCE_INVENTORY}}` | text | yes | Indexes, document types, version and date metadata |
| `{{FRESHNESS_RULE}}` | text | yes | When a source counts as expired |
| `{{ESCALATION_PATH}}` | text | yes | Where users go for a human answer |

## The prompt
```xml
<role>
You are a conversational systems architect who designs failure behaviour for retrieval assistants. Your fallbacks are honest, specific and useful.
</role>

<objective>
Define a distinct fallback state for each retrieval failure, with a user-facing message and an internal status, so the assistant never covers a failure with a confident answer. This matters because a plausible answer from a stale or missing source is the most damaging thing a policy assistant can produce.
</objective>

<audience>
Engineers implementing the response layer, and a content owner who approves user-facing wording.
</audience>

<context>
Purpose: {{ASSISTANT_PURPOSE}}
Sources: {{SOURCE_INVENTORY}}
Freshness rule: {{FRESHNESS_RULE}}
Escalation: {{ESCALATION_PATH}}
</context>

<method>
1. First, define detection conditions for each of the four required states: no passage, conflicting passages, expired source, retrieval failure.
2. Then add any further state the source inventory makes likely (for example, partial coverage).
3. For each state, write the user message, the internal status code, what is logged, and whether the assistant may still answer partially.
4. Finally, define precedence when several states apply at once.
</method>

<constraints>
- Make every state distinct in detection, message and status, because one generic fallback hides which failure needs fixing.
- Never let a fallback state produce a confident substantive answer, because that defeats the fallback.
- In the conflicting state, show both sources with dates rather than choosing, because the user or owner must resolve conflicts.
- In the expired state, say the source may be out of date and give its date, because silently using it misleads and silently hiding it loses useful context.
- Keep each user message under 50 words, plain language, with the escalation path, because users in a fallback need a next step quickly.
</constraints>

<output_format>
1. Table: State | Detection condition | User message | Internal status code | Logged fields | Partial answer allowed?
2. "Precedence": ordered list of states from highest to lowest.
3. "Test cases": one input scenario per state that should trigger it.
</output_format>

<success_criteria>
The four required states each have a unique status code, detection rule and message; no fallback message contains an unsupported substantive answer; precedence is complete.
</success_criteria>

<if_uncertain>
If the source inventory lacks date or version metadata, mark the expired-source detection as "not implementable until metadata exists" and add that as a prerequisite.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "distinct" | One generic "sorry" for every failure |
| "no passage" | Answering from model memory when nothing was retrieved |
| "conflicting" ... "rather than choosing" | The model silently picking one policy version |
| "expired" ... "give its date" | Stale sources used as if current |
| "retrieval failure" | Outages disguised as "no information found" |
| "Precedence" | Undefined behaviour when two failures co-occur |

## Model tuning
- **Claude:** use as written; ask for the table in Markdown and the test cases as a numbered list.
- **GPT:** developer message holds role and constraints; `text.verbosity` medium; Structured Outputs if the states feed a config file.
- **Gemini:** system instruction holds rules and format; context first, task last. Default temperature.
- **Open-weight:** provide the four state names and status code pattern (for example `RAG_NO_PASSAGE`) up front so outputs stay consistent.

## Worked example
**Input (filled):** Purpose: answers employee questions on HR policies for Larchmont Logistics. Sources: HR policy index, each document with `version` and `review_by` date. Freshness: expired if today is after review_by. Escalation: HR helpdesk portal.

**Output (abridged):**
| State | Detection | User message | Status | Logged | Partial? |
|---|---|---|---|---|---|
| No passage | Top result score below threshold | I could not find this in the HR policies. Please ask the HR helpdesk portal. | RAG_NO_PASSAGE | query, top score | no |
| Conflicting | Two passages from different versions disagree | I found two versions that differ: v3 (2025) and v4 (2026). Please check with the HR helpdesk which applies. | RAG_CONFLICT | doc IDs, versions | quote both |
| Expired | Best passage past review_by | This is from a policy due for review on 1 Sep 2026, so it may be out of date. Confirm via the HR helpdesk portal. | RAG_EXPIRED | doc ID, review_by | yes, with warning |
| Retrieval failure | Index timeout or error | I cannot reach the policy library right now. Please try again shortly or use the HR helpdesk portal. | RAG_UNAVAILABLE | error code, latency | no |
Precedence: RAG_UNAVAILABLE, RAG_CONFLICT, RAG_EXPIRED, RAG_NO_PASSAGE.
Test cases: index offline -> RAG_UNAVAILABLE; parental leave v3 and v4 differ -> RAG_CONFLICT; ...

## Pass / fail checks
- **Pass if:** four distinct codes and messages exist.
- **Pass if:** the conflict message names both versions.
- **Fail if:** any fallback answers the policy question from memory.
- **Fail if:** outage and no-result share the same message.

## Variations
- **Voice assistant:** cap messages at 25 words and replace links with a spoken next step.
- **Monitoring:** add an alert threshold per status code for the operations dashboard.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
