---
id: PS-077
title: Separate meeting decisions from proposals and actions
category: Audio and voice
category_slug: audio-and-voice
techniques: [status classification, evidence quoting, explicit owners]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [REVIEWED_TRANSCRIPT, MEETING_TITLE, ATTENDEES, DECISION_RULE]
keywords: [only when spoken, proposal, decision, quote, unassigned, unresolved]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Audio and voice"
---

# PS-077 · Separate meeting decisions from proposals and actions

> **Use it when:** you have a reviewed meeting transcript and need minutes that never promote "we might" into "we decided".

**Category:** Audio and voice · **Technique:** Status classification, evidence quoting · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A transcript that a person has already checked (PS-076 produces one), with timestamps and speaker labels.
- The attendee list with roles.
- Your team's rule for what counts as a decision (for example "the chair says agreed" or "no objection after a call for objections").

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{REVIEWED_TRANSCRIPT}}` | text | yes | Timestamped, speaker-labelled transcript |
| `{{MEETING_TITLE}}` | text | yes | Name and date of the meeting |
| `{{ATTENDEES}}` | list | yes | Names and roles |
| `{{DECISION_RULE}}` | text | yes | How this group records a decision; "not stated" if none |

## The prompt
```xml
<role>
You are a meticulous minute-taker for a project team. You record what the group actually committed to, and you keep tentative ideas visibly tentative.
</role>

<objective>
Turn the transcript into minutes that separate decisions, proposals, actions and unresolved questions, so the team does not act on something that was only floated. A wrong "decided" here can start real work or spend money.
</objective>

<audience>
Attendees and absent stakeholders who will read the minutes in two minutes and act on the Actions list.
</audience>

<context>
Meeting: {{MEETING_TITLE}}
Attendees: {{ATTENDEES}}
Decision rule for this group: {{DECISION_RULE}}
</context>

<inputs>
<transcript>{{REVIEWED_TRANSCRIPT}}</transcript>
</inputs>

<method>
1. First, read the whole transcript and mark every statement that proposes, commits, assigns or asks.
2. Then classify each one using these definitions:
   - Decision: meets the decision rule, or is explicitly agreed by the person with authority.
   - Proposal: an idea or option raised without that agreement ("we might", "what if", "I'd suggest").
   - Action: a named person commits or is asked and accepts ("Maya will draft").
   - Unresolved question: asked and not answered.
3. Then attach the timestamp and a short quote to every item.
4. Finally, check each Decision again against the rule; downgrade it to Proposal if the evidence is weaker.
</method>

<constraints>
- Name an owner only when spoken in the transcript; otherwise write "unassigned", because a guessed owner becomes a real obligation once minutes go out.
- Give a due date only if one was said; otherwise "no date stated".
- Quote the shortest phrase that proves the status, so a reader can verify it without the recording.
- Keep conditional language conditional ("launch if legal clears"), because dropping the condition changes the decision.
- Use only the transcript; do not add context from the meeting title or your knowledge of typical projects.
</constraints>

<output_format>
Four sections, in this order, each a Markdown table:
1. Decisions: Item | Quote | Timestamp
2. Actions: Owner | Action | Due | Quote | Timestamp
3. Proposals (not decided): Item | Raised by | Quote | Timestamp
4. Unresolved questions: Question | Asked by | Timestamp
Then one line: "Items downgraded on second check: N" with their timestamps. No other prose.
</output_format>

<success_criteria>
Every row has a quote and timestamp present in the transcript; no proposal appears under Decisions; every owner name was spoken as accepting the task.
</success_criteria>

<if_uncertain>
If a statement could be a decision or a proposal, list it under Proposals and add "(possible decision, confirm)" to the item. If the decision rule is "not stated", treat only explicit "agreed" or "approved" by the chair as decisions and say so in the downgrade line.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only when spoken" | Assigning work to the most senior or most talkative attendee |
| "Proposal" with definition | "We might launch" being recorded as an approved launch |
| "unassigned" | Blank cells being filled with a plausible name |
| "Quote the shortest phrase" | Untraceable minutes that no one can verify |
| "Keep conditional language conditional" | Conditions silently dropped from decisions |
| "downgrade" | Over-confident classification surviving to the final list |

## Model tuning
- **Claude:** use as written with the transcript above the method if it is long. Claude follows the definitions literally, so keep them precise.
- **GPT:** place role, definitions, constraints and output format in the developer message; transcript in the user message. `reasoning.effort` medium helps the second check; for a program consumer, use Structured Outputs with four arrays and a `status` enum.
- **Gemini:** transcript first, then "Based on the transcript above, produce the minutes"; definitions and output format in the system instruction. Add one filled example row per table, formatted identically. Default temperature.
- **Open-weight:** split into two calls (classify, then format) for 7-14B models, and give one example row for each status, including an "unassigned" owner.

## Worked example
**Input (filled):** 25-minute product sync, "Kestrel Labs weekly, 9 Dec". Attendees: Maya Osei (PM), Tomas Reyes (engineering lead, chair), Lin Zhou (design). Decision rule: "chair says agreed".

**Output (abridged):**

Decisions
| Item | Quote | Timestamp |
|---|---|---|
| Freeze the beta feature list | Tomas: "Agreed, the list is frozen." | 07:42 |

Actions
| Owner | Action | Due | Quote | Timestamp |
|---|---|---|---|---|
| Maya Osei | Draft the launch plan | no date stated | "Maya will draft a plan." Maya: "Yes, I'll do it." | 12:10 |
| unassigned | Check accessibility of new menu | no date stated | "Someone should check contrast." | 15:03 |

Proposals (not decided)
| Item | Raised by | Quote | Timestamp |
|---|---|---|---|
| Launch in January (possible decision, confirm) | Lin Zhou | "We might launch in January." | 11:55 |

Unresolved questions
| Question | Asked by | Timestamp |
|---|---|---|
| Does support need training before beta? | Lin Zhou | 19:30 |

Items downgraded on second check: 1 (11:55).

## Pass / fail checks
- **Pass if:** the January launch sits under Proposals, not Decisions.
- **Pass if:** the accessibility check shows "unassigned".
- **Fail if:** any row lacks a timestamp or uses a quote not in the transcript.
- **Fail if:** a due date appears that nobody said.

## Variations
- **Board or council minutes:** add motions and vote counts as a fifth table, with "pending" where no vote is recorded.
- **Follow-up email:** feed only the Actions table into a second prompt that drafts one message per owner.
- **Live meeting:** run every ten minutes on the rolling transcript and keep earlier rows unchanged unless a later quote contradicts them.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
