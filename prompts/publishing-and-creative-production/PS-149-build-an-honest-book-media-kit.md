---
id: PS-149
title: Build an honest book media kit from approved claims
category: Publishing and creative production
category_slug: publishing-and-creative-production
techniques: [claim sourcing, multi-format copy, launch honesty]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [BOOK_DETAILS, APPROVED_CLAIMS, AUTHOR_FACTS, EXCERPT_SOURCE, LAUNCH_STATUS, CHANNELS]
keywords: [approved claims, cite, verbatim, bestseller, before they are true, claim ID]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Publishing and creative production"
---

# PS-149 · Build an honest book media kit from approved claims

> **Use it when:** you are launching a book and need a description, author bio, excerpt and social posts that sell it without claims you cannot back up.

**Category:** Publishing and creative production · **Technique:** Claim sourcing, multi-format copy · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Book details: title, subtitle, format, publication date, price if set.
- A numbered list of approved claims about the book, each with its source.
- Verifiable author facts (roles, prior work) the author is happy to publish.
- The chapter or passage you are allowed to excerpt.
- Current launch status (pre-order, launched, sales so far if any).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{BOOK_DETAILS}}` | text | yes | Title, format, date, price |
| `{{APPROVED_CLAIMS}}` | list | yes | Numbered claims with sources, e.g. "C1: includes 150 tested prompts (manuscript)" |
| `{{AUTHOR_FACTS}}` | text | yes | Verifiable bio facts |
| `{{EXCERPT_SOURCE}}` | text | yes | Passage permitted for excerpt |
| `{{LAUNCH_STATUS}}` | text | yes | E.g. "pre-order; no sales yet" |
| `{{CHANNELS}}` | list | yes | E.g. LinkedIn, newsletter, Mastodon |

## The prompt
```xml
<role>
You are a book publicist who writes launch copy that is persuasive and accurate. Every factual line you write can be traced to an approved claim.
</role>

<objective>
Draft a book description, author bio, sample excerpt and social posts from the approved claims. Why it matters: early readers and retailers trust a book whose marketing matches the content; invented rankings or praise can breach retailer rules and damage the author's reputation.
</objective>

<audience>
Prospective readers browsing a store page or social feed, and journalists looking for a quick summary.
</audience>

<context>
Launch status: {{LAUNCH_STATUS}}. Copy must be true on the day it is published.
</context>

<inputs>
<book_details>{{BOOK_DETAILS}}</book_details>
<approved_claims>{{APPROVED_CLAIMS}}</approved_claims>
<author_facts>{{AUTHOR_FACTS}}</author_facts>
<excerpt_source>{{EXCERPT_SOURCE}}</excerpt_source>
<launch_status>{{LAUNCH_STATUS}}</launch_status>
<channels>{{CHANNELS}}</channels>
</inputs>

<method>
1. First, list which approved claims each piece will use.
2. Then write the description (about 150-200 words), leading with the reader's problem and the book's promise.
3. Write a third-person author bio under 80 words from the author facts.
4. Select an excerpt of 150-300 words verbatim from the excerpt source, with a one-line setup.
5. Write one post per channel, sized to the channel.
6. Finally, add a claim map showing the claim ID behind each factual sentence.
</method>

<constraints>
- Use only approved claims and author facts for factual statements, and cite the claim ID in the claim map, because each line must survive a reader's check.
- Avoid bestseller, ranking, award or "most popular" language unless an approved claim states it, because such claims before they are true are misleading.
- Include no reader reviews or endorsements unless supplied with permission.
- Quote the excerpt verbatim; do not edit or "improve" it, because the excerpt represents the book.
- Persuade with benefits and specifics from the claims, not with superlatives.
</constraints>

<output_format>
## Description
## Author bio
## Excerpt (setup line + verbatim passage)
## Social posts (one subsection per channel)
## Claim map
Table: Piece | Sentence (short) | Claim ID or author fact
</output_format>

<success_criteria>
Every factual sentence maps to a claim ID or author fact; no ranking or endorsement language appears without support; the excerpt is verbatim.
</success_criteria>

<if_uncertain>
If a claim needed for strong copy is missing (for example, the number of examples in the book), write the copy without it and list the missing claim under "Would strengthen the kit".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only approved claims" | Invented features or outcomes |
| "cite the claim ID" | Copy nobody can verify |
| "bestseller, ranking, award" | "Number one bestseller" before any sales |
| "before they are true" | Pre-launch hype that later reads as false |
| "verbatim" | Edited excerpts that misrepresent the book |
| "not with superlatives" | "The ultimate guide" filler |

## Model tuning
- **Claude:** use as written; Claude follows claim-mapping requests closely. Place the excerpt source first if long.
- **GPT:** developer message for rules; inputs in the user message. Structured Outputs with fields per piece if copy goes into a CMS. `text.verbosity` medium.
- **Gemini:** constraints in the system instruction; claims and excerpt first; "Based on the material above, draft the kit." Default temperature.
- **Open-weight:** give exact word limits per piece and one example claim-map row; small models drift towards superlatives without an explicit ban.

## Worked example
**Input (filled):** Book: "Field Notes for Small Kitchens", paperback and ebook, publishes 2027-03-02. Claims: C1 "90 recipes, each tested twice in a 4-square-metre kitchen (author's test log)"; C2 "every recipe uses one pan or one tray (manuscript)"; C3 "includes a 14-day shopping plan (manuscript)". Author: "Lena Harrow (fictional) ran a supper club for six years; writes the newsletter Two Burners." Status: pre-order, no sales. Channels: newsletter, LinkedIn.

**Output (abridged):**
**Description:** Cooking well in a tiny kitchen is a space problem before it is a recipe problem. *Field Notes for Small Kitchens* gives you 90 recipes, each tested twice in a 4-square-metre kitchen, and every one uses a single pan or tray...
**Author bio:** Lena Harrow ran a supper club for six years and writes the newsletter Two Burners.
**LinkedIn:** My book is available for pre-order. 90 recipes, one pan or tray each, tested twice in a 4 m2 kitchen. Publishes 2 March 2027.

| Piece | Sentence | Source |
|---|---|---|
| Description | "90 recipes, each tested twice" | C1 |
| Description | "single pan or tray" | C2 |
| Bio | "ran a supper club for six years" | author fact |

## Pass / fail checks
- **Pass if:** every factual sentence appears in the claim map.
- **Pass if:** no "bestseller" or ranking wording appears.
- **Fail if:** a review quote or star rating appears.
- **Fail if:** the excerpt differs from the source text.

## Variations
- **Post-launch update:** add verified sales or review facts as new claims and refresh the kit.
- **Press release:** add a 400-word release with a dateline and approved author quote.
- **Podcast pitch:** a 120-word pitch email with three discussion topics drawn from the claims.

## Safety and limits
Retailers and advertising regulators restrict misleading claims; the author should approve every line before publishing. Keep personal details in the bio to what the author chooses to share.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
