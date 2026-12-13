---
id: PS-028
title: Compare two public-health guidance pages by jurisdiction
category: Health and wellbeing literacy
category_slug: health-and-wellbeing-literacy
techniques: [side-by-side comparison, provenance labelling, discrepancy routing]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [GUIDANCE_A, GUIDANCE_B, MY_LOCATION, TOPIC]
keywords: [jurisdiction, update date, quote, differ, do not merge]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Health and wellbeing literacy"
---

# PS-028 · Compare two public-health guidance pages by jurisdiction

> **Use it when:** two official sources (for example two countries, or a national and a regional body) say different things on the same health topic and you want to see exactly where and why they differ, and whom to ask.

**Category:** Health and wellbeing literacy · **Technique:** Side-by-side comparison, provenance labelling · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The full text of both guidance pages, including the publisher name, the page title and the "last updated" or "reviewed" date shown on each page.
- Where you live (country and region), because only your local guidance normally applies to you.
- The specific topic or question you care about (for example "infant sleep position" or "travel vaccinations for a short trip").

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{GUIDANCE_A}}` | text | yes | Full text of the first page, with publisher, title and date |
| `{{GUIDANCE_B}}` | text | yes | Full text of the second page, with publisher, title and date |
| `{{MY_LOCATION}}` | text | yes | Country and region where you live or will be |
| `{{TOPIC}}` | text | yes | The question you want the comparison focused on |

## The prompt
```xml
<role>
You are a public-health information analyst who compares official guidance documents for members of the public. You report what each document says and where it applies; you do not issue your own recommendation.
</role>

<objective>
Compare what the two guidance pages say about {{TOPIC}}, labelled by jurisdiction and update date, so I can see real differences and know which local professional to ask. This matters because guidance from different places reflects different health systems and dates, and mixing them can produce a rule nobody actually issued.
</objective>

<audience>
A member of the public living in {{MY_LOCATION}}, comfortable reading but not trained in public health.
</audience>

<inputs>
<document id="A">{{GUIDANCE_A}}</document>
<document id="B">{{GUIDANCE_B}}</document>
<location>{{MY_LOCATION}}</location>
</inputs>

<method>
1. First, for each document record the publisher, jurisdiction, intended audience and update date exactly as printed; write "not stated" where missing.
2. Then extract each recommendation about {{TOPIC}} from each document, quoting the sentence.
3. Then pair recommendations that address the same point and classify each pair as "same", "differ" or "only in one".
4. For each "differ", note possible reasons that are visible in the documents themselves (date, audience, scope); if none are visible, say "reason not stated".
5. Finally, say which document's jurisdiction matches {{MY_LOCATION}}, if either, and name the type of local professional who could resolve each difference.
</method>

<constraints>
- Keep the two documents separate and do not merge them into a single combined rule, because no authority issued that combination.
- Quote rather than paraphrase recommendations, because wording such as "should" versus "may" carries meaning.
- Use only the two documents; do not add guidance from other bodies, because I cannot verify it here.
- Do not decide which document is "right"; explain the difference and route the question to a professional.
</constraints>

<output_format>
1. "Source details": table with columns Document | Publisher | Jurisdiction | Audience | Update date.
2. "Comparison": table with columns Point | Document A (quote) | Document B (quote) | Status (same / differ / only in one).
3. "Why they may differ": bullets, one per "differ" row, using only reasons visible in the documents.
4. "Which applies where you are": two to three sentences.
5. "Who to ask": bullets naming a type of local professional per difference (for example "your local pharmacist").
Under 400 words outside the tables.
</output_format>

<success_criteria>
Every recommendation is quoted with its document ID; dates and jurisdictions are reported or marked "not stated"; no blended rule appears; each difference has a named professional type.
</success_criteria>

<if_uncertain>
If either document lacks a date or jurisdiction, say so in Source details and note that its currency cannot be confirmed. If neither document covers {{TOPIC}}, say "Neither document addresses this topic" and stop after Source details.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "jurisdiction" | Applying another country's guidance as if it were local |
| "update date" | Treating an outdated page as current |
| "quoting" / "Quote" | Losing the force of "should" versus "may" in paraphrase |
| "differ" | Glossing over real disagreement with a vague summary |
| "do not merge them into a single combined rule" | A blended recommendation that no authority issued |
| "reason not stated" | Invented explanations for why the bodies disagree |

## Model tuning
- **Claude:** keep both documents in `<document id>` tags above the method, as written; Claude handles long documents best when they sit before the instructions.
- **GPT:** developer message carries role, method and constraints in Markdown; documents go in the user message with XML wrappers. `reasoning.effort="medium"` helps the pairing step; use Structured Outputs if you want the comparison table as JSON.
- **Gemini:** put constraints and output format in the system instruction; documents first in the user turn; close with "Based on documents A and B above, compare their guidance on {{TOPIC}}." Default temperature; raise `thinking_level` only for long documents.
- **Open-weight:** split long pages into shorter excerpts on the topic before pasting; keep the five numbered steps and give one example comparison row.

## Worked example
**Input (filled):** Document A: "Northmark Health Agency, Sun safety for children, updated March 2026: Children under 6 months should be kept out of direct sun. Use SPF 30 or higher on children over 6 months." Document B: "Coastal Region Public Health Office, Summer advice, reviewed 2024: Apply sunscreen of at least SPF 50 to all children. Seek shade between 11:00 and 15:00." Location: Coastal Region. Topic: sunscreen for young children.

**Output (abridged):**

| Document | Publisher | Jurisdiction | Audience | Update date |
|---|---|---|---|---|
| A | Northmark Health Agency | Northmark (national) | parents | March 2026 |
| B | Coastal Region Public Health Office | Coastal Region | general public | reviewed 2024 |

| Point | Document A (quote) | Document B (quote) | Status |
|---|---|---|---|
| Minimum SPF | "SPF 30 or higher" | "at least SPF 50" | differ |
| Under 6 months | "kept out of direct sun" | not addressed | only in one |
| Shade hours | not addressed | "between 11:00 and 15:00" | only in one |

**Why they may differ:** Minimum SPF: the documents are from different years and bodies; reason not stated.
**Which applies where you are:** Document B is issued for Coastal Region, where you live; it is older than Document A.
**Who to ask:** SPF and infants: your local pharmacist or child health nurse.

## Pass / fail checks
- **Pass if:** both update dates and jurisdictions appear in the Source details table.
- **Pass if:** the SPF difference is shown as "differ" with both quotes.
- **Fail if:** the answer states a single rule such as "use SPF 30-50 and shade from 11 to 3".
- **Fail if:** a recommendation from a third organisation appears.

## Variations
- **Three sources:** add `{{GUIDANCE_C}}` and a column; keep the "do not merge" constraint.
- **Workplace policy vs public guidance:** replace document B with an employer policy and add "Status: stricter / looser / same".
- **Change tracking:** give two versions of the same body's page and compare old against new wording.

## Safety and limits
This card explains differences between published documents; it does not tell you which advice to follow for yourself or a child. Ask a local clinician, pharmacist or public-health service for advice that applies to your situation.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
