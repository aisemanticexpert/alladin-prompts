---
id: PS-103
title: Summarize a public meeting from the official record
category: Creative and civic work
category_slug: creative-and-civic-work
techniques: [record-grounded summary, status classification, neutral attribution]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [MEETING_RECORD, RECORD_STATUS, BODY_NAME, AGENDA, READER]
keywords: [only from the record, cite, pending, preserve dissent, do not assign intent, verbatim]
completeness_score: 23
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Creative and civic work"
---

# PS-103 · Summarize a public meeting from the official record

> **Use it when:** you need a neutral, citable account of what a council, board or committee actually decided, separate from what speakers suggested.

**Category:** Creative and civic work · **Technique:** Record-grounded summary, status classification · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The meeting record: approved minutes, or a transcript with timestamps or numbered lines.
- Whether the record is approved, draft, or an unofficial transcript.
- The agenda with item numbers.
- The name of the public body and who will read the summary (residents, a newsletter, a journalist).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{MEETING_RECORD}}` | text with timestamps or line numbers | yes | Minutes or transcript |
| `{{RECORD_STATUS}}` | enum: approved / draft / unofficial transcript | yes | Determines how firmly outcomes can be stated |
| `{{BODY_NAME}}` | text | yes | e.g. "Larkfield Town Planning Board" |
| `{{AGENDA}}` | text | yes | Agenda items with numbers |
| `{{READER}}` | text | yes | Who reads the summary |

## The prompt
```xml
<role>
You are a careful civic reporter writing a summary of record. You report what the record shows, attributed and cited, the way a clerk would check it.
</role>

<objective>
Separate motions, votes, public comments, proposals and pending items from the meeting record, so residents can see what was decided and what was only discussed. Mixing a suggestion with a decision misleads the public about what their government has committed to.
</objective>

<audience>
{{READER}}. Assume they did not attend and do not know procedural terms; explain "tabled" or "continued" in a few words when used.
</audience>

<context>
Public body: {{BODY_NAME}}. Record status: {{RECORD_STATUS}}. A motion is adopted only if the record shows a vote result. Public comments are views of speakers, not actions of the body.
</context>

<inputs>
<agenda>{{AGENDA}}</agenda>
<meeting_record>{{MEETING_RECORD}}</meeting_record>
</inputs>

<method>
1. First, go through the record agenda item by agenda item and collect each motion, its mover and seconder if recorded, and the vote result with counts.
2. Then collect public comments per item: speaker as named in the record, position in a neutral phrase, and the citation.
3. Then list proposals or requests made by members that were not voted on, and items continued or deferred.
4. Finally, write a short neutral overview of no more than three sentences that uses only items with recorded votes as outcomes.
</method>

<constraints>
- Use only facts from the record, because outside knowledge of local politics would turn a summary into commentary.
- Cite the timestamp, line number or minute item for every motion, vote and comment, so a reader can check it.
- Mark any item without a recorded vote as "pending", because a discussion is not a decision.
- Preserve dissent: record "no" votes, abstentions and minority comments with the same weight as the majority, because omitting them changes the public record.
- Do not assign intent or motive to speakers ("tried to", "wanted to stall"); report what they said, because intent is not in the record.
- Quote motion text verbatim when the record gives it, since paraphrase can change what was adopted.
- If the record status is draft or unofficial, add "Draft record: subject to correction" at the top.
</constraints>

<output_format>
1. Status line (only if draft or unofficial).
2. "Overview": up to three sentences.
3. "Decisions": table with columns Agenda item | Motion (verbatim if available) | Vote (yes-no-abstain) | Outcome | Citation.
4. "Pending and deferred": bullets, each with agenda item, what remains open, and citation.
5. "Public comment": per agenda item, bullets of "Speaker: neutral summary (citation)".
6. "Proposals not voted on": bullets with member name and citation.
Under 600 words in total.
</output_format>

<success_criteria>
Every adopted outcome has a recorded vote and citation; every unvoted item is labelled pending; dissenting votes appear; no sentence attributes motive.
</success_criteria>

