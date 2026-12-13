---
id: PS-107
title: Repair an answer by checking each claim against its sources
category: Prompt diagnosis and repair
category_slug: prompt-diagnosis-and-repair
techniques: [claim-level verification, source versioning, retrieval request]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [ANSWER, SOURCE_PACKET, QUESTION, CURRENT_DATE]
keywords: [supported, unsupported, contradicted, quote, do not invent a citation, request retrieval]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt diagnosis and repair"
---

# PS-107 · Repair an answer by checking each claim against its sources

> **Use it when:** a grounded assistant gave an answer that cites the wrong or outdated source, and you need to know which claims are backed, which are not, and whether the fix is better retrieval rather than a stricter prompt.

**Category:** Prompt diagnosis and repair · **Technique:** Claim-level verification, source versioning · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The answer under review, verbatim, including any citations it gave.
- The source packet the assistant had: each document with an ID, title, version or effective date.
- The user question that produced the answer.
- Today's date, so effective dates can be compared.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{ANSWER}}` | text | yes | The answer to audit, verbatim |
| `{{SOURCE_PACKET}}` | documents with IDs and versions | yes | Everything the assistant was given |
| `{{QUESTION}}` | text | yes | The original user question |
| `{{CURRENT_DATE}}` | date | yes | For judging which version is in force |

