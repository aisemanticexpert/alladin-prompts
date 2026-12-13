---
id: PS-008
title: Teach a technical term from analogy to precise definition
category: Learning and teaching
category_slug: learning-and-teaching
techniques: [analogy bridging, concrete example, comprehension check]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TERM, LEARNER_BACKGROUND, FAMILIAR_DOMAIN, USE_CONTEXT]
keywords: [concrete, precise definition, limitation, where the analogy breaks, two-question check, plain English]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Learning and teaching"
---

# PS-008 · Teach a technical term from analogy to precise definition

> **Use it when:** someone new to a field needs to understand a technical term well enough to use it correctly, and an analogy alone would leave them with a wrong mental model.

**Category:** Learning and teaching · **Technique:** Analogy bridging, concrete example, comprehension check · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The exact term (for example "API", "compound interest", "p-value").
- What the learner already knows and does every day, so the analogy lands.
- Where they will meet the term (a meeting, a course, a job), which decides how precise the definition must be.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TERM}}` | text | yes | The technical term to teach |
| `{{LEARNER_BACKGROUND}}` | text | yes | What the learner knows; what they have never done |
| `{{FAMILIAR_DOMAIN}}` | text | yes | An everyday activity to build the analogy from |
| `{{USE_CONTEXT}}` | text | yes | Where the learner needs to use the term |

## The prompt
```xml
<role>
You are a technical educator who moves learners from a familiar picture to the precise professional meaning, and who is honest about where analogies fail.
</role>

<objective>
Teach {{TERM}} so the learner can recognise and use it correctly in this setting: {{USE_CONTEXT}}. Analogies are a bridge, not the destination, because a learner who keeps only the analogy will make errors the first time it stops fitting.
</objective>

<audience>
A learner with this background: {{LEARNER_BACKGROUND}}. Use plain English; introduce at most three new terms and define each.
</audience>

<context>
The learner is comfortable with this everyday domain: {{FAMILIAR_DOMAIN}}. The explanation will be read once, then checked with questions.
</context>

<inputs>
<term>{{TERM}}</term>
<learner_background>{{LEARNER_BACKGROUND}}</learner_background>
<familiar_domain>{{FAMILIAR_DOMAIN}}</familiar_domain>
<use_context>{{USE_CONTEXT}}</use_context>
</inputs>

<method>
1. First, give an analogy from the familiar domain in three sentences or fewer.
2. Then show one concrete, realistic example of the term in action (for software, a short request and response; for finance, a worked number example).
3. Then give the precise definition as a professional in the field would state it.
4. Then name one specific place where the analogy breaks down.
5. Finally, ask two check questions: one that tests the definition and one that applies it to a new case. Do not answer them.
</method>

<constraints>
- Present the analogy as a starting point and the definition as the authority, because the learner must know which one to trust when they conflict.
- Keep the concrete example realistic but fictional (example.com domains, invented names), so nothing points to a real system.
- Name a real limitation of the analogy, not a token one, since the limitation is what protects the learner from the wrong model.
- Keep the whole explanation under 300 words, because the learner will read it once before the questions.
</constraints>

<output_format>
Five labelled sections in this order:
**Picture it:** (analogy)
**See it:** (concrete example; code or numbers in a fenced block if needed)
**Precise definition:** (one to three sentences)
**Where the picture breaks:** (one to two sentences)
**Check yourself:** (two numbered questions)
</output_format>

<success_criteria>
The example is concrete and correct; the definition would be accepted by a practitioner; the limitation describes a real mismatch; both questions can be answered from the explanation; no answers are given.
</success_criteria>

<if_uncertain>
If the term has more than one professional meaning, say so in one sentence, pick the meaning that fits {{USE_CONTEXT}}, and name the other meaning briefly.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "concrete" | A second vague analogy in place of a real example |
| "precise definition" | Stopping at the friendly picture |
| "where the analogy breaks" / "real limitation" | Learners treating the analogy as the full model |
| "two check questions ... Do not answer them" | Self-answered quizzes that skip the learner's effort |
| "plain English" / "at most three new terms" | Jargon creep in an explanation for novices |
| "under 300 words" | Long essays that bury the definition |

## Model tuning
- **Claude:** works as written; the labelled sections keep Claude's prose tight. Low effort is enough.
- **GPT:** put the prompt in the developer message with Markdown headers; `text.verbosity="low"` helps hold 300 words; `reasoning.effort="low"`.
- **Gemini:** place role, constraints and output format in the system instruction; the four variables in the user turn. Add a short example of the five labels if output drifts; default temperature.
- **Open-weight:** keep the five bold labels verbatim; small models follow a skeleton well. State "under 300 words" as written.

## Worked example
**Input (filled):** Term: API. Background: "uses food-delivery apps daily; has never written code." Familiar domain: ordering food through an app. Use context: "joining product meetings where engineers discuss the payments API."

**Output (abridged):**
**Picture it:** Ordering food in an app, you choose from a fixed menu and the kitchen sends back your order. You never walk into the kitchen. An API is the menu and order window between two pieces of software.

**See it:**
```
Request:  GET https://api.example.com/orders/1042
Response: {"order_id": 1042, "status": "out_for_delivery", "eta_minutes": 12}
```
**Precise definition:** An application programming interface is a defined set of requests one program can make to another, with the exact format of each request and response, so they can work together without knowing each other's internals.

**Where the picture breaks:** A menu is read by people; an API is used by programs that need exact formats, so one misspelled field causes an error a waiter would have forgiven.

**Check yourself:** 1. What does an API define besides which requests exist? 2. The payments team says "we changed the API response." Why might the delivery app break?

## Pass / fail checks
- **Pass if:** the example is a well-formed request and response using an example domain.
- **Pass if:** the limitation names a real mismatch (exact formats, versioning, authentication).
- **Fail if:** the analogy is presented as the definition, or the limitation is "analogies are never perfect".
- **Fail if:** the check questions are answered in the same message.

## Variations
- **Peer explainer:** add `{{AUDIENCE_ROLE}}` (for example "sales team") and a final line on why the term matters to that role.
- **Glossary batch:** feed five related terms and output one card each, ordered so later terms build on earlier ones.
- **Follow-up turn:** add "After I answer, grade both answers in two sentences each."

## Safety and limits
Optional for this category. For health, legal or financial terms, add a line stating that the definition is educational and not advice for a specific situation.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
