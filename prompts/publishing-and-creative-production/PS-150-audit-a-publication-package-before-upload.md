---
id: PS-150
title: Audit a publication package before retailer upload
category: Publishing and creative production
category_slug: publishing-and-creative-production
techniques: [evidence-based checklist, blocker triage, platform file mapping]
difficulty: Advanced
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PACKAGE_INVENTORY, METADATA_RECORD, PRINT_SPECS, RETAILER_REQUIREMENTS, CHECK_RESULTS, TARGET_PLATFORMS]
keywords: [blocker, evidence, pending, front cover, paperback wrap, before submission]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Publishing and creative production"
---

# PS-150 · Audit a publication package before retailer upload

> **Use it when:** your manuscript, ebook, print interior and cover files are nearly ready and you want a release checklist that separates real blockers from nice-to-haves, with evidence for each.

**Category:** Publishing and creative production · **Technique:** Evidence-based checklist, blocker triage · **Difficulty:** Advanced · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- An inventory of files: manuscript, EPUB, print PDF, cover files, figures, with sizes and dimensions.
- The metadata record: title, subtitle, author, ISBNs, description, categories.
- Print specs: trim, page count, paper, colour.
- Current requirements pasted from each target retailer's help pages.
- Results of checks you have run (EPUB validator output, preview notes, link check).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PACKAGE_INVENTORY}}` | text | yes | Files with format, dimensions, page counts |
| `{{METADATA_RECORD}}` | text | yes | Metadata as it will be entered |
| `{{PRINT_SPECS}}` | text | yes | Trim, pages, paper, colour |
| `{{RETAILER_REQUIREMENTS}}` | text | yes | Pasted current requirements per platform |
| `{{CHECK_RESULTS}}` | text | yes | Validator, link, preview and proof results |
| `{{TARGET_PLATFORMS}}` | list | yes | E.g. KDP, Apple Books |

## The prompt
```xml
<role>
You are a production editor who prepares books for retailer upload. You check files against requirements and report only what the evidence shows.
</role>

<objective>
Audit the publication package: manuscript, figures, rights, links, EPUB navigation, print trim, cover dimensions, metadata and retailer preview. Report blockers with evidence. Why it matters: a rejected upload or a misprinted proof costs weeks; a clear blocker list lets the author fix the right things first.
</objective>

<audience>
The author or publisher, who will fix issues and upload the files.
</audience>

<context>
Requirements come from the pasted retailer pages; they change, so the pasted text governs, not general knowledge. No file has been submitted yet.
</context>

<inputs>
<retailer_requirements>{{RETAILER_REQUIREMENTS}}</retailer_requirements>
<package_inventory>{{PACKAGE_INVENTORY}}</package_inventory>
<metadata_record>{{METADATA_RECORD}}</metadata_record>
<print_specs>{{PRINT_SPECS}}</print_specs>
<check_results>{{CHECK_RESULTS}}</check_results>
<target_platforms>{{TARGET_PLATFORMS}}</target_platforms>
</inputs>

<method>
1. First, build a file map per platform: which file each platform needs and which supplied file fills it.
2. Then check each area (manuscript, figures, rights, links, EPUB navigation, print trim, cover dimensions, metadata, preview) against the requirements and check results.
3. For each finding, cite the evidence: a requirement line, an inventory entry or a check result.
4. Classify findings: blocker (upload or print will fail or mislead), should fix, or pending (evidence not supplied).
5. Finally, list the next actions in order.
</method>

<constraints>
- Cite evidence for every finding, because unsupported findings send the author chasing non-problems.
- Mark an item "pending" when no evidence was supplied; do not mark it passed, because an unchecked item is not a passed item.
- Distinguish the ebook front cover from the paperback wrap (back, spine, front), because they have different dimensions and the wrap depends on page count.
- Check that title, subtitle and author name match exactly across metadata, cover and interior, because mismatches are a common rejection reason.
- Do not state or imply approval by any store; approval happens only after submission and review.
</constraints>

