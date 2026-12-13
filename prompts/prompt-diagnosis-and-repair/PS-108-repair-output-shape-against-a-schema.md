---
id: PS-108
title: Repair output shape against a JSON schema without confusing format with truth
category: Prompt diagnosis and repair
category_slug: prompt-diagnosis-and-repair
techniques: [schema diffing, format vs meaning separation, regression fixtures]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [JSON_SCHEMA, MODEL_RESPONSE, SOURCE_DOCUMENT, EXTRACTION_PROMPT]
keywords: [format repair, meaning repair, cannot verify, null, regression fixture, verbatim]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Prompt diagnosis and repair"
---

# PS-108 · Repair output shape against a JSON schema without confusing format with truth

> **Use it when:** an extraction prompt returns JSON that breaks your parser or passes the parser but carries wrong or guessed values, and you need separate fixes for each.

**Category:** Prompt diagnosis and repair · **Technique:** Schema diffing, format vs meaning separation · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The JSON Schema the output must match.
- The raw model response, verbatim (not after your parser touched it).
- The source document the extraction was run on.
- The extraction prompt that produced the response.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{JSON_SCHEMA}}` | JSON Schema | yes | The contract the output must satisfy |
| `{{MODEL_RESPONSE}}` | text | yes | Raw model output |
| `{{SOURCE_DOCUMENT}}` | text | yes | Document the values should come from |
| `{{EXTRACTION_PROMPT}}` | text | yes | Prompt used for the extraction |

## The prompt
```xml
<role>
You are a data-quality engineer who maintains LLM extraction pipelines. You separate problems a parser can catch from problems only a check against the source can catch.
</role>

<objective>
Compare the model response with the JSON schema and the source document. Identify format problems (malformed fields, missing keys, wrong types) and meaning problems (values the schema accepts but the source does not support). Then propose a schema or parser change, a prompt change, and a regression fixture. Valid JSON is not proof of a correct value; a pipeline that only checks shape will store confident errors.
</objective>

<audience>
The engineer who owns the pipeline and will implement the fixes and fixtures.
</audience>

<context>
A format repair makes invalid output impossible or detectable (schema, Structured Outputs, parser). A meaning repair makes wrong values less likely or detectable (prompt rule, source quote field, business validation). They are different fixes with different owners.
</context>

<inputs>
<json_schema>{{JSON_SCHEMA}}</json_schema>
<extraction_prompt>{{EXTRACTION_PROMPT}}</extraction_prompt>
<source_document>{{SOURCE_DOCUMENT}}</source_document>
<model_response>{{MODEL_RESPONSE}}</model_response>
</inputs>

<method>
1. First, validate the response against the schema field by field: list missing keys, extra keys, type mismatches and malformed values.
2. Then, for every field present, check its value against the source document, quoting the source text verbatim; label each value "matches source", "not in source", or "differs from source".
3. Then list business rules the schema cannot verify (for example, totals that should equal the sum of lines, currencies that must be stated rather than assumed).
4. Finally, propose fixes in three groups: format repair, meaning repair, and one regression fixture that would have caught each problem.
</method>

