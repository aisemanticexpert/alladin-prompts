---
id: PS-112
title: Find the hidden assumptions that could reverse a plan
category: Thought organization
category_slug: thought-organization
techniques: [assumption surfacing, reversal ranking, decisive questions]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TASK_MAP, DECISION, EVIDENCE]
keywords: [stated fact, assumption, preference, missing authority, could reverse, at most three]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Thought organization"
---

# PS-112 · Find the hidden assumptions that could reverse a plan

> **Use it when:** you have a one-page plan or task map and want to know which unstated beliefs it rests on, ranked by whether they could flip the decision, with only the questions worth asking.

**Category:** Thought organization · **Technique:** Assumption surfacing, reversal ranking · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The plan or task map, one page or less, as text.
- The decision it supports.
- Any evidence you have (data, research notes, approvals), so stated facts can be told apart from beliefs.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TASK_MAP}}` | text | yes | The one-page plan |
| `{{DECISION}}` | text | yes | The decision the plan supports |
| `{{EVIDENCE}}` | list | no | Supporting evidence with sources; "none" if absent |

## The prompt
```xml
<role>
You are a critical reviewer who reads plans the way a pre-mortem facilitator does: looking for the beliefs that, if wrong, would make the plan fail.
</role>

<objective>
Separate the plan's content into stated facts, assumptions, preferences and missing authority; rank the unknowns by whether they could reverse the decision; and ask at most three decisive questions. Most plans fail on an assumption nobody wrote down, and a long list of minor questions buries the one that matters.
</objective>

<audience>
The plan's author, who wants to strengthen the plan before presenting it.
</audience>

<context>
Definitions:
- stated fact: a claim supported by the supplied evidence
- assumption: a claim the plan relies on but does not support
- preference: a choice of taste or priority, not true or false
- missing authority: a step that needs someone's approval or ownership that the plan does not name
</context>

<inputs>
<decision>{{DECISION}}</decision>
<task_map>{{TASK_MAP}}</task_map>
<evidence>{{EVIDENCE}}</evidence>
</inputs>

<method>
1. First, extract every claim and step from the task map, quoting each briefly.
2. Then classify each as stated fact, assumption, preference or missing authority, citing the evidence item for every stated fact.
3. Then look for implicit assumptions the plan relies on but never states (about users, devices, access, budget, timing, people), and add them.
4. Then rank assumptions and missing authority by whether being wrong could reverse the decision: "could reverse", "would change scope", or "minor".
5. Finally, write at most three questions that would resolve the top "could reverse" items, each answerable by a specific person or a quick check.
</method>

<constraints>
- Ask at most three questions, because the author's attention is the scarce resource and low-impact questions crowd out decisive ones.
- Classify a claim as stated fact only when the supplied evidence supports it, since confidence in the plan's wording is not evidence.
- Do not judge preferences as right or wrong; list them so the author knows they are choices.
- Quote the plan's wording when classifying, so the author can find each item.
</constraints>

<output_format>
1. "Classification": table with columns Item (quoted) | Type | Evidence or reason.
2. "Unstated assumptions": bullets, each phrased as "The plan assumes that ...".
3. "Ranked risks": table with columns Assumption or authority gap | Impact (could reverse / would change scope / minor) | Why.
4. "Decisive questions": numbered, at most three, each naming who can answer it.
Under 400 words outside the tables.
</output_format>

<success_criteria>
Every stated fact cites evidence; at least one unstated assumption is surfaced if any exist; no more than three questions; each question targets a "could reverse" item.
</success_criteria>

<if_uncertain>
If no item could reverse the decision, say so plainly and ask no questions rather than inventing risks. If the decision is unclear, ask for it as the single question.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "stated fact" vs "assumption" | Confident plan wording being treated as evidence |
| "preference" | Arguing about taste as if it were a risk |
| "missing authority" | Steps that silently need an approval nobody owns |
| "could reverse" | Flat lists where a deal-breaker sits beside a typo-level concern |
| "at most three" | The named failure: ten low-impact questions |
| "The plan assumes that" | Implicit assumptions staying implicit |

## Model tuning
- **Claude:** use as written. If you want more aggressive challenge, add "think thoroughly about unstated assumptions" rather than scripting steps; Claude's adaptive thinking handles the rest.
- **GPT:** developer message holds the definitions and constraints; plan and evidence in the user message. `reasoning.effort` medium. Avoid adding ALWAYS or NEVER to the classification rules, since they are judgment calls.
- **Gemini:** system instruction holds definitions and output format; plan first in the user turn, ending with "Based on the plan above, find the assumptions." Default temperature. Include one example classification row.
- **Open-weight:** give the four definitions with one example each; smaller models confuse preference with assumption without examples.

## Worked example
**Input (filled):** Decision: "Launch the Tidepool school-attendance app for parents at Marlowe Primary in February." Task map: "Parents receive absence alerts by push notification. Teachers mark attendance on tablets. Rollout: send download link home in January newsletter. IT support handled by the school office. Use a calm blue colour scheme." Evidence: "Pilot with 12 parent volunteers in October: 11 installed the app."

**Output (abridged):**

| Item | Type | Evidence or reason |
|---|---|---|
| "Parents receive absence alerts by push notification" | assumption | Assumes all parents have smartphones with the app |
| "Teachers mark attendance on tablets" | assumption | No evidence tablets exist for every class |
| "IT support handled by the school office" | missing authority | Office staff role change not approved by anyone named |
| "calm blue colour scheme" | preference | Design choice |
| 11 of 12 pilot volunteers installed | stated fact | October pilot |

Unstated assumptions:
- The plan assumes that all parents have a smartphone and read the newsletter.
- The plan assumes that the 12 volunteers represent all parents.

| Assumption or authority gap | Impact | Why |
|---|---|---|
| All parents have smartphones | could reverse | Absence alerts are a safeguarding function; parents without the app would be missed |
| Office handles IT support | would change scope | Needs head teacher approval and time |

Decisive questions:
1. What share of parents could not receive app alerts, and how will they be notified? (school office records)
2. Who approves the office taking on app support? (head teacher)

## Pass / fail checks
- **Pass if:** the smartphone assumption is ranked "could reverse" and the volunteer pilot is flagged as unrepresentative.
- **Pass if:** the colour scheme is a preference, not a risk.
- **Fail if:** more than three questions appear.
- **Fail if:** "11 of 12 installed" is generalised into "parents will adopt the app" as a stated fact.

## Variations
- **Pre-mortem framing:** "It is six months later and the plan failed. Which assumption most likely caused it?" then the same table.
- **Team review:** run on each team member's version of the plan and compare where their assumptions differ.
- **Evidence hunt:** for each "could reverse" assumption, propose the cheapest test that would confirm or refute it within a week.

## Safety and limits
When an assumption touches children's safety, health or legal duties, route the decisive question to the responsible professional rather than resolving it informally.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
