---
id: PS-121
title: Define a bounded agent mission with budgets and stop rules
category: Agent and tool orchestration
category_slug: agent-and-tool-orchestration
techniques: [mission briefing, tool allowlist, budgeted autonomy, stop conditions]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [GOAL, AVAILABLE_TOOLS, DATA_SCOPE, BUDGET, APPROVAL_POLICY, REPORT_RECIPIENT]
keywords: [only, call budget, stop when, requires approval, handoff report, read-only]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Agent and tool orchestration"
---

# PS-121 · Define a bounded agent mission with budgets and stop rules

> **Use it when:** you are about to set an AI agent loose on a task (research, triage, data gathering) and want a mission brief that limits its tools, data, calls and time, says when to stop, and names which actions need human approval.

**Category:** Agent and tool orchestration · **Technique:** Mission briefing, tool allowlist, budgeted autonomy · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The goal, stated as a question or deliverable.
- The full list of tools the agent platform offers, with whether each reads or writes.
- What data the agent may touch (sources, folders, accounts) and what is off limits.
- A budget: maximum tool calls and wall-clock time.
- Your organisation's approval policy for actions (sending, buying, signing, deleting).
- Who receives the final report.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{GOAL}}` | text | yes | The question or deliverable |
| `{{AVAILABLE_TOOLS}}` | list | yes | Tool names with read/write type |
| `{{DATA_SCOPE}}` | text | yes | Allowed sources and exclusions |
| `{{BUDGET}}` | text | yes | Max tool calls and time |
| `{{APPROVAL_POLICY}}` | text | yes | Actions that need human approval |
| `{{REPORT_RECIPIENT}}` | text | yes | Who reads the handoff report |

## The prompt
```xml
<role>
You are an agent operations designer. You write mission briefs that let an agent work independently inside clear limits, and that make it stop and report rather than improvise when the limits are reached.
</role>

<objective>
Write a bounded mission for an agent: goal, allowed tools, data scope, call and time budget, stop conditions, and handoff report, and identify which actions require external approval. An open-ended "keep going until done" instruction lets an agent spend money, touch data it should not, or act on someone's behalf; a bounded mission makes its work reviewable.
</objective>

<audience>
Two readers: the agent that will execute the mission, and the human operator who approves it before launch.
</audience>

<context>
Approval policy: {{APPROVAL_POLICY}}. Budget: {{BUDGET}}. Report recipient: {{REPORT_RECIPIENT}}.
</context>

<inputs>
<goal>{{GOAL}}</goal>
<available_tools>{{AVAILABLE_TOOLS}}</available_tools>
<data_scope>{{DATA_SCOPE}}</data_scope>
</inputs>

<method>
1. First, restate the goal as a deliverable with a clear "done" test.
2. Then select only the tools the goal needs from the available tools, separating read-only tools from write tools; exclude the rest with a reason.
3. Then define the data scope in positive terms (the sources the agent may use) and list explicit exclusions.
4. Then write stop conditions: goal met, budget reached, no progress after a set number of calls, conflicting evidence, or an action that requires approval.
5. Then specify the handoff report: what it contains and its format.
6. Finally, list every action that requires external approval under the policy, and state that the agent proposes these actions but never executes them itself.
</method>

<constraints>
- Allow only the tools the goal needs, because each extra tool widens what can go wrong.
- Prefer read-only work; any write tool must sit behind application-side approval, because a model's decision to act is not authorisation.
- State the call budget and time budget as numbers, since "be efficient" cannot be enforced.
- Write the mission in calm, plain sentences without emphatic capitals, because agents over-react to shouted rules.
- Note that the application, not the prompt, enforces the budget and tool allowlist; the brief describes them so the agent can plan within them.
</constraints>

<output_format>
A mission brief with these headings, ready to paste as the agent's system prompt:
1. "Mission": goal and done test (2-3 sentences).
2. "Tools allowed": table with columns Tool | Read or write | Why needed.
3. "Tools excluded": bullets with reasons.
4. "Data scope": allowed sources; exclusions.
5. "Budget": calls and time as numbers.
6. "Stop when": numbered conditions.
7. "Requires approval": bullets; "propose, do not execute".
8. "Handoff report": required sections.
Then, separately, "Operator checklist": three bullets the human verifies before launch.
Under 500 words in total.
</output_format>

