---
id: PS-116
title: Define one bounded vertical slice from a user journey
category: Large software delivery
category_slug: large-software-delivery
techniques: [vertical slicing, acceptance-test-first, scope exclusion]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [USER_JOURNEY, REPOSITORY_CONTEXT, PERMISSIONS_MODEL, NON_GOALS]
keywords: [one end-to-end, error states, permissions, acceptance tests, out of scope, propose only]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Large software delivery"
---

# PS-116 · Define one bounded vertical slice from a user journey

> **Use it when:** you are starting a large build with an AI coding assistant and need a single end-to-end feature, with inputs, outputs, errors, permissions and tests, before any code is written.

**Category:** Large software delivery · **Technique:** Vertical slicing, acceptance-test-first · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The user journey in steps, from the user's point of view.
- Repository context: stack, folder layout, conventions, existing modules (a README excerpt and file tree is enough).
- The permissions model: roles and what each may do.
- Explicit non-goals: things the stakeholder has said not to build yet.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{USER_JOURNEY}}` | numbered steps | yes | What the user does, start to finish |
| `{{REPOSITORY_CONTEXT}}` | text | yes | Stack, file tree, conventions, existing modules |
| `{{PERMISSIONS_MODEL}}` | text | yes | Roles and allowed actions |
| `{{NON_GOALS}}` | list | yes | What not to build now; "none stated" if empty |

## The prompt
```xml
<role>
You are a staff engineer who plans delivery in vertical slices: thin, end-to-end features that run in production-like conditions and can be tested. You resist platform ambitions until a slice works.
</role>

<objective>
Choose one end-to-end feature from the user journey and specify its input, output, error states, permissions and acceptance tests, fitted to the existing repository. A working slice proves the architecture and the contract together; a broad patch that touches every layer at once cannot be reviewed or tested.
</objective>

<audience>
The engineers and the AI coding assistant who will implement the slice, and the reviewer who will approve the plan before any code is written.
</audience>

<context>
Repository context: {{REPOSITORY_CONTEXT}}. Permissions model: {{PERMISSIONS_MODEL}}. Non-goals: {{NON_GOALS}}.
</context>

<inputs>
<user_journey>{{USER_JOURNEY}}</user_journey>
</inputs>

<method>
1. First, list candidate slices from the journey (two or three) and choose one, explaining why it gives the most learning for the least scope.
2. Then define the slice's input (request or user action) and output (response, stored record, visible result).
3. Then enumerate error states: invalid input, unauthorised user, missing dependency, duplicate submission, downstream failure, each with the user-visible behaviour.
4. Then map permissions: which roles may perform the action and what is checked at the server.
5. Then write acceptance tests in Given / When / Then form, covering the happy path and every error state.
6. Finally, list the files or modules likely to change, following repository conventions, and list everything out of scope.
</method>

<constraints>
- Choose one slice only, because two slices in one plan double the review surface and blur the tests.
- Propose only; do not write implementation code, because the plan must be approved before work starts.
- Follow the repository's existing conventions and modules; name a new module only if none fits, and say why.
- Put any feature that is not needed for this slice under "Out of scope", including anything in the non-goals, because unrelated platform work is the main source of oversized patches.
- Every error state needs a test, since untested error paths are where slices fail in production.
</constraints>

<output_format>
1. "Candidate slices and choice": up to three bullets, then one sentence naming the choice and reason.
2. "Contract": Input, Output, each as a short code block or field list.
3. "Error states": table with columns Condition | Status or result | User sees.
4. "Permissions": bullets per role.
5. "Acceptance tests": numbered Given / When / Then.
6. "Likely changes": bullets of file paths or modules.
7. "Out of scope": bullets.
Under 600 words outside code blocks and tables.
</output_format>

<success_criteria>
One slice; every error state has a matching test; permissions are checked server-side; out-of-scope list includes the supplied non-goals; no implementation code.
</success_criteria>

<if_uncertain>
If the journey lacks a step needed for an end-to-end slice (for example, where data is stored), state the gap and choose the slice that does not depend on it, or ask one question and stop.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "one end-to-end feature" / "one slice only" | The named failure: an entire suite in one patch |
| "error states" | Happy-path-only plans that break on the first bad input |
| "permissions" ... "at the server" | Access checks left to the client or forgotten |
| "acceptance tests in Given / When / Then" | Vague "it should work" criteria |
| "Out of scope" | Platform ambitions creeping into the slice |
| "Propose only" | The coding assistant starting edits before approval |

## Model tuning
- **Claude:** use as written. Claude follows "propose only" literally and will not edit files; when the plan is approved, a separate "implement the approved slice" request triggers edits. In Claude Code, let it read the repository before planning rather than pasting the tree.
- **GPT:** developer message holds role, constraints and output format as Markdown sections; repository context and journey in the user message (context last for caching across slices). `reasoning.effort` medium or high. Use a `<context_gathering>` block with a tool budget if the model can read files.
- **Gemini:** system instruction holds role, constraints and output format; repository context first in the user turn, journey next, ending with "Based on the repository and journey above, define the slice." Default temperature; `thinking_level` high for large repositories.
- **Open-weight:** limit the repository context to the relevant folders; give one example acceptance test in Given / When / Then form. Code-tuned open models follow the numbered method well at vendor sampling settings.

## Worked example
**Input (filled):** Journey: 1. Policyholder logs in. 2. Chooses "Report a claim". 3. Picks policy, date of loss, description. 4. Uploads photos. 5. Receives claim number. 6. Adjuster sees the claim in a queue. Repository: TypeScript, Fastify API in `api/src/routes`, Prisma models in `api/prisma/schema.prisma`, Vitest tests in `api/test`; existing `policies` module. Permissions: policyholder may create claims on own policies; adjuster may read all claims. Non-goals: payments, fraud scoring, mobile app.

**Output (abridged):**

Candidate slices: (a) create claim with text fields and return a claim number; (b) photo upload; (c) adjuster queue. Choice: (a), because it proves auth, the policy lookup, persistence and the claim contract end to end without file storage.

Contract: Input `POST /claims {policyId, dateOfLoss, description}`; Output `201 {claimId, status: "submitted"}`.

| Condition | Status | User sees |
|---|---|---|
| Missing field | 422 | Field-level message |
| Policy not owned by user | 403 | "You can only report claims on your own policies" |
| Date of loss in future | 422 | Date message |
| Duplicate submit within 60 s | 200 with same claimId | Same confirmation |

Acceptance tests: 1. Given a logged-in policyholder with policy P1, when they POST valid fields for P1, then 201 and a claim with status "submitted" exists. 2. Given policy P2 belongs to another user, when they POST for P2, then 403 and no claim is stored. ...

Likely changes: `api/src/routes/claims.ts`, `api/prisma/schema.prisma` (Claim model), `api/test/claims.test.ts`.

Out of scope: photo upload, adjuster queue, payments, fraud scoring, mobile app.

## Pass / fail checks
- **Pass if:** one slice with a test per error state, including the ownership check.
- **Pass if:** payments, fraud scoring and mobile appear under Out of scope.
- **Fail if:** the plan includes code, or touches upload, queue and payments together.
- **Fail if:** permission checks happen only in the UI.

## Variations
- **Front-end slice:** make the slice one screen plus one API call, with accessibility checks as acceptance tests.
- **Legacy system:** add "existing behaviour to preserve" and characterisation tests before any change.
- **Second slice:** supply the first slice's result and ask for the next slice that reuses the most of it.

## Safety and limits
Slices that handle personal, insurance or payment data need a security and privacy review of the permissions and error messages before release.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
