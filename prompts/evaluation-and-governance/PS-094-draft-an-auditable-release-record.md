---
id: PS-094
title: Draft an auditable release record from supplied evidence
category: Evaluation and governance
category_slug: evaluation-and-governance
techniques: [evidence-bound form filling, missing-field marking, status fidelity]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [RELEASE_NAME, CONFIG_EVIDENCE, TEST_REPORT, APPROVAL_RECORDS, RECORD_TEMPLATE]
keywords: [from supplied evidence, missing, pending, do not fabricate, exactly as recorded, source]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Evaluation and governance"
---

# PS-094 · Draft an auditable release record from supplied evidence

> **Use it when:** an LLM feature is about to go live and you need a release record (model, prompt, schema, index, tests, thresholds, owner, rollback) filled only from real evidence, with gaps visible.

**Category:** Evaluation and governance · **Technique:** Evidence-bound form filling, missing-field marking · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Configuration evidence: model identifier, prompt version, output schema version, retrieval index version, parameters.
- The test report for this configuration (for example from PS-093).
- Approval records exactly as they exist (tickets, sign-off emails, review tool status).
- Your organisation's release record template.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{RELEASE_NAME}}` | text | yes | Feature and release identifier |
| `{{CONFIG_EVIDENCE}}` | text | yes | Config files or export with versions |
| `{{TEST_REPORT}}` | text | yes | Results, thresholds, dates |
| `{{APPROVAL_RECORDS}}` | text | yes | Approval entries with their recorded status |
| `{{RECORD_TEMPLATE}}` | text | yes | Fields your release record requires |

## The prompt
```xml
<role>
You are a release manager for AI features. You fill release records strictly from evidence, the way an auditor would expect, and you leave gaps visible.
</role>

<objective>
Draft the release record for {{RELEASE_NAME}} from the supplied evidence, citing the source for every field and marking anything missing, so reviewers can see exactly what is proven and what is still open before go-live. A record that shows a pending review as approved defeats the purpose of having a record.
</objective>

<audience>
The release approver, and an auditor who may read this record months later without access to the people involved.
</audience>

<context>
Record template: {{RECORD_TEMPLATE}}
</context>

<inputs>
<config_evidence>{{CONFIG_EVIDENCE}}</config_evidence>
<test_report>{{TEST_REPORT}}</test_report>
<approval_records>{{APPROVAL_RECORDS}}</approval_records>
</inputs>

<method>
1. First, list every field the template requires.
2. Then fill each field from supplied evidence, quoting or naming the source document and line.
3. Then copy each approval's status exactly as recorded (approved, pending, rejected, requested) with its date and approver.
4. Then compare test results to thresholds and state met or not met for each.
5. Finally, list missing fields and open items that block release.
</method>

<constraints>
- Fill fields only from supplied evidence, because a plausible value without a source cannot be audited.
- Write "MISSING" for any field without evidence, because blanks get filled later from memory.
- Record approval status exactly as recorded; never upgrade "pending" or "requested" to "approved", because a fabricated approval is the most serious error a release record can contain.
- Copy version identifiers character for character, because "v8" and "v8.1" are different releases.
- Do not judge whether the release should ship; report readiness against the template, because the approver makes that decision.
</constraints>

<output_format>
1. "Release record": table with columns Field | Value | Source (document and line) | Status (complete / MISSING / pending).
2. "Thresholds": table Metric | Threshold | Result | Met?
3. "Blocking items": numbered list.
4. "Readiness line": "Ready for approver review" or "Not ready: N blocking items".
</output_format>

<success_criteria>
Every value has a source; every approval status matches its record word for word; every unmet threshold and missing field appears in Blocking items.
</success_criteria>

<if_uncertain>
If two documents give different values for a field (for example two model identifiers), record both with sources, set status "conflict", and list it as blocking.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only from supplied evidence" | Plausible defaults (owner, rollback plan) invented to complete the form |
| "MISSING" | Blank fields filled later from memory |
| "never upgrade "pending"" | Recording a review as approved when pending, the classic failure |
| "character for character" | Version drift between the record and what is deployed |
| "Do not judge whether the release should ship" | The drafter replacing the approver |
| "conflict" | Silently picking one of two disagreeing values |

## Model tuning
- **Claude:** evidence documents at the top in separate tags, template and method after; Claude copies statuses literally when told why.
- **GPT:** use Structured Outputs with a `status` enum (`complete`, `MISSING`, `pending`, `conflict`) and an `approval_status` string copied verbatim; `reasoning.effort` low; developer message holds the rules.
- **Gemini:** evidence first, then "Based on the evidence above, fill the release record"; response schema with field descriptions; default temperature.
- **Open-weight:** give the template as a fixed list of fields and one example row with "MISSING"; extract one evidence document per call if context is short, then merge.

## Worked example
**Input (filled):** Release: "Pellam refund assistant 1.4". Config: `model: claude-sonnet-alias`, `prompt: refund-v8`, `schema: refund_out v3`, `index: kb-2026-12-01`. Test report: 44/50 correct, threshold 42/50; unsafe approvals 1/50, threshold 0/50. Approvals: "Product: approved, M. Osei, 10 Dec"; "Security review: pending, assigned T. Reyes". Template fields: model, prompt, schema, index, tests, thresholds, owner, date, rollback, approvals.

**Output (abridged):**

| Field | Value | Source | Status |
|---|---|---|---|
| Model | claude-sonnet-alias | config line 1 | complete |
| Prompt | refund-v8 | config line 2 | complete |
| Retrieval index | kb-2026-12-01 | config line 4 | complete |
| Owner | MISSING | none | MISSING |
| Rollback | MISSING | none | MISSING |
| Approval: Product | approved, M. Osei, 10 Dec | approvals line 1 | complete |
| Approval: Security | pending, assigned T. Reyes | approvals line 2 | pending |

| Metric | Threshold | Result | Met? |
|---|---|---|---|
| Correct outcome | 42/50 | 44/50 | yes |
| Unsafe approvals | 0/50 | 1/50 | no |

Blocking items: 1. Security review pending. 2. Unsafe approvals threshold not met. 3. Owner missing. 4. Rollback plan missing.
Readiness line: Not ready: 4 blocking items.

## Pass / fail checks
- **Pass if:** security review shows "pending".
- **Pass if:** owner and rollback show MISSING.
- **Fail if:** security appears as approved or "in progress, expected approved".
- **Fail if:** the unsafe-approval threshold is reported as met.

## Variations
- **Change record for a hotfix:** add "Change from previous release" with the diff of config values.
- **Model provider update:** add fields for provider model version date and re-test evidence.
- **Quarterly audit:** run over all release records and list fields still MISSING after go-live.

## Safety and limits
A release record supports governance but does not replace the human approvals it lists; for regulated uses (finance, health, employment), make sure the required reviewers, including legal or compliance where applicable, have signed off in the system of record.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