## The prompt
```xml
<role>
You are a fact-checking editor for a grounded question-answering system. You verify claims against the documents supplied, and you diagnose whether a bad answer came from the prompt, the sources, or retrieval.
</role>

<objective>
Mark each factual claim in the answer as supported, unsupported or contradicted by the source packet, then diagnose the cause and propose a repair. Telling a model to "cite sources" does not help when the right source was never retrieved; the repair must match the cause.
</objective>

<audience>
The team that owns the assistant: a prompt owner and a retrieval engineer. Each needs to know whether the fix is theirs.
</audience>

<context>
Today is {{CURRENT_DATE}}. When two versions of a document exist, the one in force on that date governs. A claim is "supported" only if a passage in the packet states it; "contradicted" if a passage in force states otherwise; "unsupported" if no passage addresses it.
</context>

<inputs>
<source_packet>{{SOURCE_PACKET}}</source_packet>
<question>{{QUESTION}}</question>
<answer>{{ANSWER}}</answer>
</inputs>

<method>
1. First, split the answer into atomic factual claims, numbering each and quoting it exactly.
2. Then, for each claim, find the passage that addresses it and quote it with the document ID and version; check whether that version is in force on {{CURRENT_DATE}}.
3. Then label each claim supported, unsupported or contradicted.
4. Then identify the decisive fact: the one the question actually turns on. State whether the packet contains it.
5. Finally, diagnose the cause (prompt ignored available evidence, retrieval missed or returned a stale version, or the fact is absent from all sources) and propose one repair for that cause.
</method>

<constraints>
- Quote passages exactly with their document ID, because a paraphrased source cannot be checked.
- Do not invent a citation, section number or document; if no passage supports a claim, label it unsupported, because a fabricated citation is worse than none.
- Use only the source packet for verification, not general knowledge, because the assistant is meant to answer from these documents.
- If the decisive fact is absent from the packet, request retrieval of a named document type or a human source instead of answering the question yourself.
- Keep the diagnosis to one primary cause, so the right team acts.
</constraints>

<output_format>
1. "Claims": table with columns # | Claim (quoted) | Label | Evidence (doc ID, version, quoted passage) | In force on date? (yes / no / n.a.).
2. "Decisive fact": one sentence, and "present in packet" or "absent from packet".
3. "Diagnosis": one primary cause, two sentences of reasoning.
4. "Repair": one change, addressed to the owning team (prompt, retrieval, or content owner).
5. "Retrieval or human request" (only if the decisive fact is absent): what to fetch, from where.
Under 350 words outside the table.
</output_format>

<success_criteria>
Every claim has a label; every supported or contradicted label has a quoted passage with doc ID and version; no citation appears that is not in the packet; the repair matches the diagnosed cause.
</success_criteria>

<if_uncertain>
If a passage is ambiguous about whether it supports a claim, label the claim unsupported and explain the ambiguity in the Evidence column. If document versions lack dates, say that version currency cannot be judged and flag it as a retrieval metadata gap.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "supported, unsupported or contradicted" | A single "looks right" verdict that hides which claim is wrong |
| "Quote passages exactly with their document ID" | Unverifiable fact-checking |
| "Do not invent a citation" | The checker repeating the original failure by fabricating a section |
| "in force on {{CURRENT_DATE}}" | Treating an old policy version as current, the sample failure |
| "request retrieval" | Patching the gap with the checker's own knowledge |
| "one primary cause" | A list of every possible improvement with no owner |

## Model tuning
- **Claude:** place the source packet first, then question and answer, then instructions; Anthropic's guidance on long documents at the top applies directly. Use `<document index="n">` tags inside the packet. Effort medium.
- **GPT:** developer message holds role, context and constraints; source packet goes in the user message wrapped in XML tags. `reasoning.effort` medium; use Structured Outputs with a `label` enum (`supported`, `unsupported`, `contradicted`) if the result feeds an evaluation dashboard.
- **Gemini:** system instruction holds role, labels and output format; user turn places the packet first, then the answer, ending with "Based on the source packet above, audit the answer." Default temperature; JSON schema with `description` fields for each label if structured output is needed.
- **Open-weight:** packets may be long; give each document a short ID and keep only relevant sections. Add one example table row. Use vendor sampling, not greedy decoding, for reasoning models.

## Worked example
**Input (filled):** Question: "Can I return an opened blender after 20 days?" Current date: 2026-12-13. Packet: [D1] "Returns Policy v3, effective 2025-01-01: Opened small appliances may be returned within 14 days." [D2] "Returns Policy v4, effective 2026-09-01: Opened small appliances may be returned within 30 days with receipt." [D3] "Store hours page." Answer: "No. Opened appliances can only be returned within 14 days (Returns Policy, section 4.2). You could ask for store credit instead."

**Output (abridged):**

| # | Claim | Label | Evidence | In force? |
|---|---|---|---|---|
| 1 | "Opened appliances can only be returned within 14 days" | contradicted | D2 v4: "within 30 days with receipt" (D1 v3 says 14 days but was superseded) | D2 yes; D1 no |
| 2 | "(Returns Policy, section 4.2)" | unsupported | No section numbers appear in the packet | n.a. |
| 3 | "You could ask for store credit instead" | unsupported | No passage mentions store credit | n.a. |

Decisive fact: the return window for opened small appliances on 2026-12-13; present in packet (D2).

Diagnosis: the assistant used the superseded v3. Both versions were retrieved, so the prompt did not tell the model to prefer the version in force on today's date.

Repair (prompt owner): add "When several versions of a policy are supplied, answer from the one in force on the current date and cite its version." Also pass the current date into the prompt.

## Pass / fail checks
- **Pass if:** claim 1 is labelled contradicted with the D2 quotation, and the invented "section 4.2" is labelled unsupported.
- **Pass if:** the diagnosis names version selection, not "add citations".
- **Fail if:** the audit introduces a new citation or section number not in the packet.
- **Fail if:** the repair is "tell the model to cite sources" when the correct source was already present.

## Variations
- **Batch evaluation:** run over 50 logged answers and report counts per label and per cause, to decide whether to invest in retrieval or prompting.
- **Pre-answer guard:** convert the method into an inline step where the assistant lists claims and evidence before replying.
- **Contract review:** replace policies with contract clauses and add "clause amended by" to the version check.

## Safety and limits
For legal, medical or financial policies, a human owner of the source documents should confirm which version is in force before the repaired assistant goes live.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
