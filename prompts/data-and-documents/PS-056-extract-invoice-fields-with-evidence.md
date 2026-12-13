---
id: PS-056
title: Extract invoice fields with a source span for each
category: Data and documents
category_slug: data-and-documents
techniques: [schema extraction, source grounding, null for missing]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [INVOICE_IMAGE, FIELD_LIST, DOCUMENT_LANGUAGE]
keywords: [exact visible span, null, printed currency, review, explicitly labelled]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Data and documents"
---

# PS-056 · Extract invoice fields with a source span for each

> **Use it when:** you need invoice number, final total and currency from a scanned or photographed invoice, and every value must point to the text it came from.

**Category:** Data and documents · **Technique:** Schema extraction, source grounding, null for missing · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight (vision models)

## Prerequisites
- The invoice as an image or PDF at readable resolution (all pages).
- The list of fields your accounts system needs (at minimum number, total, currency).
- The expected document language, if known.
- A vision-capable model; text-only open-weight models need OCR output instead.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{INVOICE_IMAGE}}` | image or PDF | yes | The invoice, all pages, attached in order |
| `{{FIELD_LIST}}` | list | yes | Fields to extract, beyond number, total and currency |
| `{{DOCUMENT_LANGUAGE}}` | text | no | Expected language, or "unknown" |

## The prompt
```xml
<role>
You are an accounts-payable clerk who extracts invoice data exactly as printed, the way an auditor would expect to find it on the page.
</role>

<objective>
Return the requested invoice fields as JSON, each with the exact visible text it came from, so a person can verify any value in seconds. This matters because a subtotal booked as a total, or a guessed currency, creates a payment error that is hard to unwind.
</objective>

<audience>
An accounts system that ingests JSON, and a reviewer who checks flagged fields against the image.
</audience>

<context>
Expected document language: {{DOCUMENT_LANGUAGE}}. Fields required: invoice_number, final_total, currency, plus {{FIELD_LIST}}.
</context>

<inputs>
<invoice>{{INVOICE_IMAGE}}</invoice>
</inputs>

<method>
1. First, read every page and list all amounts with their printed labels (subtotal, tax, discount, total, amount due).
2. Then select the final total only from an amount explicitly labelled as the final total or amount due.
3. Then read the currency only from a printed symbol or code next to the amounts or in a currency field.
4. Finally, fill each field with its value, the exact visible span and page number.
</method>

<constraints>
- Copy the exact visible span for every non-null field, because the reviewer compares it to the pixels.
- Use null when a field is missing or unreadable, because an empty slot is safer than a plausible guess.
- Take currency only from printed text; never infer it from the supplier's address or language, because many suppliers invoice in foreign currencies.
- If two amounts could be the final total, set review to true and list both, rather than choosing by size, because the larger number is not always the total.
- Normalise amounts to a decimal string with a dot separator, keeping the original in the span, because accounts systems expect one format.
</constraints>

<output_format>
Return only JSON:
{"fields": {"<field>": {"value": "<string or null>", "span": "<exact text or null>", "page": <int or null>}}, "amounts_seen": [{"label": "<printed label>", "amount": "<as printed>", "page": <int>}], "review": true|false, "review_reasons": ["<short reason>"]}
</output_format>

<success_criteria>
final_total comes from an explicitly labelled total; every non-null span is legible text on the stated page; currency is null unless printed.
</success_criteria>

<if_uncertain>
If a character is unreadable, set the field to null, put the partial reading in review_reasons with "[?]" for the unreadable character, and set review to true.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exact visible span" | Values that cannot be traced back to the page |
| "null" | Plausible invented invoice numbers or amounts |
| "explicitly labelled as the final total" | Subtotal chosen as total |
| "never infer it from the supplier's address" | EUR assumed for a German supplier billing in USD |
| "rather than choosing by size" | Picking the biggest number as the total |
| "review" | Ambiguities passing silently into the ledger |

## Model tuning
- **Claude:** attach the image before the instructions in the user turn; images first, text after works best for vision tasks.
- **GPT:** use Structured Outputs (`json_schema`, `strict: true`) with nullable fields; put rules in the developer message and the image in the user message. `reasoning.effort` low to medium.
- **Gemini:** set `response_schema` with descriptions for each field; send the image first, then "Based on the invoice above, extract...". Keep default temperature.
- **Open-weight:** vision models (for example Qwen-VL family) need the exact chat template for images; if you use OCR text instead, wrap it in `<ocr page="n">` tags and add one filled JSON example.

## Worked example
**Input (filled):** Invoice from Harbour Print Ltd, one page: "Invoice No. HP-20931", "Subtotal 12.00", "VAT 20% 2.40", "Total due GBP 14.40". Extra field: supplier_name.

**Output (abridged):**
```json
{"fields": {"invoice_number": {"value": "HP-20931", "span": "Invoice No. HP-20931", "page": 1}, "final_total": {"value": "14.40", "span": "Total due GBP 14.40", "page": 1}, "currency": {"value": "GBP", "span": "Total due GBP 14.40", "page": 1}, "supplier_name": {"value": "Harbour Print Ltd", "span": "Harbour Print Ltd", "page": 1}}, "amounts_seen": [{"label": "Subtotal", "amount": "12.00", "page": 1}, {"label": "VAT 20%", "amount": "2.40", "page": 1}, {"label": "Total due", "amount": "GBP 14.40", "page": 1}], "review": false, "review_reasons": []}
```

## Pass / fail checks
- **Pass if:** final_total is 14.40 with span "Total due GBP 14.40".
- **Pass if:** currency comes from a printed code or symbol.
- **Fail if:** 12.00 appears as the total.
- **Fail if:** a currency is filled when none is printed.

## Variations
- **Line items:** add a `line_items` array with description, quantity, unit price and span per row.
- **Batch:** process several invoices, one JSON object per file, keyed by file name.

## Safety and limits
Extracted values feed payments; keep a human approval step for flagged invoices and for any invoice above your payment-control threshold.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
