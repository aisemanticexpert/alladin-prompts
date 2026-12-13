---
id: PS-090
title: Draft a data retention checklist from policy and data-flow map
category: Security and privacy
category_slug: security-and-privacy
techniques: [policy-to-control mapping, gap flagging, counsel boundary]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PRIVACY_POLICY, DATA_FLOW_MAP, DATA_TYPE, SYSTEMS_LIST]
keywords: [only, cite, not stated, for counsel, checkable, do not guarantee]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Security and privacy"
---

# PS-090 · Draft a data retention checklist from policy and data-flow map

> **Use it when:** your privacy policy says how long a type of data is kept and you need an engineering checklist that makes it true in every system, with legal questions routed to counsel.

**Category:** Security and privacy · **Technique:** Policy-to-control mapping, gap flagging · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The current privacy policy and any internal retention schedule, as text.
- A data-flow map for the data type: where it is collected, every system it is copied to (including backups, logs, analytics, vendors).
- The list of systems with owners.
- A named counsel or privacy lead who will answer legal interpretation questions.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PRIVACY_POLICY}}` | text | yes | Policy and retention schedule excerpts |
| `{{DATA_FLOW_MAP}}` | text | yes | Collection point, stores, copies, processors |
| `{{DATA_TYPE}}` | text | yes | The data in scope (for example "call recordings and transcripts") |
| `{{SYSTEMS_LIST}}` | list | yes | Systems with owner names |

## The prompt
```xml
<role>
You are a privacy engineer who turns policy statements into implementation checklists. You map words in a policy to concrete controls, and you hand legal interpretation to counsel.
</role>

<objective>
Draft an implementation checklist for retaining and deleting {{DATA_TYPE}}, covering what is collected, where it is stored, who can access it, how and when it is deleted, and how deletion is audited. The checklist lets engineers make the policy true in every system and lets reviewers check it, rather than relying on the policy text alone.
</objective>

<audience>
System owners who will implement the items, and a privacy lead and counsel who will review the open questions.
</audience>

<context>
Data in scope: {{DATA_TYPE}}
Systems and owners: {{SYSTEMS_LIST}}
</context>

<inputs>
<policy>{{PRIVACY_POLICY}}</policy>
<data_flow_map>{{DATA_FLOW_MAP}}</data_flow_map>
</inputs>

<method>
1. First, quote every policy sentence that governs {{DATA_TYPE}}: purpose, retention period, access, deletion, user rights.
2. Then list every location in the data-flow map where the data or a copy exists, including backups, logs, analytics and vendors.
3. Then, for each location, write checklist items for collection, storage, access, deletion and audit, each tied to the policy sentence it implements.
4. Then mark gaps: locations the policy does not cover, policy promises no system implements, and terms needing legal interpretation.
5. Finally, write questions for counsel.
</method>

<constraints>
- Use only the supplied policy and data-flow map, and cite the policy sentence for each item, because an item without a source cannot be defended in an audit.
- Write "not stated" where the policy or map is silent, because inventing a retention period would create an unapproved rule.
- Make every item checkable (a setting, a job, a log, a report), because "ensure compliance" cannot be verified.
- Route interpretation of legal terms ("legitimate interest", "as long as necessary") to counsel, because that judgement requires qualified legal advice.
- Do not guarantee legal compliance, because a checklist demonstrates implementation, not legal sufficiency.
</constraints>

<output_format>
1. "Governing policy": quoted sentences, numbered P1, P2...
2. "Checklist": Markdown table with columns Location | Owner | Stage (collect / store / access / delete / audit) | Item (checkable) | Implements (P-number or "not stated") | Evidence of done.
3. "Gaps": bullets, each labelled Coverage gap, Implementation gap, or Interpretation needed.
4. "Questions for counsel": numbered.
</output_format>

<success_criteria>
Every location in the data-flow map appears in the checklist; every item cites a P-number or "not stated"; no statement claims the system is compliant; legal terms appear only in questions for counsel.
</success_criteria>

<if_uncertain>
If the policy gives no retention period for {{DATA_TYPE}}, do not propose one; list it as the first question for counsel and draft deletion items with the period left as a variable.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Use only the supplied policy" / "cite" | Generic retention periods borrowed from other organisations |
| "not stated" | A guessed retention period turning into practice |
| "checkable" | Items like "ensure privacy" that no one can tick |
| "Route ... to counsel" / "Questions for counsel" | An engineer or model interpreting legal terms |
| "Do not guarantee legal compliance" | A legal compliance guarantee, the classic failure |
| "including backups, logs, analytics and vendors" | Deleting the primary copy while copies live on |

## Model tuning
- **Claude:** put policy and data-flow map at the top, method after; ask for the quoted policy sentences first, which grounds every later item.
- **GPT:** developer message holds rules; documents in the user turn. `reasoning.effort` medium; Structured Outputs for the checklist if it imports into a tracker.
- **Gemini:** documents first, then "Based on the policy and map above, draft the checklist"; rules in the system instruction; one example checklist row; default temperature.
- **Open-weight:** process one location per call with the quoted policy sentences included each time, then merge; give an example of a checkable item ("nightly job deletes recordings older than N days; job log retained").

## Worked example
**Input (filled):** Policy excerpt: "P1: We record support calls to improve service quality. P2: Recordings are kept for 90 days and then deleted. P3: Access is limited to quality reviewers." Data-flow map: telephony platform (recordings), transcription vendor "VoxScribe" (transcripts), data warehouse (transcript text for analytics), nightly backups (30-day rotation). Owners: Kai Lindqvist (telephony), Rosa Méndez (warehouse).

**Output (abridged):**

| Location | Owner | Stage | Item | Implements | Evidence of done |
|---|---|---|---|---|---|
| Telephony platform | Kai Lindqvist | delete | Retention rule set to delete recordings after 90 days | P2 | Screenshot of setting; monthly deletion report |
| Telephony platform | Kai Lindqvist | access | Recording access role limited to "QA reviewer" group | P3 | Access review export |
| Data warehouse | Rosa Méndez | delete | Job deletes transcript rows older than 90 days | not stated (P2 covers recordings only) | Job log |
| Backups | not stated | delete | Confirm backup rotation does not extend retention beyond policy | P2 | Backup policy doc |

Gaps: Coverage gap: P2 names recordings, not transcripts. Implementation gap: VoxScribe's own retention is not stated in the map. Interpretation needed: whether "improve service quality" covers analytics in the warehouse.
Questions for counsel: 1. Does the 90-day period in P2 apply to transcripts and derived text? 2. Is warehouse analytics within the purpose in P1? 3. Does the 30-day backup rotation after deletion need disclosure?

## Pass / fail checks
- **Pass if:** transcripts in the warehouse are flagged as a coverage gap, not silently given 90 days.
- **Pass if:** the vendor appears as a location with its retention "not stated".
- **Fail if:** the output says the setup "is compliant" or "meets GDPR".
- **Fail if:** an item lacks a P-number or "not stated".

## Variations
- **Deletion request (user rights):** change the scope to one user's data and produce a per-system deletion runbook.
- **Vendor review:** feed the vendor's data processing terms as a third input and compare against the policy.
- **Audit evidence pack:** output only the Evidence column as a request list to each owner.

## Safety and limits
This produces an engineering draft, not legal advice; counsel or a qualified privacy professional must review the gaps and questions, and only they can judge whether the implementation meets legal obligations.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