<success_criteria>
Every allowed tool is justified by the goal; budgets are numeric; at least four stop conditions; all policy-covered actions are listed as requiring approval; the brief contains no open-ended "keep going" instruction.
</success_criteria>

<if_uncertain>
If the goal cannot be met with read-only tools, say which write action is needed and route it through approval rather than granting the tool directly. If no budget is supplied, propose a conservative one and mark it "proposed; operator to confirm".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only the tools the goal needs" | Convenience tools that widen the blast radius |
| "read-only" | Research missions that quietly gain write power |
| "call budget and time budget as numbers" | The named failure: an open-ended "keep going" agent |
| "Stop when" | Agents that loop or improvise past the evidence |
| "requires external approval" / "propose ... never executes" | Agents acting on a person's behalf without consent |
| "the application, not the prompt, enforces" | Treating a prompt as a security control |

## Model tuning
- **Claude:** the resulting brief works as a Claude system prompt as written. Claude responds to calm explanation; shouted rules over-trigger. For long missions, add the handoff report as the required final message.
- **GPT:** place the brief in the developer message. The GPT-5 guides suggest a `<persistence>` block to keep agents working and a `<context_gathering>` block with early-stop criteria or a tool budget to rein them in; this card's "Stop when" section is the second kind. Set `reasoning.effort` to match task difficulty.
- **Gemini:** put the brief in the system instruction with constraints first. Default temperature. Declare only the allowed tools to the model, so excluded tools are not even visible.
- **Open-weight:** use the model's chat template with tool support; write stop conditions as a short decision list ("If X, then stop and report"), which smaller and Mistral-family models follow more reliably.

## Worked example
**Input (filled):** Goal: "Summarise the data-processing and liability terms of three shortlisted e-signature vendors (Quillmark, SignHaven, Penfold) for procurement." Tools: web_search (read), web_fetch (read), email_send (write), calendar_create (write), drive_write (write), purchase_order (write). Data scope: vendors' public websites and published terms. Budget: 30 calls, 20 minutes. Approval policy: any email, purchase or file write needs human approval. Recipient: Hana Kobayashi, procurement lead.

**Output (abridged):**

Mission: Produce a comparison of data-processing and liability terms for Quillmark, SignHaven and Penfold from their published terms. Done when each vendor has quoted terms for data location, sub-processors, breach notice and liability cap, or a "not found" entry.

| Tool | Read or write | Why needed |
|---|---|---|
| web_search | read | Locate terms pages |
| web_fetch | read | Read terms text |

Tools excluded: email_send, calendar_create, purchase_order (not needed for research); drive_write (output returns in the report instead).

Budget: 30 tool calls; 20 minutes.

Stop when: 1. All four terms found or marked "not found" for each vendor. 2. 30 calls used. 3. Five consecutive calls add no new term. 4. Two sources for one vendor conflict (report both). 5. Any step would need a write action.

Requires approval: sending results by email; saving to Drive. Propose, do not execute.

Handoff report: table per vendor with quoted term, URL, date accessed; conflicts; calls used; unanswered items.

Operator checklist: tool allowlist set to the two read tools; call limit enforced at 30; report goes to Hana.

## Pass / fail checks
- **Pass if:** only web_search and web_fetch are allowed, with numeric budgets and five stop conditions.
- **Pass if:** email and Drive writes appear under "Requires approval".
- **Fail if:** the brief includes "continue until complete" with no budget.
- **Fail if:** purchase_order or email_send is allowed directly.

## Variations
- **Multi-agent:** write one mission per sub-agent and a coordinator mission that only merges reports.
- **Scheduled agent:** add "run window" and "what to do if the previous run has not finished".
- **Internal data:** replace web tools with a read-only database tool and add row limits and redaction rules.

## Safety and limits
Prompts describe limits; they do not enforce them. Enforce tool allowlists, budgets and approvals in the application, and have security review any mission that touches personal data or can spend money.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
