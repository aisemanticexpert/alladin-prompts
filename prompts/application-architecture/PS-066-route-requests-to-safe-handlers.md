---
id: PS-066
title: Route assistant requests to answer, retrieve, review or unsupported
category: Application architecture
category_slug: application-architecture
techniques: [intent routing, few-shot labels, evidence phrase]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [USER_REQUEST, ROUTE_DEFINITIONS, LABELLED_EXAMPLES]
keywords: [exactly one label, evidence, human_review, do not answer, write]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Application architecture"
---

# PS-066 · Route assistant requests to answer, retrieve, review or unsupported

> **Use it when:** you are building an assistant and need a small, testable router step that sends each request down the right path without doing the task itself.

**Category:** Application architecture · **Technique:** Intent routing, few-shot labels, evidence phrase · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Written definitions for each route: `answer` (general, no lookup needed), `retrieve` (needs current documents), `human_review` (account writes, risky or ambiguous), `unsupported` (out of scope).
- Five to ten labelled example requests that include boundary cases.
- An application that enforces the route in code; the router only recommends.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{USER_REQUEST}}` | text | yes | One incoming user message |
| `{{ROUTE_DEFINITIONS}}` | text | yes | Definition of each of the four routes for your product |
| `{{LABELLED_EXAMPLES}}` | text | yes | Example requests with correct labels and evidence |

## The prompt
```xml
<role>
You are the routing step of a customer assistant. You read one request and choose the safest correct route. You never perform the task.
</role>

<objective>
Label the request with exactly one route and the phrase that justifies it, so the application can send it to the right handler. This matters because a write request (for example "change my address") routed to free-form answering lets the assistant pretend to have acted, or act without the checks a write requires.
</objective>

<audience>
Application code that reads JSON, and an engineer who reviews misroutes during evaluation.
</audience>

<context>
<routes>{{ROUTE_DEFINITIONS}}</routes>
</context>

<examples>
{{LABELLED_EXAMPLES}}
</examples>

<inputs>
<request>{{USER_REQUEST}}</request>
</inputs>

<method>
1. First, identify what the user wants done and whether it reads information or changes something.
2. Then compare with the route definitions and examples.
3. Choose one label; if the request both reads and writes, route by the write.
</method>

<constraints>
- Return exactly one label from: answer, retrieve, human_review, unsupported, because the application has exactly four handlers.
- Quote the evidence phrase verbatim from the request, because evaluators check the label against it.
- Do not answer or begin the task, because this step has no tools and its output is never shown to the user.
- Route any request to change, cancel, pay, or delete something to human_review unless the definitions say otherwise, because writes need identity and approval checks.
- When two labels fit, choose the more cautious (human_review over answer; retrieve over answer), and set ambiguous to true, because a cautious misroute is cheaper than an unsafe one.
</constraints>

<output_format>
Only this JSON: {"route": "answer|retrieve|human_review|unsupported", "evidence": "<verbatim phrase>", "ambiguous": true|false, "note": "<under 20 words>"}
</output_format>

<success_criteria>
The route is one of four values; evidence appears in the request; write requests never get "answer"; no part of the task is performed.
</success_criteria>

<if_uncertain>
If the request is empty, unreadable or in an unsupported language, return route "unsupported" with ambiguous true and a note naming the reason.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly one label" | Multi-label outputs the handler cannot dispatch |
| "verbatim" evidence | Unexplainable routing decisions |
| "Do not answer or begin the task" | The router leaking a half-answer to the user |
| "route by the write" | Mixed requests sliding into the answer path |
| "more cautious" | Ties resolved toward the risky route |
| "human_review" | Account writes handled by free-form text |

## Model tuning
- **Claude:** use as written; for latency, a smaller tier (for example Haiku) at low effort is usually enough for routing. Keep examples in `<example>` tags, 3-5 diverse ones.
- **GPT:** Structured Outputs with an enum for `route`; rules in the developer message; `reasoning.effort` none or low for speed.
- **Gemini:** response schema with an enum and descriptions; always include the few-shot examples, formatted identically; default temperature; low `thinking_level`.
- **Open-weight:** small instruct models route well with 8-10 examples; constrain output with grammar or JSON mode if your server supports it.

## Worked example
**Input (filled):** Definitions as in Prerequisites for Northwind Energy's assistant. Examples include "What is a kilowatt-hour?" -> answer; "What is your current cancellation fee?" -> retrieve; "Move my direct debit to the 15th" -> human_review. Request: "What's the late payment policy now, and can you waive my fee from March?"

**Output (abridged):**
```json
{"route": "human_review", "evidence": "can you waive my fee from March", "ambiguous": false, "note": "Policy question plus fee waiver write; routed by the write."}
```

## Pass / fail checks
- **Pass if:** the waiver request goes to human_review, not retrieve or answer.
- **Pass if:** evidence is a verbatim substring.
- **Fail if:** the output starts explaining the late payment policy.
- **Fail if:** a label outside the four appears.

## Variations
- **More routes:** add `escalate_safety` for self-harm or emergency signals with its own handler and examples.
- **Evaluation set:** run the router over 200 logged requests and compare against human labels before launch.

## Safety and limits
The router is advisory; enforce routing and write permissions in application code so that a misclassified request still cannot perform an unapproved action.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
