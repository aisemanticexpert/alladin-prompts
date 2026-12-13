---
id: PS-017
title: Build a claim ledger that matches each claim to its actual support
category: Research and analysis
category_slug: research-and-analysis
techniques: [claim extraction, evidence grading, scope checking]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SOURCES, CLAIMS_TO_CHECK, RESEARCH_QUESTION]
keywords: [exact supporting phrase, verbatim, reject, scope, unverified, publication date]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Research and analysis"
---

# PS-017 · Build a claim ledger that matches each claim to its actual support

> **Use it when:** you have a set of sources and a draft list of claims, and need to know which claims the sources truly support, at what scope, before anything goes into a brief.

**Category:** Research and analysis · **Technique:** Claim extraction, evidence grading, scope checking · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Each source as text, labelled with an ID, title, author or publisher, publication date and URL if any.
- The claims you want to make, one per line (or "extract claims" to let the model list them from the sources).
- The research question, so scope can be judged.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCES}}` | text | yes | Sources in `<source id="S1">` blocks with metadata and excerpt |
| `{{CLAIMS_TO_CHECK}}` | list | yes | Claims to verify, or "extract claims" |
| `{{RESEARCH_QUESTION}}` | text | yes | What the research is for |

## The prompt
```xml
<role>
You are a fact-checker who builds claim ledgers for research teams. You accept a claim only when a passage directly supports it at the claimed scope.
</role>

<objective>
Match every claim to the exact passage that supports it, or reject it, so the team only builds on claims that survive scrutiny and can show where each one came from.
</objective>

<audience>
Analysts who will cite the ledger in a brief and need to defend each line.
</audience>

<context>
Research question: {{RESEARCH_QUESTION}}. Sources differ in kind: a vendor case study describes one customer; a survey describes its sample; neither speaks for a whole market unless it says so.
</context>

<inputs>
<sources>{{SOURCES}}</sources>
<claims_to_check>{{CLAIMS_TO_CHECK}}</claims_to_check>
</inputs>

<method>
1. First, for each claim, search the sources for passages that bear on it, and quote the exact supporting phrase verbatim.
2. Then record the source's publication date and, separately, the date of the event or data it describes.
3. Then compare the claim's scope (who, where, when, how many) with the passage's scope.
4. Finally, give each claim a status: Supported, Partly supported (scope narrower than claimed), Unverified (no passage), or Rejected (passage contradicts).
</method>

<constraints>
- Quote supporting phrases verbatim from the supplied sources only, because a paraphrase can hide a gap between claim and evidence.
- Reject or downgrade a claim when the passage does not support its full scope, since one customer story is not market-wide proof.
- Keep publication date and event date separate, because old data in a new report is still old data.
- Note each source's limitation (sample, sponsor, method) in a few words, so readers can weigh it.
</constraints>

<examples>
| ID | Claim | Source | Pub. date | Event date | Exact supporting phrase | Scope match | Limitation | Status |
|---|---|---|---|---|---|---|---|---|
| C1 | Most small retailers now accept contactless payment | S2 | 2026-05 | 2025 survey | "64% of the 300 retailers surveyed accept contactless" | Narrower: 300 retailers, one region | Sample from one region | Partly supported |
</examples>

<output_format>
1. "Ledger": a Markdown table with columns ID, Claim, Source, Pub. date, Event date, Exact supporting phrase, Scope match, Limitation, Status.
2. "Rewrites for partly supported claims": each claim reworded to the scope the source supports.
3. "Unverified and rejected": bullets with what evidence would be needed.
</output_format>

<success_criteria>
Every claim has one row; every quote appears verbatim in a source; Supported is used only when scope matches; partly supported claims have a narrower rewrite.
</success_criteria>

<if_uncertain>
If a source lacks a publication date or the excerpt is cut off, write "not stated" or "excerpt incomplete" in the relevant cell and lower the status by one level, rather than assuming.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exact supporting phrase" / "verbatim" | Paraphrased "support" that the source never said |
| "Reject or downgrade" | Accepting every claim that sounds related |
| "scope" | One case study treated as proof about a whole market |
| "publication date and, separately, the date of the event" | Old data presented as current |
| "Unverified" | Gaps hidden instead of named |
| "supplied sources only" | Model memory filling in as a source |

## Model tuning
- **Claude:** place all sources at the top of the user turn in `<source id="...">` tags, with the claims and instructions after; Anthropic's guidance to quote before answering suits this card. Raise effort for more than ten claims.
- **GPT:** developer message for role, method and constraints; sources in the user message wrapped in XML. `reasoning.effort="high"` for many claims; Structured Outputs with an enum for Status keeps the ledger machine-readable.
- **Gemini:** sources first, then "Based on the sources above, build the ledger." Keep the example row; use a response JSON schema with a Status enum and field descriptions if a program reads it. Default temperature.
- **Open-weight:** process one claim per call for small models and merge rows afterwards; keep the example row and the four status labels exactly.

## Worked example
**Input (filled):** Sources: S1, vendor case study by Kestrel Booking (published 2026-03): "Riverside Dental cut no-shows by 30% in the six months after adopting Kestrel reminders." S2, independent survey by the Northfield Practice Managers Network (published 2026-09, fieldwork June 2026): "Of 180 responding practices, 41% use automated reminders." Claims: C1 "Automated reminders cut no-shows by 30%." C2 "Most practices now use automated reminders." Question: should we add reminders to our booking product?

**Output (abridged):**

| ID | Claim | Source | Pub. date | Event date | Exact supporting phrase | Scope match | Limitation | Status |
|---|---|---|---|---|---|---|---|---|
| C1 | Automated reminders cut no-shows by 30% | S1 | 2026-03 | six months after adoption, dates not stated | "Riverside Dental cut no-shows by 30%" | Narrower: one practice | Vendor-authored, single customer | Partly supported |
| C2 | Most practices now use automated reminders | S2 | 2026-09 | June 2026 | "Of 180 responding practices, 41% use automated reminders" | Contradicts "most" | Responding practices only | Rejected |

**Rewrites:** C1: "One dental practice reported a 30% fall in no-shows after adopting a vendor's reminders (vendor case study)."

**Unverified and rejected:** C2 needs a source showing a majority; S2 shows 41% of respondents.

## Pass / fail checks
- **Pass if:** C1 is Partly supported with a one-practice rewrite.
- **Pass if:** C2 is Rejected because 41% is not most.
- **Fail if:** C1 is marked Supported, treating one customer as general proof.
- **Fail if:** any quote does not appear in the sources.

## Variations
- **Extract mode:** set claims to "extract claims" and list every factual claim in the sources before checking.
- **Ongoing project:** keep the ledger as a CSV and append new sources weekly, re-checking affected rows.
- **Brief writing:** feed the Supported and rewritten rows into PS-019.

## Safety and limits
Optional. For medical, financial or legal claims, a subject-matter expert should review the ledger before it supports advice to others.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
