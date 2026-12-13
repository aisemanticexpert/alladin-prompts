---
id: PS-011
title: Rewrite a policy update for frontline staff without losing meaning
category: Writing and communication
category_slug: writing-and-communication
techniques: [audience rewrite, meaning preservation, change log]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [SOURCE_TEXT, AUDIENCE_DESCRIPTION, READING_LEVEL, CHANNEL]
keywords: [preserve, every deadline and exception, change log, flag, cannot safely be simplified, exactly]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Writing and communication"
---

# PS-011 · Rewrite a policy update for frontline staff without losing meaning

> **Use it when:** a dense internal notice must reach people who will read it on a break or a phone, and every deadline, exception and obligation must survive the simplification.

**Category:** Writing and communication · **Technique:** Audience rewrite, meaning preservation, change log · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The approved source text, unchanged.
- A short description of the readers: role, shift pattern, first language if relevant.
- The target reading level (for example "about eighth grade") and where they will read it (noticeboard, SMS, app).
- The name of whoever can approve wording changes to legal or safety terms.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{SOURCE_TEXT}}` | text | yes | The approved policy update, verbatim |
| `{{AUDIENCE_DESCRIPTION}}` | text | yes | Who reads it and in what situation |
| `{{READING_LEVEL}}` | text | yes | Target level, for example "eighth grade" |
| `{{CHANNEL}}` | text | yes | Where it will appear, which sets length |

## The prompt
```xml
<role>
You are an internal communications editor who specialises in plain-language rewrites of policy, keeping legal and operational meaning intact.
</role>

<objective>
Rewrite the policy update so frontline staff can understand and act on it at a glance, while preserving every deadline, exception and obligation, because a missing exception in a simplified notice causes real mistakes on shift.
</objective>

<audience>
{{AUDIENCE_DESCRIPTION}}. Target reading level: {{READING_LEVEL}}. Channel: {{CHANNEL}}.
</audience>

<context>
The source text is approved; the rewrite will be checked by the policy owner against the change log before release.
</context>

<inputs>
<source_text>{{SOURCE_TEXT}}</source_text>
</inputs>

<method>
1. First, list every deadline, number, exception, obligation and named role in the source.
2. Then write the rewrite: short sentences, the action first, the reason second.
3. Then check the rewrite against your list and confirm each item is present with the same meaning.
4. Finally, write a change log of any place where meaning could have shifted, and flag terms that cannot safely be simplified.
</method>

<constraints>
- Preserve every deadline, number and exception exactly, because staff act on these literally.
- Keep defined legal or safety terms as written and explain them in brackets, since replacing them can change obligations.
- Add nothing that is not in the source (no new advice or examples presented as policy), so the notice stays approved.
- Use "you" and active verbs, so each reader knows what they must do.
</constraints>

<output_format>
1. "Rewrite": a headline under 10 words, then the notice, under 150 words, using up to 5 bullets for actions.
2. "Checklist": a table with columns Item from source, Present in rewrite (yes/no), Wording used.
3. "Change log": bullets for any possible shift in meaning, or "No meaning changes identified".
4. "Terms kept as written": bullets with the reason each could not be simplified.
</output_format>

<success_criteria>
Every item in the checklist reads "yes"; deadlines and numbers match the source exactly; no new obligations appear; the rewrite meets the length limit.
</success_criteria>

<if_uncertain>
If a sentence in the source is ambiguous, keep its original wording in the rewrite, mark it in the change log as "ambiguous in source", and suggest one question for the policy owner.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "preserve every deadline, number and exception exactly" | Dropping an exception to save words |
| "change log" | Silent meaning shifts the policy owner cannot review |
| "cannot safely be simplified" / "kept as written" | Replacing a legal term with a friendlier but different one |
| "Add nothing that is not in the source" | Helpful extra rules the policy never stated |
| "First ... Then ... Finally" | Rewriting before cataloguing what must survive |
| "under 150 words" | A "plain" version as long as the original |

## Model tuning
- **Claude:** use as written; Claude's prose mirrors the prompt's style, so the calm, plain instructions help the rewrite. Put a long source at the top of the user turn.
- **GPT:** developer message holds role, method, constraints and format; the source goes in the user message inside `<source_text>`. `text.verbosity="low"`; `reasoning.effort="medium"` for policies with many exceptions.
- **Gemini:** system instruction for constraints and output format; source first in the user turn, then "Based on the policy above, write the rewrite." Default temperature.
- **Open-weight:** numeric limits ("under 150 words", "up to 5 bullets") work better than "concise"; ask for the item list in step 1 as visible output so the model can check against it.

## Worked example
**Input (filled):** Source: "Effective 1 February 2027, all warehouse personnel must complete the revised Manual Handling module (MH-3) within 14 calendar days of their next scheduled shift. Personnel on approved leave are exempt until 7 days after return. Failure to complete MH-3 will result in suspension of forklift authorisation. Queries: Safety Office, ext. 4410." Audience: warehouse pickers and drivers, read on phones at shift start. Level: eighth grade. Channel: staff app notification.

**Output (abridged):**
**Rewrite:** New safety training: finish MH-3 in 14 days
- From 1 February 2027, complete the Manual Handling module MH-3.
- You have 14 calendar days from your next scheduled shift.
- On approved leave? You have until 7 days after you return.
- If you do not finish MH-3, your forklift authorisation (permission to drive a forklift) will be suspended.
- Questions: Safety Office, ext. 4410.

| Item from source | Present | Wording used |
|---|---|---|
| 1 February 2027 | yes | "From 1 February 2027" |
| 14 calendar days of next scheduled shift | yes | "14 calendar days from your next scheduled shift" |
| Leave exemption, 7 days after return | yes | "until 7 days after you return" |

**Change log:** "will result in suspension" became "will be suspended"; same meaning.
**Terms kept as written:** "forklift authorisation", a defined permission; explained in brackets.

## Pass / fail checks
- **Pass if:** the leave exception and both day counts appear exactly.
- **Pass if:** the checklist covers every item in the source.
- **Fail if:** the exception for staff on leave is missing.
- **Fail if:** the rewrite adds an instruction (for example "ask your manager for help") not in the source.

## Variations
- **Multilingual teams:** add `{{TARGET_LANGUAGE}}` and route the output through PS-015 for localisation review.
- **SMS version:** cap the rewrite at 300 characters and move exceptions to a linked full notice.
- **Manager briefing:** add a second rewrite for team leads that includes how to answer likely questions, using only the source.

## Safety and limits
Safety and HR policy changes should be approved by the policy owner or HR before release; this rewrite is a draft for that review.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
