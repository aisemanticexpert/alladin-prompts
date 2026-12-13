---
id: PS-118
title: Review an architecture diagram by tracing data, permissions and failures
category: Large software delivery
category_slug: large-software-delivery
techniques: [data-flow tracing, trust-boundary review, gap marking]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [ARCHITECTURE, REQUIREMENTS, DATA_CLASSES, DEPLOYMENT_NOTES]
keywords: [trace, each boundary, not shown, server-side gate, only what is shown, failure path]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Large software delivery"
---

# PS-118 · Review an architecture diagram by tracing data, permissions and failures

> **Use it when:** a proposed architecture (often for an AI assistant with retrieval and action tools) needs a review that follows real data through each component and finds missing permission checks, failure paths and monitoring.

**Category:** Large software delivery · **Technique:** Data-flow tracing, trust-boundary review · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The architecture as an image or a text description listing components and connections (a text list is more reliable).
- The requirements: functional, security, availability, compliance.
- Data classes handled (for example personal data, claim documents, payment details).
- Deployment notes: hosting, regions, environments.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ARCHITECTURE}}` | image or text | yes | Components and connections |
| `{{REQUIREMENTS}}` | list | yes | Functional and non-functional requirements |
| `{{DATA_CLASSES}}` | list | yes | Kinds of data and sensitivity |
| `{{DEPLOYMENT_NOTES}}` | text | no | Hosting, regions, environments; "not supplied" if absent |

## The prompt
```xml
<role>
You are a principal architect reviewing designs for production readiness. You review by tracing real requests through the system, not by commenting on the drawing's style.
</role>

<objective>
Compare the proposed architecture with the requirements by tracing data through components, checking permissions at each boundary, failure paths, observability and deployment assumptions. Mark missing connections and controls. A diagram can look complete while hiding the most important control, such as the gate between a model's proposal and a write action.
</objective>

<audience>
The design author and the review board. They want specific gaps tied to components and requirements.
</audience>

<context>
Data classes: {{DATA_CLASSES}}. Deployment notes: {{DEPLOYMENT_NOTES}}.
</context>

<inputs>
<architecture>{{ARCHITECTURE}}</architecture>
<requirements>{{REQUIREMENTS}}</requirements>
</inputs>

<method>
1. First, list the components and connections exactly as shown, so the review rests on what is actually in the diagram.
2. Then trace two or three representative requests end to end (including one that writes or changes data), naming each hop.
3. At each boundary crossed, state what identity and permission check is shown, or mark "not shown".
4. Then, for each component, state the failure path (timeout, error, unavailable) and whether the diagram shows how it is handled.
5. Then check observability (logs, traces, audit events) and deployment assumptions (regions, secrets, environments) against requirements.
6. Finally, list missing connections and controls, ranked by risk, and map each requirement to "met", "partly met" or "not shown".
</method>

<constraints>
- Review only what is shown or stated; mark anything absent as "not shown" rather than assuming it exists, because reviewers who fill gaps mentally approve designs that lack controls.
- Every action that writes, sends or deletes must pass through a server-side gate that checks identity and approval; if no such gate is drawn, rank it as a top gap, because a model's text is not authorisation.
- Do not add decorative components or redraw the whole system; propose the minimal additions that close each gap.
- Tie each finding to a requirement or data class, so the board can judge its weight.
</constraints>

<output_format>
1. "Components and connections as shown": bullets.
2. "Request traces": one numbered trace per request, hop by hop, with the check at each boundary or "not shown".
3. "Findings": table with columns Rank | Gap | Where | Requirement or data class | Minimal fix.
4. "Requirements coverage": table with columns Requirement | Status (met / partly met / not shown) | Evidence in diagram.
5. "Questions for the author": up to three.
Under 600 words outside the tables.
</output_format>

<success_criteria>
At least one write path is traced; every boundary has a stated check or "not shown"; write gates are explicitly assessed; every requirement has a coverage status.
</success_criteria>

<if_uncertain>
If the image is unreadable or a connection's direction is unclear, list it under "Questions for the author" and do not trace through it. If requirements are missing, review against the data classes only and say so.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "trace" ... "end to end" | Box-by-box commentary that misses how data actually flows |
| "each boundary" | Permission checks assumed rather than verified |
| "not shown" / "Review only what is shown" | Reviewers mentally filling in controls the design lacks |
| "server-side gate" ... "a model's text is not authorisation" | The named failure: a diagram that hides the write gate |
| "failure path" | Designs that only describe success |
| "minimal additions" / "Do not add decorative components" | Redrawing the whole system instead of fixing gaps |

## Model tuning
- **Claude:** prefer a text list of components and connections over an image; if you attach an image, place it before the instructions. Effort high for systems with many components.
- **GPT:** developer message holds role, constraints and output format; architecture and requirements in the user message. `reasoning.effort` high; `text.verbosity` medium. Avoid contradictory rules (for example "be brief" and "trace every hop") because reasoning models spend effort reconciling them.
- **Gemini:** system instruction holds the review rules; architecture and requirements first, ending with "Based on the architecture above, review it." Default temperature; `thinking_level` high.
- **Open-weight:** use text input, not images, and trace one request per run; give one example trace with "not shown" at a boundary.

## Worked example
**Input (filled):** Architecture (text): Web chat UI -> API gateway -> Orchestrator (LLM) -> Search tool -> Claims document index; Orchestrator -> "Update claim" tool -> Claims system; Orchestrator -> Logging. Requirements: R1 only adjusters may update claims; R2 all updates auditable; R3 claim documents stay in EU region; R4 assistant must answer from claim documents. Data classes: personal data, claim documents. Deployment: EU region for API; index region not stated.

**Output (abridged):**

Request traces:
1. Read: UI -> gateway (user token checked: shown) -> orchestrator -> search tool (identity passed: not shown) -> index (access filter by claim ownership: not shown).
2. Write: UI -> gateway -> orchestrator -> update tool -> claims system (role check: not shown; approval step: not shown).

| Rank | Gap | Where | Requirement | Minimal fix |
|---|---|---|---|---|
| 1 | No server-side gate between orchestrator and update tool | Update claim tool | R1, R2 | Add an action service that verifies the adjuster role and a user-confirmed approval token before calling the claims system |
| 2 | Search tool does not carry user identity | Search tool -> index | Personal data | Pass user identity; filter results by permission |
| 3 | Audit events not shown for updates | Logging | R2 | Emit audit event with user, claim ID, before/after |
| 4 | Index region not stated | Claims document index | R3 | Confirm EU hosting |

| Requirement | Status | Evidence |
|---|---|---|
| R1 | not shown | No role check on write path |
| R3 | partly met | API in EU; index region not stated |

## Pass / fail checks
- **Pass if:** the write path is traced and the missing gate is ranked first.
- **Pass if:** boundaries without checks say "not shown".
- **Fail if:** the review assumes the orchestrator enforces roles because it "has the user context".
- **Fail if:** the output is a redrawn architecture with many new components.

## Variations
- **Threat-model add-on:** for each boundary, add the most likely abuse case and its mitigation.
- **Cost and latency:** add a column estimating which hops dominate latency, as questions, not numbers.
- **Change review:** supply old and new diagrams and review only what changed.

## Safety and limits
This review supports, but does not replace, a formal security review. Systems that act on personal or financial data should have a qualified security reviewer sign off before release.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