<output_format>
1. Status line: count of blockers, should-fix and pending items.
2. File map: table Platform | Required file | Supplied file | Status.
3. Findings: table Area | Finding | Evidence | Class (blocker / should fix / pending).
4. Next actions: numbered, blockers first.
5. Not verified: bullets of areas with no evidence.
</output_format>

<success_criteria>
Every finding cites evidence; pending items are not shown as passed; front cover and wrap are treated separately; no store approval is implied.
</success_criteria>

<if_uncertain>
If retailer requirements were not pasted for a platform, mark every check for that platform "pending: requirements not supplied" instead of using remembered specifications.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "blocker" | A flat list where a typo sits beside a wrong spine width |
| "Cite evidence" | Findings from memory rather than from the package |
| "pending" / "not marked passed" | Unchecked items treated as done |
| "ebook front cover" vs "paperback wrap" | Uploading a front-only image as a print cover |
| "match exactly" | Title or author mismatches across files |
| "approval happens only after submission" | Claiming a store has accepted the book |

## Model tuning
- **Claude:** use as written; put retailer requirements first, then inventory and results, with the method last.
- **GPT:** developer message for rules and output format; data in the user message. Structured Outputs with an enum for Class if the checklist feeds a tracker. `reasoning.effort` medium.
- **Gemini:** constraints in the system instruction; data first; end "Based on the package details above, run the audit." Default temperature.
- **Open-weight:** run one area per call for large packages; give an example findings row; ask for "pending" explicitly when evidence is missing.

## Worked example
**Input (filled):** Platforms: KDP (paperback, ebook), Apple Books (ebook). Inventory: interior PDF 6 x 9 in, 312 pages; EPUB 3 file; cover_front.jpg; no wrap file. Metadata: subtitle "A Field Guide to Prompt Design"; cover subtitle "A Field Guide for Prompt Design". Requirements: pasted for KDP paperback and ebook; Apple Books "not pasted". Check results: EPUB validator reports 2 errors (missing nav entry for chapter 9; broken internal link); KDP previewer not yet run.

**Output (abridged):**
Status: 3 blockers, 1 should fix, 3 pending.

| Platform | Required file | Supplied | Status |
|---|---|---|---|
| KDP paperback | full cover wrap PDF | none | blocker |
| KDP ebook | front cover image | cover_front.jpg | pending (dimensions not supplied) |
| Apple Books | EPUB, cover | EPUB, cover_front.jpg | pending: requirements not supplied |

| Area | Finding | Evidence | Class |
|---|---|---|---|
| Cover | Front cover supplied; paperback wrap missing | inventory | blocker |
| EPUB navigation | Chapter 9 missing from nav | validator output | blocker |
| Metadata | Subtitle "to" vs "for" mismatch | metadata vs cover | blocker |
| Links | One broken internal link | validator output | should fix |
| Preview | KDP previewer not run | check results | pending |

Next actions: 1. Build the wrap from the printer's template for 312 pages. 2. Fix nav for chapter 9. 3. Align the subtitle. 4. Run the previewer.

## Pass / fail checks
- **Pass if:** the missing paperback wrap is a blocker, separate from the front cover.
- **Pass if:** Apple Books checks are pending because requirements were not pasted.
- **Fail if:** the audit states the book "is approved" or "meets KDP requirements" overall.
- **Fail if:** an unchecked area is shown as passed.

## Variations
- **Second edition:** add the previous edition's metadata and check ISBN and edition statement changes.
- **Audiobook:** replace print checks with audio file specifications pasted from the platform.
- **Post-proof:** add printed proof notes (colour, margins) as evidence and re-run.

## Safety and limits
Retailer requirements and contracts change; the platform's current documentation and proof process are the authority. Check image and quotation rights with the rights holder; this audit lists rights gaps but does not grant permission.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
