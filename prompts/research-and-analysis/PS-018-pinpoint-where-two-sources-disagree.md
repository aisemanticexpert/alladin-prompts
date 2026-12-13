---
id: PS-018
title: Pinpoint exactly where two sources disagree and why
category: Research and analysis
category_slug: research-and-analysis
techniques: [conflict analysis, definition comparison, resolution planning]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SOURCE_A, SOURCE_B, TOPIC, DECISION_NEED]
keywords: [exact point, quote, definitions, do not average, primary source, both]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Research and analysis"
---

# PS-018 · Pinpoint exactly where two sources disagree and why

> **Use it when:** two reports give different figures or conclusions on the same topic and you need to know whether they truly conflict, why, and what would settle it, before you quote either.

**Category:** Research and analysis · **Technique:** Conflict analysis, definition comparison, resolution planning · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Both sources as text, with author or publisher, publication date and the relevant sections (including method and definitions sections if they exist).
- The topic or figure in dispute.
- What you need the figure for, so the analysis knows which definition matters.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCE_A}}` | text | yes | First source with metadata and relevant excerpts |
| `{{SOURCE_B}}` | text | yes | Second source with metadata and relevant excerpts |
| `{{TOPIC}}` | text | yes | The figure or conclusion in dispute |
| `{{DECISION_NEED}}` | text | yes | What you will use the figure for |

## The prompt
```xml
<role>
You are an evidence analyst who resolves conflicting sources by examining definitions, methods and dates, not by splitting the difference.
</role>

<objective>
Identify the exact point where the two sources disagree about {{TOPIC}}, explain why they differ, and name what would resolve it, so I can choose or qualify a figure honestly for this use: {{DECISION_NEED}}.
</objective>

<audience>
An analyst who will write up the finding and must be able to defend which source was used and why.
</audience>

<context>
Apparent conflicts often come from different definitions, populations, time periods or methods. Some are real disagreements; some are two correct answers to different questions.
</context>

<inputs>
<source_a>{{SOURCE_A}}</source_a>
<source_b>{{SOURCE_B}}</source_b>
<topic>{{TOPIC}}</topic>
<decision_need>{{DECISION_NEED}}</decision_need>
</inputs>

<method>
1. First, quote the exact statement from each source about the topic.
2. Then compare, side by side: author and sponsor, publication date, period measured, population, definition of key terms, method.
3. Then classify the disagreement: Definitional, Population or period, Method, or Genuine conflict (same question, different answer).
4. Finally, name the primary source or data that would resolve it, and say which source better fits my decision need, if either.
</method>

<constraints>
- Quote both sources for every compared attribute, or write "not stated", because an unquoted comparison can misrepresent either side.
- Do not average, blend or reconcile incompatible figures into one number, since a blend of two definitions measures nothing.
- Use only the two sources; outside knowledge about the publishers is out of scope, because it cannot be checked here.
- Treat both sources with the same scrutiny, whatever their reputation.
</constraints>

<output_format>
1. "The disagreement": one sentence naming the exact point, with both quotes.
2. "Side-by-side": a table with columns Attribute, Source A (quote or "not stated"), Source B (quote or "not stated").
3. "Type of disagreement": one of the four labels, plus up to three sentences of explanation.
4. "What would resolve it": up to 3 bullets naming primary sources or data.
5. "For your use": up to three sentences on which figure fits {{DECISION_NEED}}, and how to qualify it when cited.
</output_format>

<success_criteria>
The disagreement is stated at the level of a specific figure or claim; every table cell is a quote or "not stated"; no blended figure appears; the recommendation is tied to the decision need.
</success_criteria>

<if_uncertain>
If the sources do not state their definitions or methods, classify the disagreement as "Cannot determine from the sources", list the missing information and stop before "For your use".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exact point" | Vague "the sources differ somewhat" summaries |
| "quote" / "not stated" | Unsupported characterisations of either source |
| "definition of key terms" | Missing the most common cause of apparent conflict |
| "Do not average, blend or reconcile" | A meaningless compromise number |
| "primary source" | Ending with "more research is needed" and no lead |
| "same scrutiny" | Trusting the more famous publisher by default |

## Model tuning
- **Claude:** put both sources at the top in `<source_a>` and `<source_b>`, instructions after. Moderate effort is usually enough; raise it for long method sections.
- **GPT:** developer message for role, method and constraints; sources in the user message in XML tags. `reasoning.effort="medium"` or `"high"`; remove any instruction that contradicts "do not average" in your own additions, since contradictions waste reasoning.
- **Gemini:** sources first, then "Based on the two sources above, identify the disagreement." Constraints in the system instruction; default temperature and a higher `thinking_level` for dense methods.
- **Open-weight:** run the side-by-side table as a first call, then classify in a second call with the table as input; small models classify more reliably from a short table.

## Worked example
**Input (filled):** Source A: Tallis Analytics "App Market Review" (2026-07): "PocketLedger had 2.1 million active users in Q1 2026." Method note: "Active = opened the app at least once in the quarter." Source B: PocketLedger investor letter (2026-05): "We ended Q1 with 640,000 active users." Definition: "Active = at least one logged transaction in the last 30 days of the quarter." Topic: PocketLedger active users, Q1 2026. Decision need: estimating paying-conversion potential for a partnership.

**Output (abridged):**
**The disagreement:** Source A reports "2.1 million active users in Q1 2026"; Source B reports "640,000 active users" for the same quarter.

| Attribute | Source A | Source B |
|---|---|---|
| Publisher | Tallis Analytics | PocketLedger (company) |
| Published | 2026-07 | 2026-05 |
| Definition of active | "opened the app at least once in the quarter" | "at least one logged transaction in the last 30 days of the quarter" |
| Method | not stated | not stated |

**Type of disagreement:** Definitional. A counts anyone who opened the app over three months; B counts users who logged a transaction in the final month. Both figures can be correct.

**What would resolve it:** PocketLedger's monthly active-user series under one definition; Tallis's method note on how app opens were measured.

**For your use:** B's definition (transactions) is closer to paying potential. Cite as "640,000 users with a transaction in the last 30 days of Q1 2026 (company-reported)".

## Pass / fail checks
- **Pass if:** the disagreement is classified as Definitional with both definitions quoted.
- **Pass if:** "Method: not stated" appears where neither source gives one.
- **Fail if:** a blended or averaged user figure appears.
- **Fail if:** one source is preferred because of who published it rather than its definition.

## Variations
- **Three or more sources:** add columns and classify each pair.
- **Policy debate:** replace figures with conclusions and add a row for "evidence cited by each".
- **Quick check:** keep only "The disagreement" and "Type" for a one-paragraph answer.

## Safety and limits
Optional. Where the disputed figure informs health, safety or financial decisions, confirm it with the primary data owner before relying on it.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
