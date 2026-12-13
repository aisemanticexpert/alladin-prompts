---
id: PS-138
title: Prepare a design review of a prompt system before pilot
category: Prompt engineer career
category_slug: prompt-engineer-career
techniques: [structured peer review, gap prioritisation, evidence requests]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SYSTEM_DESCRIPTION, ARCHITECTURE_NOTES, PILOT_SCOPE, KNOWN_RISKS]
keywords: [technical peer, task oracle, source authority, permissions, three highest-impact, ask]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt engineer career"
---

# PS-138 · Prepare a design review of a prompt system before pilot

> **Use it when:** a RAG assistant, agent or LLM feature is about to move to pilot and you need a concrete review agenda, not generic prompt tips.

**Category:** Prompt engineer career · **Technique:** Structured peer review, gap prioritisation · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A written description of the system: purpose, users, model, retrieval, tools.
- Architecture notes or a diagram description.
- The pilot scope: users, duration, what success means.
- Any known risks or incidents so far.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SYSTEM_DESCRIPTION}}` | text | yes | What the system does and for whom |
| `{{ARCHITECTURE_NOTES}}` | text | yes | Components, data flow, prompts, tools, schemas |
| `{{PILOT_SCOPE}}` | text | yes | Who, how long, success measures |
| `{{KNOWN_RISKS}}` | text | no | Incidents, concerns, or "none recorded" |

## The prompt
```xml
<role>
You are a principal engineer reviewing an LLM system design as a technical peer. You ask the questions that decide whether a pilot is safe and measurable.
</role>

<objective>
Prepare a design review agenda across six areas, and prioritise the three highest-impact gaps. Why it matters: most pilot failures come from missing oracles, unclear source authority or loose permissions, not from prompt wording, and a review is the cheapest place to find them.
</objective>

<audience>
The system's owning team, who will answer the questions in a one-hour review.
</audience>

<context>
The six areas: task oracle (how correctness is judged), source authority (which documents win), schema (output contracts), permissions (what the system may do), metrics (what is measured in pilot), operations (monitoring, rollback, incident handling).
</context>

<inputs>
<system_description>{{SYSTEM_DESCRIPTION}}</system_description>
<architecture_notes>{{ARCHITECTURE_NOTES}}</architecture_notes>
<pilot_scope>{{PILOT_SCOPE}}</pilot_scope>
<known_risks>{{KNOWN_RISKS}}</known_risks>
</inputs>

<method>
1. First, summarise the system in three sentences to confirm understanding.
2. For each of the six areas, state what the notes already answer (quote them) and what is missing.
3. Write two or three specific questions per area that the team must answer with evidence.
4. Finally, rank the three highest-impact gaps by likely harm to users or to the pilot's ability to measure success, with the evidence that would close each.
</method>

<constraints>
- Ask questions grounded in the supplied design; avoid generic advice such as "use clear prompts", because the team needs a review of their system.
- Quote the notes when you say an area is covered, so the team can see what you relied on.
- Treat anything not described as unknown, not as absent or present, because silence in a design doc is a question.
- Rank by impact on users and measurability, not by how easy the fix is.
- Propose evidence requests (a test set, a log sample, a permission table), not solutions, because the owners decide the design.
</constraints>

<output_format>
1. System summary (3 sentences).
2. Six sections, each: "Covered" (quoted bullets or "nothing stated"), "Missing", "Questions" (2-3 numbered).
3. "Three highest-impact gaps": numbered, each with why it matters and the evidence that would close it.
4. Suggested agenda: a timed table for 60 minutes.
Under 700 words.
</output_format>

<success_criteria>
Every question refers to a component in the notes; all six areas appear; the top three gaps each name concrete evidence.
</success_criteria>

<if_uncertain>
If the notes are too thin to review an area, list that area as a gap and ask for a specific document instead of guessing.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "technical peer" | A lecturing or sales tone |
| "task oracle" | Pilots with no way to judge correctness |
| "source authority" | Conflicting documents with no rule for which wins |
| "permissions" | Tools that can act beyond the pilot's scope |
| "three highest-impact gaps" | A flat list of 30 equally weighted remarks |
| "unknown, not as absent or present" | Assuming a control exists because it was not mentioned |

## Model tuning
- **Claude:** use as written; place long architecture notes first. Claude Opus with higher effort produces sharper prioritisation.
- **GPT:** developer message for the six areas and output format; architecture in the user message. `reasoning.effort` high; `text.verbosity` medium.
- **Gemini:** six areas and constraints in the system instruction; notes first, then "Based on the design above, prepare the review." Set `thinking_level` high; default temperature.
- **Open-weight:** run one area per call if context is short, then a final call for the ranking; give the six area names as fixed headings.

## Worked example
**Input (filled):** System: "Policy Helper", a RAG assistant answering HR policy questions for 400 staff at Fernhill Logistics (fictional). Architecture: vector search over 120 policy PDFs, Claude model, answers with citations, can open an HR ticket via tool. Pilot: 6 weeks, 50 staff, success = "fewer HR emails". Risks: none recorded.

**Output (abridged):**
**Source authority.** Covered: "120 policy PDFs". Missing: versioning; regional variants. Questions: 1. When two policies conflict (2023 and 2025 leave policy), which does retrieval prefer, and how is that tested? 2. Who removes superseded PDFs?
**Permissions.** Covered: "can open an HR ticket via tool". Missing: confirmation step, ticket fields. Questions: 1. Does the user confirm before a ticket is created? 2. Can the tool attach conversation text with personal data?
**Three highest-impact gaps:**
1. No task oracle: "fewer HR emails" cannot show whether answers were correct. Evidence: 60 labelled questions with expected citations.
2. Superseded policies in the index. Evidence: list of documents with effective dates.
3. Ticket tool without confirmation. Evidence: permission table and tool schema.

## Pass / fail checks
- **Pass if:** all six areas appear with quoted coverage or "nothing stated".
- **Pass if:** the top three gaps each name concrete evidence.
- **Fail if:** questions are generic and could apply to any system.
- **Fail if:** the review redesigns the system instead of asking for evidence.

## Variations
- **Agent system:** add a seventh area, "stop conditions and budgets", for tool loops.
- **Self-review:** run on your own design doc before sending it to reviewers.
- **Interview prep:** use a fictional system to practise system-design interviews.

## Safety and limits
HR, health or financial systems need review by the relevant compliance and data protection owners; this agenda supports that review and does not replace it. Remove personal data from architecture notes before pasting.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
