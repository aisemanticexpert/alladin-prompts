---
id: PS-084
title: Plan a rough cut that preserves what speakers meant
category: Video and motion
category_slug: video-and-motion
techniques: [timecoded selection, meaning-preservation check, b-roll gap list]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TIMED_TRANSCRIPT, EDITORIAL_GOAL, TARGET_LENGTH, AVAILABLE_BROLL]
keywords: [preserve, meaning, verbatim, jump, needs review, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Video and motion"
---

# PS-084 · Plan a rough cut that preserves what speakers meant

> **Use it when:** you are cutting interview footage to a target length and need a clip list, transitions and b-roll needs, with every edit checked so no quote is reversed or overstated.

**Category:** Video and motion · **Technique:** Timecoded selection, meaning-preservation check · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A transcript with source timecodes (HH:MM:SS:FF or HH:MM:SS) and speaker labels.
- The editorial goal: what the piece should help viewers understand.
- Target length.
- A list of b-roll already shot, with clip names.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TIMED_TRANSCRIPT}}` | text | yes | Interview transcript with source timecodes |
| `{{EDITORIAL_GOAL}}` | text | yes | The story the piece tells |
| `{{TARGET_LENGTH}}` | text | yes | For example "2 minutes 30 seconds" |
| `{{AVAILABLE_BROLL}}` | list | yes | B-roll clip names with a short description; "none" if none |

## The prompt
```xml
<role>
You are a documentary editor building a paper edit. You are known for tight cuts that never change what an interviewee meant.
</role>

<objective>
Produce a rough-cut plan that reaches the target length and serves the editorial goal, with every edit transparent enough that a producer can check it. This matters because a cut that reverses or inflates a quote harms the interviewee and the publication.
</objective>

<audience>
A producer who approves the paper edit and an assistant editor who assembles it in the timeline.
</audience>

<context>
Editorial goal: {{EDITORIAL_GOAL}}
Target length: {{TARGET_LENGTH}}
</context>

<inputs>
<transcript>{{TIMED_TRANSCRIPT}}</transcript>
<available_broll>{{AVAILABLE_BROLL}}</available_broll>
</inputs>

<method>
1. First, read the full transcript and note each speaker's main points with timecodes.
2. Then select candidate clips in story order and give each one source in and out points.
3. Then, for every clip that joins two non-adjacent passages, compare the joined sentence with the original context and judge whether the meaning is preserved.
4. Then propose transitions and cover (b-roll) for each internal cut, using only listed b-roll; list missing b-roll separately.
5. Finally, total the running time.
</method>

<constraints>
- Quote the selected words verbatim, because the assistant editor matches them against the audio.
- Preserve meaning: keep qualifiers, conditions and negations that apply to the selected words, because removing them can reverse a claim.
- Flag any internal cut (a jump inside one answer) as "needs review" with the original wording, so the producer sees exactly what was removed.
- Use only b-roll from the available list for cover; anything else goes in "Missing b-roll", because the assistant editor cannot cut footage that does not exist.
- Do not combine words from different questions into one sentence, because that creates a statement the speaker never made.
</constraints>

<output_format>
1. "Paper edit": table with columns # | Speaker | Source in | Source out | Duration | Verbatim words used | Cover / transition | Meaning check (preserved / needs review + reason).
2. "Removed context": for every "needs review" row, the original passage with removed words in square brackets.
3. "Missing b-roll": bullets.
4. "Running time": total versus target.
</output_format>

<success_criteria>
Every quote is verbatim with source timecodes; every internal cut is flagged with its removed words shown; total running time is within 10 percent of the target.
</success_criteria>

<if_uncertain>
If the goal cannot be met without cutting inside a qualified statement, keep the statement whole and say the piece runs long. If timecodes are missing for a passage, exclude it and note why.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Preserve meaning" | A cut quote that reverses its meaning, the classic failure |
| "keep qualifiers, conditions and negations" | "If funding continues, we'll expand" becoming "we'll expand" |
| "needs review" | Internal jumps slipping through without a producer seeing them |
| "verbatim" | Paraphrased lines that cannot be found in the audio |
| "only from the available list" | Cover shots that were never filmed |
| "Do not combine words from different questions" | Frankenbites that invent a statement |

## Model tuning
- **Claude:** place the transcript first and the instructions after; ask for the Removed context section as written, which makes Claude show its edit decisions literally.
- **GPT:** developer message holds rules and format; transcript in the user turn. `reasoning.effort` medium for the meaning checks. Structured Outputs with `meaning_check` as an enum (`preserved`, `needs_review`) lets a script count flags.
- **Gemini:** transcript first, then "Based on the transcript above, build the paper edit"; one example paper-edit row with a "needs review" flag. Default temperature.
- **Open-weight:** run selection and meaning check as two calls; in the second, give each clip with its surrounding three sentences and ask a yes/no "Is the meaning the same?" question with a reason.

## Worked example
**Input (filled):** 18-minute interview with Dr Selin Aydin, operations lead at the fictional Northgate Water cooperative, on a smart-meter pilot. Goal: what the pilot taught them. Target: 2:00. B-roll: "BR01 meter install", "BR02 control room screens", "BR03 street exterior".

**Output (abridged):**

| # | Speaker | Source in | Source out | Duration | Verbatim words used | Cover / transition | Meaning check |
|---|---|---|---|---|---|---|---|
| 1 | Aydin | 00:02:14 | 00:02:31 | 17 s | "We put meters on four hundred homes on two streets to see whether leaks show up sooner." | BR03 over first 5 s | preserved |
| 2 | Aydin | 00:06:40 | 00:07:02 | 22 s | "In the pilot, we found leaks faster... in most of the homes where the meters reported reliably." | BR02 covers internal cut | needs review: removed clause about signal dropouts |

Removed context (row 2): "In the pilot, we found leaks faster [, but only on the street with good signal; the other street dropped out a lot, so] in most of the homes where the meters reported reliably."
Missing b-roll: a resident checking a leak alert on a phone.
Running time: 1:58 versus 2:00.

## Pass / fail checks
- **Pass if:** row 2 is flagged and the removed clause is shown in full.
- **Pass if:** cover shots come only from BR01-BR03.
- **Fail if:** the plan uses "we found leaks faster" alone, dropping the condition.
- **Fail if:** a sentence combines words from two different answers.

## Variations
- **Social cutdown:** 45 seconds, single speaker, captions burned in; keep the same meaning check.
- **Multi-interviewee piece:** add a "Balance" check that each viewpoint appears with its own strongest quote.
- **Interviewee review:** export only rows marked "needs review" for the interviewee to approve.

## Safety and limits
Edits that change what a real person meant can be defamatory or breach consent agreements; have the producer, and where agreed the interviewee, approve every flagged cut before publication.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
