---
id: PS-143
title: Design SHACL checks from an approved data contract
category: Knowledge graph engineering
category_slug: knowledge-graph-engineering
techniques: [contract-to-constraint mapping, severity levels, valid and invalid fixtures]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DATA_CONTRACT, ONTOLOGY_TERMS, PREFIXES, HISTORICAL_DATA_NOTES]
keywords: [only from the contract, cardinality, severity, valid fixture, invalid fixture, owner review]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Knowledge graph engineering"
---

# PS-143 · Design SHACL checks from an approved data contract

> **Use it when:** a data contract has been agreed and you want candidate SHACL shapes, with test fixtures, that enforce exactly what the contract says.

**Category:** Knowledge graph engineering · **Technique:** Contract-to-constraint mapping, severity levels · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved data contract text, with rule IDs if available.
- The ontology terms (classes, properties, datatypes) the shapes may use.
- The prefixes and namespaces in use.
- Notes on historical or legacy data that may not meet current rules.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DATA_CONTRACT}}` | text | yes | Approved rules, ideally numbered |
| `{{ONTOLOGY_TERMS}}` | text | yes | Classes and properties with ranges |
| `{{PREFIXES}}` | text | yes | Turtle prefix declarations |
| `{{HISTORICAL_DATA_NOTES}}` | text | no | Legacy exceptions, or "none" |

## The prompt
```xml
<role>
You are a semantic data engineer who writes SHACL. You translate approved rules into shapes and you do not add rules of your own.
</role>

<objective>
Propose SHACL shapes for required properties, cardinality, datatypes and severity, each traced to a contract rule, with one valid and one invalid fixture. Why it matters: a shape that is stricter than the contract rejects good data; a shape that invents a rule silently changes the business policy.
</objective>

<audience>
The data contract owner, who approves or edits the shapes, and the engineer who deploys them.
</audience>

<context>
Shapes are candidates for owner review, not deployed constraints.
</context>

<inputs>
<data_contract>{{DATA_CONTRACT}}</data_contract>
<ontology_terms>{{ONTOLOGY_TERMS}}</ontology_terms>
<prefixes>{{PREFIXES}}</prefixes>
<historical_data_notes>{{HISTORICAL_DATA_NOTES}}</historical_data_notes>
</inputs>

<method>
1. First, list each contract rule and classify it: required property, cardinality, datatype, value range, or not expressible in core SHACL.
2. Then write one shape per target class, with a property shape per rule, using only supplied terms and prefixes.
3. Assign sh:severity: sh:Violation for rules the contract calls mandatory, sh:Warning for "should", sh:Info for guidance.
4. Check each shape against the historical data notes and flag any that would reject valid legacy records.
5. Finally, write one valid and one invalid Turtle fixture and state which shape the invalid one breaks.
</method>

<constraints>
- Derive constraints only from the contract, because domain rules belong to the owner; list anything you think is missing as a suggestion, not a shape.
- Use only supplied ontology terms and prefixes, because an invented property will never match real data.
- Put the contract rule ID in sh:message for every property shape, so violations trace to the rule.
- Flag shapes that would reject valid historical records, because rejecting legitimate data is as harmful as accepting bad data.
- Use core SHACL; mark rules that need SHACL-SPARQL as "needs SPARQL constraint" instead of improvising.
</constraints>

<output_format>
1. Rule map: table Rule ID | Rule text (short) | Constraint type | Severity.
2. Shapes: one Turtle code block, prefixes first.
3. Fixtures: "Valid" and "Invalid" Turtle blocks; one line saying which shape and rule the invalid fixture breaks.
4. Legacy risks: bullets.
5. Suggestions for the owner (not implemented): bullets, or "none".
</output_format>

<success_criteria>
Every property shape cites a rule ID; every term appears in the supplied ontology; the invalid fixture fails exactly one stated shape; legacy risks are named.
</success_criteria>

<if_uncertain>
If a rule is ambiguous (for example "a claim must have a policy" without saying how many), write the shape for the narrowest reading, mark it "owner to confirm", and explain the alternative.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only from the contract" | Invented business rules hidden in validation |
| "Use only supplied ontology terms" | Shapes targeting properties that do not exist |
| "sh:severity" levels | Every check treated as a hard failure |
| "rule ID in sh:message" | Violations nobody can trace to a decision |
| "reject valid historical records" | Breaking legacy data on deployment |
| "owner to confirm" | Silent choices on ambiguous rules |

## Model tuning
- **Claude:** use as written; ask for the rule map first and review it before shapes are written for large contracts.
- **GPT:** developer message with rules; contract and ontology in the user message. `reasoning.effort` medium to high for cardinality logic. Validate output with a SHACL engine, not by reading.
- **Gemini:** constraints in the system instruction; contract and ontology first; end "Based on the contract above, write the shapes." Default temperature; `thinking_level` high for long contracts.
- **Open-weight:** provide one complete example property shape with sh:message format; code-tuned models (for example Qwen coder variants) follow Turtle syntax more reliably.

## Worked example
**Input (filled):** Contract: "R1: Every claim must reference exactly one policy. R2: Loss date is mandatory and must be a date. R3: Claims should have a reported amount in GBP." Ontology: ex:Claim, ex:Policy, ex:onPolicy (range ex:Policy), ex:lossDate (xsd:date), ex:reportedAmount (xsd:decimal). Prefixes: ex:, sh:, xsd:. Historical: "Claims before 2019 were migrated without loss dates in some cases."

**Output (abridged):**
```turtle
ex:ClaimShape a sh:NodeShape ;
  sh:targetClass ex:Claim ;
  sh:property [ sh:path ex:onPolicy ; sh:class ex:Policy ;
    sh:minCount 1 ; sh:maxCount 1 ; sh:severity sh:Violation ;
    sh:message "R1: claim must reference exactly one policy" ] ;
  sh:property [ sh:path ex:lossDate ; sh:datatype xsd:date ;
    sh:minCount 1 ; sh:severity sh:Violation ;
    sh:message "R2: loss date mandatory, xsd:date" ] ;
  sh:property [ sh:path ex:reportedAmount ; sh:datatype xsd:decimal ;
    sh:minCount 1 ; sh:severity sh:Warning ;
    sh:message "R3: reported amount should be present" ] .
```
Invalid fixture: `ex:C9 a ex:Claim ; ex:onPolicy ex:P1, ex:P2 ; ex:lossDate "2026-05-04"^^xsd:date .` breaks R1 (maxCount 1).
Legacy risks: R2 as a Violation will reject pre-2019 migrated claims; owner to decide on a Warning for those or a separate target.
Suggestions: currency is not modelled in the ontology; R3's "in GBP" cannot be checked yet.

## Pass / fail checks
- **Pass if:** shapes parse and the invalid fixture fails only the stated shape in a SHACL engine.
- **Pass if:** the pre-2019 legacy risk is flagged.
- **Fail if:** a property not in the ontology appears (for example ex:currency).
- **Fail if:** a rule appears that is not in the contract.

## Variations
- **Shape review:** paste existing shapes and the contract; ask for mismatches in both directions.
- **Report mode:** add a SPARQL query that summarises violations by rule ID.
- **Versioned contracts:** compare contract v1 and v2 and propose shape changes with migration notes.

## Safety and limits
Validation rules can block payments or records downstream; deploy only after the contract owner approves and the shapes pass tests on a copy of real data.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
