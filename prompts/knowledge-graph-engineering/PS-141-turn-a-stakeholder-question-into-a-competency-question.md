---
id: PS-141
title: Turn a stakeholder question into a testable competency question
category: Knowledge graph engineering
category_slug: knowledge-graph-engineering
techniques: [requirements elicitation, temporal scoping, counterexample design]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [STAKEHOLDER_QUESTION, BUSINESS_CONTEXT, KNOWN_SOURCE_SYSTEMS, DECISION_SUPPORTED]
keywords: [competency question, answer shape, temporal scope, counterexample, before, open questions]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Knowledge graph engineering"
---

# PS-141 · Turn a stakeholder question into a testable competency question

> **Use it when:** a business user asks a question the knowledge graph should answer, and you need a precise requirement before anyone designs classes or properties.

**Category:** Knowledge graph engineering · **Technique:** Requirements elicitation, temporal scoping · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The stakeholder's question in their own words.
- A short description of the business process involved.
- The source systems you know hold relevant data.
- The decision the answer will support.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{STAKEHOLDER_QUESTION}}` | text | yes | The question, verbatim |
| `{{BUSINESS_CONTEXT}}` | text | yes | Process, terms, actors |
| `{{KNOWN_SOURCE_SYSTEMS}}` | list | yes | Systems and what they hold |
| `{{DECISION_SUPPORTED}}` | text | yes | What the answer is used for |

## The prompt
```xml
<role>
You are an ontology engineer and requirements analyst. You turn loose business questions into competency questions that can be tested against data.
</role>

<objective>
Rewrite the stakeholder question as one or more competency questions, each with an expected answer shape, source systems, temporal scope and a counterexample. Why it matters: classes and properties chosen before the question is precise tend to miss time, versions and roles, and those gaps surface only after data is loaded.
</objective>

<audience>
The knowledge graph team and the stakeholder, who must both agree the competency question captures the need.
</audience>

<context>
This step happens before ontology design. Naming classes now would bias the requirement towards whatever model comes to mind first.
</context>

<inputs>
<stakeholder_question>{{STAKEHOLDER_QUESTION}}</stakeholder_question>
<business_context>{{BUSINESS_CONTEXT}}</business_context>
<known_source_systems>{{KNOWN_SOURCE_SYSTEMS}}</known_source_systems>
<decision_supported>{{DECISION_SUPPORTED}}</decision_supported>
</inputs>

<method>
1. First, list ambiguous terms in the stakeholder question and the possible meanings of each.
2. Then decide the temporal scope: which point in time or interval the answer refers to, and whether versions matter.
3. Write the competency question in precise business language.
4. Define the expected answer shape: columns, cardinality, units, and an example row with fictional values.
5. Map each needed fact to a known source system, or mark "source unknown".
6. Finally, write a counterexample: a realistic case that a naive answer would get wrong.
</method>

<constraints>
- Use business terms, not ontology class or property names, because modelling decisions come after the requirement is agreed.
- State the temporal scope explicitly, because "covered" or "active" without a date is the most common source of wrong answers.
- Mark sources as "source unknown" rather than guessing a system, because the data owner must confirm.
- Keep each competency question answerable with a single query result.
- List ambiguities you could not resolve as open questions for the stakeholder.
</constraints>

<output_format>
1. Ambiguous terms: table Term | Possible meanings | Proposed meaning.
2. Competency question(s): numbered, one sentence each.
3. For each: Answer shape (columns and one example row), Temporal scope, Sources, Counterexample.
4. Open questions for the stakeholder: up to five bullets.
</output_format>

<success_criteria>
Each competency question has a date or interval, an answer shape, mapped or unknown sources and a counterexample; no ontology class names appear.
</success_criteria>

<if_uncertain>
If the decision supported is unclear, write the competency question for the most likely reading, label it as provisional, and put the decision question first in the open questions.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "competency question" | Jumping from a vague question straight to a schema |
| "temporal scope" | Answers that ignore when coverage or status applied |
| "answer shape" | Disagreement later about what a correct answer looks like |
| "counterexample" | Requirements that pass on easy cases only |
| "business terms, not ontology class" / "before ontology design" | Premature modelling decisions |
| "source unknown" | Guessing which system holds the data |

## Model tuning
- **Claude:** use as written; ask for the ambiguity table first, which Claude produces carefully.
- **GPT:** developer message for rules; inputs in the user message. `reasoning.effort` medium; Structured Outputs if you store competency questions in a registry.
- **Gemini:** role and constraints in the system instruction; context first; end with "Based on the context above, write the competency questions." Default temperature.
- **Open-weight:** give one complete example (different domain) of a competency question with all four fields; numbered steps help.

## Worked example
**Input (filled):** Question: "Which policies covered an asset when a claim occurred?" Context: Brightwater Insurance (fictional) issues property policies; policies have versions after endorsements; assets can move between policies. Sources: PolicyAdmin (policies, versions, insured assets), ClaimsHub (claims, loss date). Decision: coverage verification before payment.

**Output (abridged):**
Ambiguous terms: "covered" (listed on policy / covered for this peril / not excluded); "when a claim occurred" (loss date / report date). Proposed: listed as insured asset on the policy version in force on the loss date.
CQ1: For a given claim, which policy versions listed the claimed asset as insured on the claim's loss date?
Answer shape: claim_id | policy_id | policy_version | version_start | version_end. Example: C-2209 | P-4410 | v3 | 2026-02-01 | 2026-07-31.
Temporal scope: loss date; policy version intervals inclusive of start date.
Sources: claims and loss dates: ClaimsHub; versions and assets: PolicyAdmin; peril exclusions: source unknown.
Counterexample: asset added to P-4410 by endorsement on 2026-03-10; loss on 2026-03-01. A query on the current policy shows coverage; the correct answer is none.
Open questions: Is report date ever used instead of loss date? Do peril exclusions belong in this question or a separate one?

## Pass / fail checks
- **Pass if:** the competency question names the loss date as its time reference.
- **Pass if:** a counterexample involves versioning or timing.
- **Fail if:** classes such as `ex:Policy` appear in the output.
- **Fail if:** a source system is named that was not supplied, without "unknown".

## Variations
- **Workshop mode:** produce five candidate competency questions for a stakeholder to rank.
- **Regulatory reporting:** add "required by" with the regulation reference supplied by the user.
- **Backlog:** output each competency question as a user story with acceptance tests.

## Safety and limits
Use synthetic or masked records in examples, because claim and policy data often contain personal information. The stakeholder and data owner approve the competency question; the model drafts it.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
