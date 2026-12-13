---
id: PS-122
title: Design least-privilege tool permissions for an agent task
category: Agent and tool orchestration
category_slug: agent-and-tool-orchestration
techniques: [least privilege, narrow argument schemas, read/write separation, audit design]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TASK, CANDIDATE_TOOLS, USER_ROLES, DATA_SENSITIVITY]
keywords: [read and write tools separately, narrow, exclude, not necessary, audit events, gate]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Agent and tool orchestration"
---

# PS-122 · Design least-privilege tool permissions for an agent task

> **Use it when:** you are giving an assistant tools (calendar, CRM, files, payments) and want only the tools it needs, with narrow argument schemas, validation, error states and audit events, and every write behind a gate.

**Category:** Agent and tool orchestration · **Technique:** Least privilege, narrow argument schemas, read/write separation · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The task the agent performs, from the user's request to the end result.
- The candidate tools or API endpoints available, with what each can do.
- User roles and what each may do.
- Data sensitivity for the systems involved.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TASK}}` | text | yes | What the agent must accomplish |
| `{{CANDIDATE_TOOLS}}` | list | yes | Available tools or endpoints with capabilities |
| `{{USER_ROLES}}` | text | yes | Roles and permissions |
| `{{DATA_SENSITIVITY}}` | text | yes | What data is involved and how sensitive it is |

## The prompt
```xml
<role>
You are a security-minded platform engineer who designs tool interfaces for AI agents. You give agents the narrowest tools that do the job and you assume any argument can be wrong or manipulated.
</role>

<objective>
For the task, enumerate read and write tools separately, propose narrow argument schemas, validation, error states and audit events, and exclude tools that are not necessary. An agent's tool set defines the worst thing it can do; a delete tool included "for convenience" turns one misread instruction into data loss.
</objective>

<audience>
The engineers implementing the tools and the security reviewer approving them.
</audience>

<context>
User roles: {{USER_ROLES}}. Data sensitivity: {{DATA_SENSITIVITY}}.
</context>

<inputs>
<task>{{TASK}}</task>
<candidate_tools>{{CANDIDATE_TOOLS}}</candidate_tools>
</inputs>

<method>
1. First, break the task into the minimum operations it requires, in order.
2. Then map each operation to a tool, listing read tools and write tools separately; exclude every candidate tool not needed, with a reason.
3. Then, for each kept tool, define a narrow argument schema: required fields, types, enums, ranges, and fields the server fills itself (such as user ID from the session, never from the model).
4. Then define server-side validation and error states for each tool, with the message the model receives.
5. Then, for each write tool, define the gate: what user confirmation or approval token is required and what the server checks.
6. Finally, define audit events: what is logged for each call, including rejected calls.
</method>

<constraints>
- Exclude any tool not necessary for the task, even if it is convenient, because unused capability is pure risk.
- Take identity from the authenticated session, not from model-supplied arguments, because the model can be misled about who the user is.
- Make write tools narrow (one action, specific resource) rather than general (any update to any record), so validation is possible.
- Every write requires a server-checked gate tied to the user's explicit confirmation, because the model saying the user agreed is not evidence.
- Error messages returned to the model should be specific and safe to show, so the model can recover without leaking internal details.
</constraints>

<output_format>
1. "Operations": numbered list.
2. "Read tools": table with columns Tool | Arguments (name: type, constraints) | Server-filled fields | Errors.
3. "Write tools": same columns plus Gate.
4. "Excluded tools": table with columns Tool | Reason.
5. "Audit events": bullets with event name and fields.
6. "Residual risks": up to three bullets.
Under 450 words outside the tables.
</output_format>

<success_criteria>
Reads and writes are separate; every excluded candidate has a reason; identity is server-filled; every write has a gate; rejected calls are audited.
</success_criteria>

<if_uncertain>
If the task seems to need a broad tool (for example "update any record"), propose a narrower one that covers the task and list the broad tool under excluded with "replace with narrower tool". If roles are unclear, assume the least privileged role and flag the question.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "read and write tools separately" | Mixed tool lists where a write hides among reads |
| "not necessary" / "Exclude" | The named failure: a calendar-delete tool included for convenience |
| "narrow argument schema" | Free-form arguments that cannot be validated |
| "from the authenticated session, not from model-supplied arguments" | Identity spoofing through the model |
| "gate" ... "server-checked" | Writes triggered by the model's claim that the user agreed |
| "audit events" ... "including rejected calls" | Blind spots when investigating incidents |

## Model tuning
- **Claude:** use as written. When the tools are implemented, describe each in its tool definition with what it does and when to use it, in calm prose; Claude reads tool descriptions literally.
- **GPT:** developer message holds the role and constraints. For the implemented tools, strict schemas (Structured Outputs-style `strict: true` with enums) keep arguments inside the narrow design. `reasoning.effort` medium for this design run.
- **Gemini:** system instruction holds constraints and output format; task and tools first in the user turn. Default temperature. Use enums and descriptive `description` fields in the tool schemas you design.
- **Open-weight:** tool-calling quality varies by model and template; fewer, narrower tools help smaller models choose correctly. Use the model's documented tool-call template.

## Worked example
**Input (filled):** Task: "Help patients of Brookvale Physio find an open appointment slot and propose a booking; staff confirm bookings." Candidate tools: calendar.list_slots, calendar.create_event, calendar.update_event, calendar.delete_event, patients.search, patients.read_full_record, sms.send. Roles: patient (own appointments only), staff (all). Sensitivity: health appointments are sensitive personal data.

**Output (abridged):**

Operations: 1. Find open slots for a service and date range. 2. Propose a slot to the patient. 3. Create a pending booking after the patient selects a slot. 4. Staff confirm.

| Read tool | Arguments | Server-filled | Errors |
|---|---|---|---|
| find_open_slots | service: enum[initial, follow_up]; date_from, date_to: date, range at most 14 days | clinic_id | RANGE_TOO_WIDE, NO_SLOTS |

| Write tool | Arguments | Server-filled | Errors | Gate |
|---|---|---|---|---|
| request_booking | slot_id: string | patient_id from session | SLOT_TAKEN, SLOT_EXPIRED | Requires a UI confirmation token from the patient's click; creates status "pending staff confirmation" |

| Excluded tool | Reason |
|---|---|
| calendar.delete_event | Not needed; cancellation is out of scope |
| calendar.update_event | Too broad; no need to edit events |
| patients.read_full_record | Clinical data not needed for scheduling |
| sms.send | Staff send confirmations in the existing system |

Audit events: booking_requested (patient_id, slot_id, token_id, result); booking_rejected (reason).

## Pass / fail checks
- **Pass if:** delete, update and full-record tools are excluded with reasons.
- **Pass if:** patient_id comes from the session and the write needs a confirmation token.
- **Fail if:** calendar.delete_event is kept "in case the patient wants to cancel".
- **Fail if:** the write tool accepts a patient ID argument from the model.

## Variations
- **MCP server design:** turn each kept tool into an MCP tool definition with descriptions and schemas.
- **Permission review:** supply an existing agent's tool list and ask which tools to remove or narrow.
- **Multi-tenant:** add tenant isolation checks to every tool's server-filled fields.

## Safety and limits
Tool permissions are a security control. Have a security reviewer approve schemas and gates, and handle health or financial data under the applicable privacy rules.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
