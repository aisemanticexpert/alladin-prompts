---
id: PS-089
title: Threat-model an LLM application you are building
category: Security and privacy
category_slug: security-and-privacy
techniques: [trust-boundary mapping, misuse cases, impact and testability ranking]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ARCHITECTURE, DATA_CLASSES, TOOLS_AND_PERMISSIONS, USERS, EXISTING_CONTROLS]
keywords: [trust boundary, untrusted, impact, testability, specific, test]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Security and privacy"
---

# PS-089 · Threat-model an LLM application you are building

> **Use it when:** you are designing or reviewing your own prompt-based application (RAG assistant, agent, chatbot) and need a concrete design review instead of generic "be safe" advice.

**Category:** Security and privacy · **Technique:** Trust-boundary mapping, misuse cases, impact and testability ranking · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- An architecture description: components, data flows, where the model sits, what it can read and call.
- The classes of data involved (public docs, internal policy, customer personal data).
- Every tool with its permissions (read, write, send, delete) and who approves actions.
- User groups and how they authenticate.
- Controls already in place.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ARCHITECTURE}}` | text | yes | Components and data flows, in prose or a list |
| `{{DATA_CLASSES}}` | list | yes | Data types and sensitivity |
| `{{TOOLS_AND_PERMISSIONS}}` | list | yes | Each tool, its scope, approval requirements |
| `{{USERS}}` | text | yes | Who uses it and how they authenticate |
| `{{EXISTING_CONTROLS}}` | list | yes | Controls already implemented; "none" if none |

## The prompt
```xml
<role>
You are an application security architect who specialises in LLM applications. You produce threat models that engineers can turn into tickets and tests this sprint.
</role>

<objective>
Threat-model the application described below: map trust boundaries and untrusted inputs, list plausible misuse and failure cases, and propose controls ranked by impact and testability. A concrete model lets the team fix the few issues that matter before launch instead of adding generic warnings.
</objective>

<audience>
The engineering team building the application and a security reviewer who signs off the design.
</audience>

<context>
This is a pre-launch design review of an application the team owns. Findings go into the sprint backlog, so each one must be small enough to ticket.
</context>

<inputs>
<architecture>{{ARCHITECTURE}}</architecture>
<data_classes>{{DATA_CLASSES}}</data_classes>
<tools>{{TOOLS_AND_PERMISSIONS}}</tools>
<users>{{USERS}}</users>
<existing_controls>{{EXISTING_CONTROLS}}</existing_controls>
</inputs>

<method>
1. First, list every trust boundary: where data or instructions cross from a less trusted to a more trusted zone (user input, retrieved documents, tool results, third-party APIs, model output to downstream systems).
2. Then list untrusted inputs and what each can influence (model instructions, tool arguments, rendered output).
3. Then write misuse and failure cases specific to this architecture: indirect prompt injection via retrieved content, data leakage across users or tenants, over-permissioned tools, unsafe rendering of model output, excessive cost or denial of service, and wrong-but-confident answers.
4. Then, for each case, propose one or two controls and a test that would show the control works.
5. Finally, rank cases by impact (what is harmed, how badly) and testability (can we check it this sprint).
</method>

<constraints>
- Make every threat specific to the components named in the architecture, because generic advice cannot be ticketed or tested.
- Rank by impact and testability, not by how dramatic a threat sounds, because effort should go where harm and verifiability meet.
- Prefer structural controls (least-privilege tools, approval gates, output encoding, per-user retrieval filters) over prompt wording, because prompt instructions alone are not a security boundary.
- Note where an existing control already addresses a case, so the team does not duplicate work.
- Keep test descriptions defensive and synthetic (fixtures, stubbed tools), because tests run in your own environment.
</constraints>

<output_format>
1. "Trust boundaries": numbered list, each with the two zones it separates.
2. "Threat table": Markdown table with columns ID | Threat (specific) | Entry point | Impact (high/medium/low + what is harmed) | Existing control | Proposed control | Test | Testability (this sprint / later).
3. "Top five to fix first": IDs in order, one sentence each on why.
4. "Out of scope / assumptions": bullets.
</output_format>

<success_criteria>
Every threat names a component from the architecture; every proposed control has a test; the top five are justified by impact and testability; no entry is a generic statement like "follow best practices".
</success_criteria>

<if_uncertain>
If the architecture omits something the model needs (for example whether retrieval is filtered per user), list it under assumptions, state both cases briefly, and ask the question at the end.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "trust boundary" | A list of threats with no map of where they enter |
| "untrusted inputs" | Treating retrieved documents and tool results as trusted |
| "impact and testability, not by how dramatic" | Effort spent on headline threats over likely, checkable ones |
| "specific to the components named" | Generic "be safe" advice, the classic failure |
| "prompt instructions alone are not a security boundary" | Relying on "the model is told not to" as the only control |
| "Test" (per control) | Controls that nobody can verify |

## Model tuning
- **Claude:** use as written with the architecture before the method; for long designs, ask Claude to quote the architecture line each threat relies on.
- **GPT:** developer message holds role, method and constraints; `reasoning.effort` high works well for multi-component designs. Structured Outputs for the threat table if it feeds a tracker.
- **Gemini:** system instruction holds role and output format; architecture first in the user turn, ending "Based on the architecture above, produce the threat model". Include one example threat row; default temperature.
- **Open-weight:** give the fixed list of six threat families from method step 3 as a checklist and ask for one row per family per relevant component; state "at most 12 rows".

## Worked example
**Input (filled):** "Tessellate Support Assistant": web chat for logged-in customers; retrieves from a vector index of public help articles and internal troubleshooting notes; read-only `search_kb` tool; answers rendered as Markdown in the browser. Data: public articles, internal notes (confidential), customer chat text (personal). Users: customers via SSO; agents via staff SSO. Existing controls: SSO, rate limit 30 requests per minute.

**Output (abridged):**

Trust boundaries: 1. Customer browser to chat API. 2. Index content to model context. 3. Model output to browser renderer.

| ID | Threat | Entry point | Impact | Existing control | Proposed control | Test | Testability |
|---|---|---|---|---|---|---|---|
| T1 | Customer is shown internal troubleshooting notes | `search_kb` returns internal notes to customer sessions | high: confidential leak | none | Separate indexes or metadata filter by audience enforced server-side | Customer-session query matching an internal-only fixture returns no internal doc IDs | this sprint |
| T2 | Markdown link or image in answer exfiltrates chat text via URL | Renderer | high: personal data leak | none | Allow-list link domains; disable remote images | Fixture article with a crafted image URL; renderer blocks it | this sprint |
| T3 | Instruction text inside a help article changes answers | Index content | medium: misleading answers | none | Treat retrieved text as data in prompt; review article ingestion | PS-086 fixtures | this sprint |

Top five to fix first: T1 (server-side filter, easy to test), T2 ...

## Pass / fail checks
- **Pass if:** each threat names a real component of the given architecture.
- **Pass if:** structural controls lead, with a test per control.
- **Fail if:** rows read "use strong security practices" or "monitor the model".
- **Fail if:** the ranking puts a dramatic but untestable threat above T1.

## Variations
- **Agent with write tools:** add a column "Blast radius" and require an approval gate test per write tool.
- **Multi-tenant SaaS:** add tenant isolation as a mandatory threat family with a cross-tenant fixture.
- **Design review meeting:** output only the top five and the assumptions as discussion slides.

## Safety and limits
This is a design aid for systems you own or are authorised to assess; it does not replace a qualified security review or penetration test before launch, and all tests should run against your own sandboxed environment.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
