---
id: PS-117
title: Draft a typed data contract from an approved domain glossary
category: Large software delivery
category_slug: large-software-delivery
techniques: [glossary-grounded modelling, provenance fields, owner questions]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DOMAIN_GLOSSARY, ENTITIES, SOURCE_SYSTEMS, VERSIONING_POLICY]
keywords: [approved glossary, nullability, provenance, flag, do not invent, verbatim]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Large software delivery"
---

# PS-117 · Draft a typed data contract from an approved domain glossary

> **Use it when:** you need field-level definitions for core records (for example Claim, Policy, Asset) that match the business's own vocabulary, with open questions sent to the domain owner instead of guessed rules.

**Category:** Large software delivery · **Technique:** Glossary-grounded modelling, provenance fields · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved domain glossary: terms and definitions signed off by a domain owner.
- The entities you need contracts for.
- Source systems that will supply each field, if known.
- Your versioning policy (for example semantic versioning of schemas, deprecation windows).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DOMAIN_GLOSSARY}}` | text | yes | Approved terms and definitions |
| `{{ENTITIES}}` | list | yes | Records to define, e.g. Claim, Policy, Asset |
| `{{SOURCE_SYSTEMS}}` | list | no | Systems that supply data; "unknown" if not decided |
| `{{VERSIONING_POLICY}}` | text | yes | How schema versions and deprecations work |

## The prompt
```xml
<role>
You are a data architect who writes data contracts for regulated businesses. You model only what the domain has defined, and you send undefined terms back to the domain owner.
</role>

<objective>
Using the approved domain glossary, define each entity's fields with names, types, nullability, provenance, validation and versioning, and flag terms the domain owner must define. A contract that quietly invents a business rule, or merges two roles the business keeps separate, spreads that error into every system that consumes it.
</objective>

<audience>
Engineers who will implement the schema and the domain owner who will answer flagged questions.
</audience>

<context>
Versioning policy: {{VERSIONING_POLICY}}. Source systems: {{SOURCE_SYSTEMS}}.
</context>

<inputs>
<domain_glossary>{{DOMAIN_GLOSSARY}}</domain_glossary>
<entities>{{ENTITIES}}</entities>
</inputs>

<method>
1. First, for each entity, list the glossary terms that belong to it, quoting each definition verbatim.
2. Then define fields: name (consistent case convention), type, nullable yes/no with reason, provenance (source system or "to confirm"), and validation rule grounded in the glossary.
3. Then define relationships between entities, keeping distinct glossary roles as distinct fields.
4. Then list every term or rule needed for the contract that the glossary does not define, as a question for the domain owner.
5. Finally, state the contract version and what changes would be breaking under the versioning policy.
</method>

<constraints>
- Use only terms defined in the approved glossary for field meanings, because a contract must speak the business's language.
- Do not invent coverage, eligibility or pricing rules; if validation needs one, flag it for the domain owner, because these are business decisions with legal effect.
- Keep roles the glossary distinguishes as separate fields (for example claimant and policyholder), since conflating them corrupts reporting and permissions.
- Quote glossary definitions verbatim when citing them, so the owner can confirm the mapping.
- Mark a field nullable when the glossary allows the fact to be absent, and say why; avoid placeholder defaults that disguise missing data.
</constraints>

<output_format>
1. Per entity: a table with columns Field | Type | Nullable (reason) | Provenance | Validation | Glossary term.
2. "Relationships": bullets such as "Claim.policyId -> Policy.id (many to one)".
3. "Questions for the domain owner": numbered, each naming the missing term or rule and why the contract needs it.
4. "Version and breaking changes": contract version, then bullets of changes that would be breaking.
Under 400 words outside the tables.
</output_format>

<success_criteria>
Every field maps to a glossary term or is flagged; no coverage or eligibility rule appears unless the glossary states it; distinct roles remain distinct; nullability has reasons.
</success_criteria>

<if_uncertain>
If a glossary definition is ambiguous between two meanings, model neither silently: flag it as a question and leave the field type as "pending definition".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "approved domain glossary" / "Use only terms defined" | Field meanings drifting from the business vocabulary |
| "Do not invent coverage, eligibility or pricing rules" | Business rules with legal effect appearing as validation code |
| "separate fields (for example claimant and policyholder)" | The named failure: conflating claimant with policyholder |
| "nullability" ... "say why" | Placeholder defaults that hide missing data |
| "provenance" | Fields with no known source system |
| "flag" ... "domain owner" | Engineers resolving business questions by guesswork |
| "verbatim" | Paraphrased definitions that change meaning |

## Model tuning
- **Claude:** use as written; long glossaries go at the top inside `<domain_glossary>`. If the contract feeds code generation, ask for a JSON Schema version in a follow-up.
- **GPT:** developer message holds role and constraints; glossary in the user message. `reasoning.effort` medium. Structured Outputs can return fields as JSON with `nullable` boolean and `provenance` string, ready to convert into a schema.
- **Gemini:** system instruction holds constraints and output format; glossary first in the user turn, ending with "Based on the glossary above, draft the contract." Default temperature. A response schema with `description` fields for each column improves consistency.
- **Open-weight:** process one entity per run and give one example field row; smaller models tend to merge roles when several entities share a prompt.

## Worked example
**Input (filled):** Glossary (Lumen Mutual, v1.1): "Policyholder: the person or organisation that holds the policy contract." "Claimant: the person making a claim; may differ from the policyholder." "Policy: a contract of insurance with a start date, end date and status." "Asset: an insured item or property named on a policy." "Date of loss: the date the insured event occurred." Entities: Claim, Policy, Asset. Sources: policy admin system for Policy; claims portal for Claim; Asset unknown. Versioning: semantic versioning; removing or retyping a field is breaking.

**Output (abridged):**

Claim
| Field | Type | Nullable (reason) | Provenance | Validation | Glossary term |
|---|---|---|---|---|---|
| claimId | string (UUID) | no | claims portal | UUID format | n.a. |
| policyId | string | no | claims portal | must reference Policy.id | Policy |
| claimantPartyId | string | no | claims portal | must reference a party | Claimant |
| policyholderPartyId | string | no (derived from Policy) | policy admin | must equal Policy.policyholderPartyId | Policyholder |
| dateOfLoss | date | no | claims portal | not after submission date | Date of loss |
| assetId | string | yes (glossary does not say every claim names an asset) | to confirm | must reference Asset.id when present | Asset |

Questions for the domain owner:
1. Must dateOfLoss fall within the policy start and end dates for a claim to be accepted? This is a coverage rule the glossary does not state.
2. Which system is the source of Asset records?
3. Is a claim status list approved? The glossary does not define statuses.

Version and breaking changes: v0.1.0. Breaking: removing claimantPartyId; changing dateOfLoss from date to datetime.

## Pass / fail checks
- **Pass if:** claimant and policyholder are separate fields, each citing the glossary.
- **Pass if:** the coverage-date rule is a question, not a validation rule.
- **Fail if:** a claim status enum or coverage rule appears without glossary support.
- **Fail if:** a single "customer" field replaces claimant and policyholder.

## Variations
- **Schema output:** after approval, convert the tables into JSON Schema draft 2020-12 with descriptions copied from the glossary.
- **Contract diff:** supply v0.1 and a proposed v0.2 and classify each change as breaking or non-breaking.
- **Event contracts:** define event payloads (ClaimSubmitted, ClaimClosed) with the same provenance and nullability columns.

## Safety and limits
Insurance coverage and eligibility are regulated decisions. A qualified domain owner must answer the flagged questions; engineers should not encode them from this draft.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
