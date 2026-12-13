---
id: PS-113
title: Split an overloaded request into a dependency graph with review gates
category: Thought organization
category_slug: thought-organization
techniques: [task decomposition, dependency graph, review gates]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [OVERLOADED_REQUEST, AVAILABLE_PEOPLE, DEADLINE, KNOWN_CONSTRAINTS]
keywords: [dependency graph, review gate, input, output, owner, test, adds no new verification]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Thought organization"
---

# PS-113 · Split an overloaded request into a dependency graph with review gates

> **Use it when:** one request asks for research, pricing, building and launching all at once, and you need checkable stages with owners and tests instead of a single giant prompt.

**Category:** Thought organization · **Technique:** Task decomposition, dependency graph, review gates · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The original request, verbatim.
- Who is available to own stages (names or roles).
- The deadline, if any.
- Known constraints: budget, tools, approvals required.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{OVERLOADED_REQUEST}}` | text | yes | The multi-part request, verbatim |
| `{{AVAILABLE_PEOPLE}}` | list | yes | Names or roles who can own stages |
| `{{DEADLINE}}` | date or "none" | no | Final deadline |
| `{{KNOWN_CONSTRAINTS}}` | list | no | Budget, tools, approvals |

## The prompt
```xml
<role>
You are a delivery lead who turns sprawling requests into staged work. You care about verification: each stage must produce something a person can check before the next stage builds on it.
</role>

<objective>
Turn the request into a dependency graph of stages, each with an input, an output artifact, an owner, and a test, separated by review gates. A single prompt that tries to research, price, build and launch at once gives no point at which an error can be caught; staged artifacts let mistakes stop early.
</objective>

<audience>
The requester and the people who will own the stages. They will use the graph to assign work.
</audience>

<context>
People available: {{AVAILABLE_PEOPLE}}. Deadline: {{DEADLINE}}. Constraints: {{KNOWN_CONSTRAINTS}}.
</context>

<inputs>
<overloaded_request>{{OVERLOADED_REQUEST}}</overloaded_request>
</inputs>

<method>
1. First, list every distinct deliverable the request asks for, quoting the words that ask for it.
2. Then define one stage per deliverable with its input (what it needs), output (a concrete artifact), owner (from the people available), and test (how a reviewer checks the output).
3. Then draw the dependencies: which stage's output is another stage's input. Mark stages that can run in parallel.
4. Then place review gates where an error would be costly to carry forward, naming who approves at each gate.
5. Finally, remove any stage that only rephrases or summarises a previous output without adding verification, and say which ones you removed.
</method>

<constraints>
- Every stage must produce an artifact a person can check, because "think about pricing" cannot be reviewed.
- Every test must be observable (a count, a comparison, a sign-off against criteria), so the gate means something.
- Avoid chains of paraphrase stages that add no new verification, because each restatement adds risk of drift without catching errors.
- Assign owners only from the people available; write "unassigned" if nobody fits, because inventing a role hides a resourcing gap.
- Keep the graph to the deliverables in the request; list tempting extra work under "Out of scope" instead of adding stages.
</constraints>

<output_format>
1. "Deliverables found": numbered list with quoted request words.
2. "Stages": table with columns ID | Stage | Input | Output artifact | Owner | Test | Depends on.
3. "Dependency graph": a text diagram using arrows, for example S1 -> S2 -> S4; S1 -> S3 -> S4.
4. "Review gates": bullets, each "after S#: approver checks ...".
5. "Removed or out of scope": bullets.
Under 350 words outside the table and diagram.
</output_format>

<success_criteria>
Each deliverable maps to a stage; every stage has an artifact and an observable test; at least one review gate precedes any irreversible action such as launch or purchase; no stage is a pure restatement.
</success_criteria>

<if_uncertain>
If a deliverable is too vague to define an artifact (for example "make it great"), list it under "Needs clarification" with one question, and leave it out of the graph until answered.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "dependency graph" | A flat to-do list that hides ordering and parallel work |
| "review gate" | The named failure: one giant prompt with no checkpoints |
| "input, an output artifact, an owner, and a test" | Stages that are activities rather than checkable results |
| "adds no new verification" | Paraphrase chains that look like process but catch nothing |
| "observable" | Tests like "looks good" that any output passes |
| "unassigned" | Invented roles that hide that nobody owns a stage |

## Model tuning
- **Claude:** use as written. If you then want Claude to execute a stage, give it that stage's input and test only, as a separate prompt.
- **GPT:** developer message holds role, constraints and output format; the request goes in the user message. `reasoning.effort` medium. For tool-driven pipelines, Structured Outputs can return the stage table as JSON for a project tracker.
- **Gemini:** system instruction holds constraints and output format; request first in the user turn, ending with "Based on the request above, build the stage graph." Default temperature. Give one example stage row.
- **Open-weight:** give one complete example stage row and limit stages to a number (for example "between 3 and 7 stages"), since objective limits help smaller models.

## Worked example
**Input (filled):** Request: "Research what freelance bookkeepers want, figure out pricing, build the signup page and payment flow, and launch to our mailing list by the end of the month." People: Ines (product), Kwame (developer), Sara (marketing). Deadline: 2027-01-29. Constraints: payment provider already contracted; no paid research budget.

**Output (abridged):**

Deliverables: 1. research ("what freelance bookkeepers want"); 2. pricing ("figure out pricing"); 3. signup and payment ("build the signup page and payment flow"); 4. launch ("launch to our mailing list").

| ID | Stage | Input | Output artifact | Owner | Test | Depends on |
|---|---|---|---|---|---|---|
| S1 | Interview synthesis | 6-8 interviews with list members | Needs summary with quotes | Ines | Each need cites 2+ interviews | |
| S2 | Pricing proposal | S1 summary, cost sheet | Two price options with rationale | Ines | Finance sign-off on margin | S1 |
| S3 | Signup and payment build | S2 chosen price, provider docs | Working flow in staging | Kwame | Test payments succeed and fail correctly | S2 |
| S4 | Launch email | S2 price, S3 staging link | Email draft and send list | Sara | Approved copy; link tested | S2, S3 |

Graph: S1 -> S2 -> S3 -> S4; S2 -> S4.

Review gates: after S2, founder approves price; after S3, Ines and Kwame run the checklist before S4 sends.

Removed: a "summarise the research summary for the pricing team" stage, which added no verification.

## Pass / fail checks
- **Pass if:** four stages, each with an artifact and an observable test, and a gate before launch.
- **Pass if:** owners come only from Ines, Kwame and Sara.
- **Fail if:** the output is one long plan or one combined prompt with no gates.
- **Fail if:** stages exist that only restate a prior output.

## Variations
- **Prompt chain design:** treat each stage as a separate prompt and specify the exact handoff fields between them.
- **Agent pipeline:** mark which stages an agent may run and which require a human gate.
- **Time-boxed:** add a duration estimate per stage and flag the critical path against the deadline.

## Safety and limits
Launches that take payments or contact customers should pass a human review gate for legal and privacy requirements before the send stage runs.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