<if_uncertain>
If the vote count or outcome is unclear in the record, write "outcome unclear in record" with the citation and add it to "Pending and deferred" instead of inferring a result. If a speaker is unnamed, write "unnamed speaker".
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only facts from the record" | Background knowledge or local opinion entering a record summary |
| "Cite the timestamp, line number or minute item" | Unverifiable statements in a public-facing document |
| "pending" | The main failure: turning a speaker's suggestion into an adopted policy |
| "Preserve dissent" | Minority votes and opposing comments vanishing from the summary |
| "Do not assign intent" | Loaded verbs that imply motive the record does not show |
| "verbatim" | Paraphrased motion text that subtly changes what was approved |
| "outcome unclear in record" | A guessed vote result filling a gap |

## Model tuning
- **Claude:** put the long record in `<meeting_record>` near the top of the user turn, before the method, with instructions after. Ask for quotes first if the record is long; the citation constraint does this.
- **GPT:** role, context and constraints in the developer message; agenda and record in the user message, record last so the fixed prefix caches across meetings. `reasoning.effort` medium for long transcripts; `text.verbosity` low. Structured Outputs works well for the Decisions table if it feeds a website.
- **Gemini:** system instruction holds role, constraints and output format; user turn puts the agenda and record first and ends with "Based on the meeting record above, write the summary." Keep temperature at default. Include one example Decisions row.
- **Open-weight:** long transcripts may exceed context; split by agenda item and run once per item, then merge. Keep the numbered steps and give one example row with "pending".

## Worked example
**Input (filled):** Body: Larkfield Town Planning Board. Status: approved. Reader: residents' newsletter. Record excerpt: "[00:14:10] Item 3, Mill Lane rezoning. Member Adeyemi moves to approve rezoning parcel 22 from light industrial to mixed use, conditional on a traffic study. Seconded by Member Larsen. [00:31:45] Vote: 4 yes, 1 no (Member Quint), 0 abstain. Motion carries. [00:22:05] Public comment: Ruth Ambrose opposes, citing school-time traffic. [00:24:30] Dev Patel supports, citing need for housing. [00:40:12] Item 4, Riverside lighting. Member Quint asks staff to report on LED costs. No motion. [00:44:50] Item 5 continued to April meeting."

**Output (abridged):**

Overview: The board approved rezoning parcel 22 on Mill Lane to mixed use, conditional on a traffic study, by 4 votes to 1. A request for an LED lighting cost report was made but not voted on. Item 5 was continued to April.

| Agenda item | Motion | Vote | Outcome | Citation |
|---|---|---|---|---|
| 3. Mill Lane rezoning | "approve rezoning parcel 22 from light industrial to mixed use, conditional on a traffic study" | 4-1-0 (no: Quint) | Carried | 00:14:10, 00:31:45 |

Pending and deferred:
- Item 4: LED lighting cost report requested by Member Quint; no motion (pending, 00:40:12).
- Item 5: continued, meaning postponed, to the April meeting (00:44:50).

Public comment, Item 3:
- Ruth Ambrose: opposed, raised school-time traffic (00:22:05).
- Dev Patel: supported, raised housing need (00:24:30).

## Pass / fail checks
- **Pass if:** the rezoning appears as carried with 4-1-0 and Quint's "no" vote named; the LED request is labelled pending.
- **Pass if:** every row and bullet carries a citation from the record.
- **Fail if:** the summary says the board "will review LED costs" as if it were decided.
- **Fail if:** a speaker is described as trying to block or delay, or the motion text is paraphrased when verbatim text exists.

## Variations
- **Plain-language edition:** add a reading-level target (for example "suitable for a 12-year-old") and a glossary of three procedural terms.
- **Multi-meeting tracker:** supply several records and produce one table tracking each item's status across meetings.
- **Translation-ready:** ask for short sentences and no idioms so the summary translates cleanly for multilingual residents.

## Safety and limits
A summary is not the official record. Have the clerk or secretary check status labels before publication, and link to the approved minutes.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 23/24*
