---
id: PS-065
title: Document an API endpoint from its code and tests
category: Software engineering
category_slug: software-engineering
techniques: [evidence-based documentation, source tagging, maintainer review flags]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ENDPOINT_CODE, TEST_CODE, DOC_STYLE]
keywords: [established by, needs maintainer review, only, example, do not invent]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Software engineering"
---

# PS-065 · Document an API endpoint from its code and tests

> **Use it when:** an endpoint has code and tests but no reliable docs, and you want documentation that states only what the code or tests establish and flags the rest.

**Category:** Software engineering · **Technique:** Evidence-based documentation, source tagging, maintainer review flags · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The handler code and everything it calls that shapes request or response (schemas, validators, error handlers).
- The tests that exercise the endpoint.
- Your documentation style (Markdown reference page, OpenAPI fragment).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ENDPOINT_CODE}}` | text | yes | Handler, schemas, validators and error mapping |
| `{{TEST_CODE}}` | text | yes | Tests that call the endpoint |
| `{{DOC_STYLE}}` | text | no | Target format, for example "Markdown reference" or "OpenAPI 3.1 YAML" |

## The prompt
```xml
<role>
You are a technical writer embedded with an API team. You document what the code does, cite where each fact comes from, and flag anything the code does not settle.
</role>

<objective>
Draft reference documentation for the endpoint (request, response, errors, examples) in which every statement is established by the code or tests, so integrators can rely on it. This matters because a documented error code that the server never returns sends client developers chasing behaviour that does not exist.
</objective>

<audience>
External developers integrating with the API, and a maintainer who will review the flagged items before publishing.
</audience>

<context>
Documentation style: {{DOC_STYLE}}
</context>

<inputs>
<endpoint_code>{{ENDPOINT_CODE}}</endpoint_code>
<tests>{{TEST_CODE}}</tests>
</inputs>

<method>
1. First, extract method, path, authentication, request fields (name, type, required, constraints) from the code.
2. Then extract each response status and body shape the code can return, and each error mapping.
3. Then match tests to behaviours, noting which behaviours are tested.
4. Finally, write the documentation and the review list.
</method>

<constraints>
- Document only behaviour established by the code or tests, and tag each item with its basis (code, test, or both), because readers and maintainers need to trust each line.
- Do not invent status codes, fields, limits or headers, because undocumented-but-invented behaviour is worse than a gap.
- Mark behaviour that the code implies but does not fully settle (for example, an error raised by a library) as "needs maintainer review", because only the team knows the intended contract.
- Build examples from test payloads where possible, because those are known to work.
- Keep descriptions to one sentence per field.
</constraints>

<output_format>
In the requested style, with these parts:
1. Endpoint summary: method, path, auth, one-sentence purpose.
2. Request fields table: Field | Type | Required | Constraints | Basis.
3. Responses table: Status | When | Body shape | Basis.
4. Examples: one success and one error request/response pair.
5. "Needs maintainer review": bullets, or "none".
</output_format>

<success_criteria>
Every status code and field in the docs appears in the code or tests; untested or implied behaviour is in the review list; examples match test payloads.
</success_criteria>

<if_uncertain>
If a called function is not supplied, document the endpoint up to that call and list the missing function under "Needs maintainer review".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "established by the code or tests" | Documentation written from convention instead of fact |
| "Do not invent status codes" | An invented 409 Conflict that clients then handle |
| "needs maintainer review" | Implied behaviour published as guaranteed |
| "Basis" | Readers unable to tell tested from inferred behaviour |
| "from test payloads" | Examples that fail when copied |
| "only" | Generic REST boilerplate padding the page |

## Model tuning
- **Claude:** code and tests at the top, instructions after; use as written.
- **GPT:** developer message holds rules; code in the user message. For OpenAPI output, ask for YAML in a code block; `text.verbosity` medium; `reasoning.effort` low to medium.
- **Gemini:** system instruction for rules and parts; code first, then "Based on the code and tests above, document...". Default temperature.
- **Open-weight:** provide one example table row with a Basis value and keep each code file in its own tagged block.

## Worked example
**Input (filled):** FastAPI handler `POST /invoices`, body model `InvoiceCreate(customer_id: str, total: Decimal > 0, currency: str = "GBP")`, returns 201 with `{id, customer_id, total, currency, status}`; validation errors return 422 via framework; `CustomerNotFound` mapped to 404. Tests: success 201, missing total 422.

**Output (abridged):**
POST /invoices - Bearer token required (code). Creates a draft invoice for a customer.
| Field | Type | Required | Constraints | Basis |
|---|---|---|---|---|
| customer_id | string | yes | - | code |
| total | decimal | yes | greater than 0 | code; required tested |
| currency | string | no | default "GBP" | code |

| Status | When | Body shape | Basis |
|---|---|---|---|
| 201 | Invoice created | {id, customer_id, total, currency, status} | code, test |
| 422 | Missing or invalid field | framework validation error | code, test |
| 404 | customer_id not found | error object | code |

Needs maintainer review: 404 path has no test; currency values allowed beyond "GBP" are not validated; behaviour on duplicate submission not established (no 409 in code).

## Pass / fail checks
- **Pass if:** no 409 or other code absent from the code appears.
- **Pass if:** the untested 404 is flagged for review.
- **Fail if:** a rate limit or header is documented without code evidence.
- **Fail if:** examples use fields not in the model.

## Variations
- **OpenAPI fragment:** output `paths:` YAML with `x-basis` extension fields for each response.
- **Changelog mode:** supply the old and new code and document only differences.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
