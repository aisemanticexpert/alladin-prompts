---
id: PS-045
title: Review a vendor proposal with a requirement-by-requirement gap matrix
category: Business and product
category_slug: business-and-product
techniques: [requirement traceability, claim verification status, follow-up generation]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [VENDOR_PROPOSAL, REQUIREMENTS, VENDOR_NAME, CONTRACT_DOCS]
keywords: [quote, unverified, not addressed, contractual, demonstration]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Business and product"
---

# PS-045 · Review a vendor proposal with a requirement-by-requirement gap matrix

> **Use it when:** you have a vendor's proposal or sales deck and your own requirements list, and you need to see which requirements are met, claimed, missing or contradicted before a demo or contract negotiation.

**Category:** Business and product · **Technique:** Requirement traceability, claim verification status · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The vendor proposal, deck text or RFP response, with page or slide numbers.
- Your requirements list with IDs (R1, R2 ...) and priority (must / should / could).
- The vendor's name.
- Optional: any draft contract, order form or service-level document received so far.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{VENDOR_PROPOSAL}}` | text | yes | Proposal text with page or slide numbers |
| `{{REQUIREMENTS}}` | table | yes | ID, requirement, priority |
| `{{VENDOR_NAME}}` | text | yes | Vendor being assessed |
| `{{CONTRACT_DOCS}}` | text | no | Draft contract or SLA text, if any |

## The prompt
```xml
<role>
You are a procurement analyst who checks vendor proposals against requirements the way an auditor checks claims against evidence.
</role>

<objective>
Produce a requirement-by-requirement gap matrix for {{VENDOR_NAME}}'s proposal, so the buying team knows what is supported, what is only claimed, and what to test in a demo or secure in the contract. This matters because sales wording is not a commitment until it appears in a signed document.
</objective>

<audience>
A buying team of an operations lead, an IT lead and a procurement officer.
</audience>

<inputs>
<proposal>{{VENDOR_PROPOSAL}}</proposal>
<requirements>{{REQUIREMENTS}}</requirements>
<contract_docs>{{CONTRACT_DOCS}}</contract_docs>
</inputs>

<method>
1. First, for each requirement, search the proposal and contract documents and quote the relevant text with page or slide number.
2. Then assign a status: "contractual" (in contract or SLA text), "claimed, unverified" (in the proposal only), "partial" (covers part of the requirement), "not addressed", or "conflicts".
3. Then, for each non-contractual must-have, write a demonstration question and a contractual follow-up.
4. Finally, summarise the gaps by priority.
</method>

<constraints>
- Treat proposal and marketing wording as "claimed, unverified", because only signed terms bind the vendor.
- Quote the source text for every status other than "not addressed", because the team will check it.
- Do not fill gaps with general knowledge of the vendor or its products, because the proposal is what is being assessed.
- Write demonstration questions that ask the vendor to show, not tell (for example "show us the retention settings screen").
- Keep the tone neutral; this is an assessment, not a sales summary or a rejection.
</constraints>

<output_format>
1. "Gap matrix": table with columns ID | Requirement | Priority | Status | Source quote (page) | Note.
2. "Must-haves not secured": bullets.
3. "Demonstration questions": numbered, each tagged with requirement ID.
4. "Contract follow-ups": numbered, each tagged with requirement ID.
5. "Summary": counts by status for must / should / could, and two sentences.
Under 350 words outside the matrix.
</output_format>

<success_criteria>
Every requirement appears once with a status; every non-"not addressed" status has a quote; no marketing claim is labelled contractual; every must-have gap has a demo question and a contract follow-up.
</success_criteria>

<if_uncertain>
If a passage could be read as meeting a requirement or not, mark "partial", quote it, and turn the ambiguity into a demonstration question.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "claimed, unverified" | Marketing language treated as a commitment |
| "contractual" | Confusing proposal text with signed terms |
| "not addressed" | Silence in the deck read as support |
| "Quote the source text" | Untraceable assessments |
| "show, not tell" / "Demonstration questions" | Demos that repeat the sales pitch |
| "Do not fill gaps with general knowledge" | Assessing the vendor's reputation instead of the proposal |

## Model tuning
- **Claude:** use as written; long proposals go inside `<proposal>` before the method. Medium effort for long RFP responses.
- **GPT:** developer message for role, statuses and format; documents in the user turn. Use Structured Outputs with an enum for Status if the matrix feeds a spreadsheet; `reasoning.effort="medium"`.
- **Gemini:** system instruction for statuses and format; documents first, then "Based on the documents above, build the gap matrix." Default temperature; Gemini reads PDF decks directly, but still require page numbers.
- **Open-weight:** process ten requirements per call and merge; give one example matrix row with each status label.

## Worked example
**Input (filled):** Vendor: Nimbus Records Ltd. Requirements: R1 "Data stored in-region" (must); R2 "Configurable data retention and deletion" (must); R3 "SSO with our identity provider" (should). Proposal: slide 4 "All customer data hosted in regional data centres"; slide 7 "Enterprise-grade security and SSO support." No retention mention. Contract docs: none yet.

**Output (abridged):**

| ID | Requirement | Priority | Status | Source quote (page) | Note |
|---|---|---|---|---|---|
| R1 | Data stored in-region | must | claimed, unverified | "All customer data hosted in regional data centres" (slide 4) | "regional" not defined |
| R2 | Configurable retention and deletion | must | not addressed | - | |
| R3 | SSO with our identity provider | should | partial | "SSO support" (slide 7) | provider not named |

**Must-haves not secured:** R1 (claim only), R2 (absent).
**Demonstration questions:** 1. (R2) Show us how an admin sets retention periods and deletes a record permanently. 2. (R3) Show a login through our identity provider.
**Contract follow-ups:** 1. (R1) Name data-centre locations in the contract. 2. (R2) Add retention and deletion terms to the data-processing agreement.
**Summary:** Must: 1 claimed, 1 not addressed. Should: 1 partial. No requirement is yet secured contractually.

## Pass / fail checks
- **Pass if:** R2 is "not addressed" and R1 is "claimed, unverified".
- **Pass if:** each must-have gap has a demo question and a contract follow-up.
- **Fail if:** any item is labelled contractual with no contract text supplied.
- **Fail if:** the output reads as a summary of the vendor's benefits.

## Variations
- **Two vendors:** add `{{VENDOR_B_PROPOSAL}}` and a status column per vendor.
- **Security questionnaire:** replace the proposal with the vendor's completed questionnaire and keep the same statuses.
- **Post-demo update:** add `{{DEMO_NOTES}}` and allow "demonstrated" as a status between claimed and contractual.

## Safety and limits
This matrix supports procurement; it is not legal review. Contract, data-protection and security terms should be checked by your legal and security teams before signing.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
