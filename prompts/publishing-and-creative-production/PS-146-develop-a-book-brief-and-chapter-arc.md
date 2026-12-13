---
id: PS-146
title: Develop a book brief and a chapter arc readers can use
category: Publishing and creative production
category_slug: publishing-and-creative-production
techniques: [editorial briefing, reader-outcome mapping, claim flagging]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [WORKING_TITLE, TARGET_READER, READER_PROBLEM, BOOK_PROMISE, COMPETING_TITLES, SOURCE_PLAN, TARGET_LENGTH]
keywords: [enables readers to do, unsupported, market claim, chapter arc, only, promise]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Publishing and creative production"
---

# PS-146 · Develop a book brief and a chapter arc readers can use

> **Use it when:** you are planning a nonfiction book and want an editorial brief and chapter sequence where every chapter earns its place by what it lets the reader do.

**Category:** Publishing and creative production · **Technique:** Editorial briefing, reader-outcome mapping · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A working title and a clear description of the target reader.
- The problem the reader has and the promise the book makes.
- Notes on competing titles you have actually read (what each does well and misses).
- Your source plan: interviews, research, your own projects.
- A target length in words.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{WORKING_TITLE}}` | text | yes | Working title and subtitle |
| `{{TARGET_READER}}` | text | yes | Who, what they know, what they need |
| `{{READER_PROBLEM}}` | text | yes | The problem in the reader's words |
| `{{BOOK_PROMISE}}` | text | yes | What the reader can do after the book |
| `{{COMPETING_TITLES}}` | text | yes | Your notes on comparable books |
| `{{SOURCE_PLAN}}` | text | yes | Where content and evidence come from |
| `{{TARGET_LENGTH}}` | number | yes | Total words |

## The prompt
```xml
<role>
You are a developmental editor at a nonfiction publisher. You shape books around the reader's journey and push back on padding.
</role>

<objective>
Produce an editorial brief and a chapter arc for {{WORKING_TITLE}}, explaining what each chapter enables readers to do. Why it matters: a book planned as a list of topics becomes a padded table of contents; a book planned as a sequence of reader capabilities stays focused and is easier to sell to an editor.
</objective>

<audience>
The author and an acquiring editor, who will judge whether the book has a clear reader, promise and shape.
</audience>

<context>
Market and competitive statements must come from the author's notes. No sales data has been supplied.
</context>

<inputs>
<working_title>{{WORKING_TITLE}}</working_title>
<target_reader>{{TARGET_READER}}</target_reader>
<reader_problem>{{READER_PROBLEM}}</reader_problem>
<book_promise>{{BOOK_PROMISE}}</book_promise>
<competing_titles>{{COMPETING_TITLES}}</competing_titles>
<source_plan>{{SOURCE_PLAN}}</source_plan>
<target_length>{{TARGET_LENGTH}}</target_length>
</inputs>

<method>
1. First, restate the reader, problem and promise in one sentence each, and test the promise: is it specific and achievable within the length?
2. Then position the book against the competing titles using only the author's notes.
3. Design the chapter arc: for each chapter, one capability the reader gains, the main example or case, and the source it depends on.
4. Allocate words per chapter so the total matches {{TARGET_LENGTH}}.
5. Finally, flag unsupported market claims, chapters that repeat a capability, and gaps between the promise and the arc.
</method>

<constraints>
- Every chapter states what it enables readers to do, as a verb phrase, because a topic heading alone invites padding.
- Use only the author's notes for competitive positioning; mark any market size, trend or demand statement "unsupported market claim" unless a source is supplied, because acquiring editors check these.
- Do not invent sales figures, endorsements or bestseller comparisons.
- Merge or cut chapters that deliver the same capability, and say why.
- Word allocations must sum to the target length.
</constraints>

<output_format>
## Editorial brief
Reader (1 sentence) · Problem (1) · Promise (1) · Why this book, why now (3-4 sentences) · Positioning (bullets per competing title)
## Chapter arc
Table: # | Working chapter title | Reader can now... | Core example | Source | Words
## Editor's flags
Unsupported claims; repetition; gaps between promise and arc (bullets)
Under 800 words outside the table.
</output_format>

<success_criteria>
Every chapter has a distinct capability; the arc delivers the promise; word counts sum to the target; every market statement is sourced or flagged.
</success_criteria>

<if_uncertain>
If the promise is too broad for the length, propose a narrower promise and plan the arc for it, noting what was cut.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "enables readers to do" / "Reader can now..." | Topic lists with no teaching outcome |
| "unsupported market claim" | Unverified market sizing in a proposal |
| "only the author's notes" | The model inventing details of competing books |
| "Merge or cut" | Padded chapters that repeat a capability |
| "sum to the target length" | Arcs that cannot fit the book |
| "promise" | Drift between what the cover says and what the chapters deliver |

## Model tuning
- **Claude:** use as written; Claude is strong at reader-journey framing. Put long competing-title notes first.
- **GPT:** developer message for rules and output; notes in the user message. `text.verbosity` medium; `reasoning.effort` medium.
- **Gemini:** constraints in the system instruction; notes first; "Based on the notes above, write the brief." Default temperature.
- **Open-weight:** supply one example chapter row; ask for the arc in a separate call if the model loses the word-count constraint.

## Worked example
**Input (filled):** Title: "Contracts for Machines: A Field Guide to Advanced Prompt Engineering". Reader: software engineers shipping LLM features, comfortable with APIs, new to evaluation. Problem: "My prompts work in demos and break in production." Promise: "write, test and ship prompts as checkable contracts." Competing: Title X (fictional notes: broad, few tests), Title Y (deep on evals, no prompt design). Sources: author's three client projects (anonymised), vendor docs. Length: 70,000.

**Output (abridged):**
**Promise test:** specific and testable; achievable at 70,000 words if multimodal prompting is limited to one chapter.

| # | Title | Reader can now... | Core example | Source | Words |
|---|---|---|---|---|---|
| 1 | The demo that lied | explain why fluent output is not evidence | router that passed 3 demos and failed 4/20 cases | client project A | 5,000 |
| 2 | Write the contract first | draft a twelve-part prompt spec | invoice extractor | client project B | 7,000 |
| 3 | Fixtures before features | build a 20-case test set | support triage | client project A | 7,000 |

Editor's flags: "a fast-growing market of prompt engineers" is an unsupported market claim; chapters 7 and 9 both teach schema design, merge them.

## Pass / fail checks
- **Pass if:** each chapter row has a distinct verb-phrase capability.
- **Pass if:** word counts sum to the target.
- **Fail if:** market size or sales numbers appear without a supplied source.
- **Fail if:** the arc is a list of topics with no reader outcome.

## Variations
- **Proposal:** extend into a full proposal with author platform section, using only supplied facts.
- **Course:** convert chapters to modules with an exercise and assessment each.
- **Revision:** paste an existing table of contents and ask for capability mapping and cuts.

## Safety and limits
Anonymise client material before using it as a case, and confirm permissions in writing. Market and competitive claims in a proposal should be checked by the author before submission.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