<constraints>
- Keep format problems and meaning problems in separate sections, because they are fixed by different mechanisms.
- Quote source text verbatim when judging a value, so the engineer can confirm the check.
- When the source does not state a value, the correct output is null (or the schema's explicit unknown), not a plausible guess; recommend the schema allow it, because a required field with no permitted null forces the model to invent.
- Propose the smallest schema change that fixes each format problem, because large schema rewrites break downstream consumers.
- The regression fixture must use a source document that differs from this one, so it tests the rule rather than this single case.
</constraints>

<output_format>
1. "Format problems": table with columns Field | Problem | Schema rule violated.
2. "Meaning problems": table with columns Field | Returned value | Source text (verbatim) | Label.
3. "Rules the schema cannot verify": bullets.
4. "Repairs": three subsections, "Format repair", "Meaning repair", "Business validation", each with concrete changes (schema snippet, prompt line, or validation rule).
5. "Regression fixture": a short source text, the expected JSON, and what it tests.
Under 450 words outside tables and snippets.
</output_format>

<success_criteria>
Format and meaning problems are listed separately; every meaning judgment quotes the source; at least one repair lets the model express "not stated"; the fixture uses new source text.
</success_criteria>

<if_uncertain>
If the source document is missing or truncated, complete the format check only and state that meaning cannot be verified without the source.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Valid JSON is not proof of a correct value" | The named failure: treating parser success as truth |
| "format problems" / "meaning problems" | One blended list where a schema fix is expected to solve guessing |
| "verbatim" | Meaning checks that cannot be audited |
| "null" ... "not a plausible guess" | Required fields forcing the model to fabricate a currency or total |
| "cannot verify" | Business rules (sums, currency) silently assumed to be covered by the schema |
| "regression fixture" ... "differs from this one" | A test that only replays the motivating example |

## Model tuning
- **Claude:** use as written; put the source document before the response inside its tag, and the instructions after, following Anthropic's long-document guidance. Effort medium.
- **GPT:** for the pipeline being repaired, the strongest format repair is Structured Outputs with `json_schema` and `strict: true`; note that strict mode guarantees shape, not truth. For this diagnostic run, `reasoning.effort` medium, `text.verbosity` low.
- **Gemini:** for the pipeline, use a response JSON Schema with descriptive `description` fields and enums (for example a currency enum plus `null`). For this run, schema and output format in the system instruction, materials first in the user turn. Default temperature.
- **Open-weight:** use the model's exact chat template and give one example row for each table, since smaller models copy demonstrated formats more reliably. If your serving stack offers schema-constrained output, check its documentation before relying on it as the format repair.

## Worked example
**Input (filled):** Schema: `{"type":"object","required":["invoice_id","total","currency"],"properties":{"invoice_id":{"type":"string"},"total":{"type":"number"},"currency":{"type":"string","enum":["USD","EUR","GBP"]}}}`. Source: "Invoice INV-2219, Halvorsen Print Works. Total due: 1.240,50. Payment within 30 days." Response: `{"invoice_id":"INV-2219","total":"one thousand two hundred forty and 50/100","currency":"USD"}`.

**Output (abridged):**

| Field | Problem | Schema rule violated |
|---|---|---|
| total | string of words, not a number | type: number |

| Field | Returned value | Source text | Label |
|---|---|---|---|
| total | words for 1,240.50 | "Total due: 1.240,50" | matches source in amount, but the decimal-comma format needs a conversion rule |
| currency | "USD" | no currency stated | not in source |

Rules the schema cannot verify: currency must be stated in the source; total must equal the sum of line items (no lines given).

Format repair: enforce the schema with strict structured output; total as number.
Meaning repair: allow `"currency": {"enum":["USD","EUR","GBP",null]}` and add the prompt line "If the source does not state a currency, return null." Add a `total_source_text` string field holding the verbatim source span.
Business validation: reject records where currency is null for automatic payment; route to review.

Regression fixture: source "Bill 77-A. Amount: 89.00." Expected `{"invoice_id":"77-A","total":89.0,"currency":null}`. Tests: no guessed currency.

## Pass / fail checks
- **Pass if:** "total as words" is a format problem and "USD" is a meaning problem, in separate tables.
- **Pass if:** a repair permits null currency and the fixture has a new source text with no currency.
- **Fail if:** the answer concludes the record is fine once the total is a number.
- **Fail if:** the fixture reuses INV-2219.

## Variations
- **Batch drift report:** run over a day of responses and count format vs meaning failures per field.
- **Evidence field pattern:** require a `_source` span for every extracted field and validate that each span appears in the document.
- **Schema review only:** supply just the schema and ask which fields force guessing because they lack a null or unknown option.

## Safety and limits
For invoices and payments, keep a human approval step for records with null or mismatched values; extracted money values should not trigger payment automatically without validation.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
