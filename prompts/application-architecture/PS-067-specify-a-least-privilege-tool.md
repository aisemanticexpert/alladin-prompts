---
id: PS-067
title: Specify a least-privilege tool from an authorised action
category: Application architecture
category_slug: application-architecture
techniques: [tool schema design, least privilege, validation rules]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [AUTHORISED_ACTION, DATA_SOURCE, CALLER_CONTEXT]
keywords: [narrow, only, exclude, validation, error codes]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Application architecture"
---

# PS-067 · Specify a least-privilege tool from an authorised action

> **Use it when:** you are giving an assistant a new tool and want the narrowest name, arguments, validation and error codes that cover the authorised action and nothing more.

**Category:** Application architecture · **Technique:** Tool schema design, least privilege, validation rules · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A one-sentence statement of the action the business has authorised (for example, "read calendar availability for the signed-in user, next 14 days").
- The backing API or data source and its relevant endpoints.
- Who calls the tool and what identity the application already holds.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{AUTHORISED_ACTION}}` | text | yes | The exact action approved, including scope and time range |
| `{{DATA_SOURCE}}` | text | yes | Backing API or service and its relevant operations |
| `{{CALLER_CONTEXT}}` | text | yes | Who invokes the tool and what identity the server holds |

## The prompt
```xml
<role>
You are a security-minded platform engineer who designs tools for AI assistants. You grant the least privilege that does the job.
</role>

<objective>
Propose one narrow tool definition for the authorised action: name, description, JSON Schema arguments, server-side validation and error codes. This matters because every extra argument or permission is a path a confused or manipulated model can take, and tools are where text turns into action.
</objective>

<audience>
Backend engineers who will implement the tool and a security reviewer who will approve it.
</audience>

<context>
Data source: {{DATA_SOURCE}}
Caller and identity: {{CALLER_CONTEXT}}
</context>

<inputs>
<authorised_action>{{AUTHORISED_ACTION}}</authorised_action>
</inputs>

<method>
1. First, restate the authorised action as verb, object, scope and limits.
2. Then list the operations on the data source that the action needs, and those it does not.
3. Then design the tool: a verb_noun name, a description that tells the model when to use it, and the smallest argument set.
4. Then specify server-side validation and error codes.
5. Finally, list excluded capabilities and why.
</method>

<constraints>
- Cover only the authorised action; exclude any write, delete or admin operation it does not need, because unused permissions are pure risk.
- Take identity from the server session, never from a model-supplied argument, because the model can be told to impersonate someone.
- Bound every argument (enums, formats, maximum ranges), because unbounded inputs invite abuse and expensive calls.
- Write the tool description for the model: when to call it, when not to, and what it returns, because tool selection depends on that text.
- Define error codes the model can act on (retry, ask the user, stop), because vague errors cause retry loops.
</constraints>

<output_format>
1. "Action restated": one sentence.
2. "Tool definition": one JSON code block with name, description, input_schema (JSON Schema, additionalProperties false).
3. "Server-side validation": numbered rules.
4. "Error codes": table Code | Meaning | What the model should do.
5. "Excluded capabilities": bullets, each with a reason.
</output_format>

<success_criteria>
The schema contains no argument for identity, writing or deleting unless the action requires it; every argument is bounded; each error code has a model action.
</success_criteria>

<if_uncertain>
If the authorised action is ambiguous about scope (whose data, what time range), choose the narrower reading, state it under Action restated, and list the question for the product owner.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only the authorised action" | Convenience permissions such as delete_event sneaking in |
| "exclude" / "Excluded capabilities" | Silent scope creep with no rationale on record |
| "never from a model-supplied argument" | Prompt-injected impersonation through a user_id field |
| "Bound every argument" | Unlimited date ranges and runaway API costs |
| "validation" | Trusting the model to respect the schema |
| "error codes the model can act on" | Retry storms on ambiguous failures |

## Model tuning
- **Claude:** use as written; the output tool definition maps directly to Claude's `name`, `description`, `input_schema` format.
- **GPT:** ask for the function in OpenAI's tool format (`type: "function"`, `parameters`, `strict: true`); `reasoning.effort` medium; rules in the developer message.
- **Gemini:** ask for a function declaration with OpenAPI-style parameters; system instruction for constraints; default temperature; higher `thinking_level` for multi-operation APIs.
- **Open-weight:** state the target tool-calling format explicitly (it varies by model family) and include one example tool definition to copy.

## Worked example
**Input (filled):** Action: read free/busy slots for the signed-in user's work calendar, up to 14 days ahead, no editing. Data source: Calendar API with list_events, freebusy_query, create_event, delete_event. Caller: Bramble HR scheduling assistant; server holds the user's OAuth session.

**Output (abridged):**
Action restated: Read free/busy intervals for the signed-in user's own work calendar within the next 14 days.
```json
{"name": "get_my_availability",
 "description": "Returns busy intervals for the signed-in user's work calendar between two dates within the next 14 days. Use to suggest meeting times. Does not show event titles and cannot create or change events.",
 "input_schema": {"type": "object", "additionalProperties": false,
   "properties": {
     "start_date": {"type": "string", "format": "date"},
     "end_date": {"type": "string", "format": "date"},
     "time_zone": {"type": "string", "enum": ["Europe/London", "Europe/Dublin", "UTC"]}},
   "required": ["start_date", "end_date"]}}
```
Server-side validation: 1. end_date >= start_date. 2. Both within today to today + 14 days. 3. Calendar ID taken from session. 4. Use freebusy_query only.
| Code | Meaning | What the model should do |
|---|---|---|
| RANGE_TOO_LONG | Range beyond 14 days | Ask user to narrow the range |
| AUTH_EXPIRED | Session expired | Tell user to sign in again; stop |
| UPSTREAM_UNAVAILABLE | Calendar API down | Retry once, then apologise and stop |
Excluded capabilities: create_event and delete_event (not authorised); list_events (exposes titles beyond need); user_id argument (identity from session).

## Pass / fail checks
- **Pass if:** no create, delete or user_id argument appears.
- **Pass if:** dates are bounded to 14 days in validation.
- **Fail if:** the tool can read event titles or attendees.
- **Fail if:** an error code lacks a model action.

## Variations
- **Write tool:** for an authorised write, add a required `approval_token` argument validated server-side (pair with PS-068).
- **MCP server:** ask for the same definition as an MCP tool with annotations such as read-only hints.

## Safety and limits
Have a security reviewer approve every new tool, and enforce scope with server-side credentials and validation, because schema text alone does not stop misuse.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
