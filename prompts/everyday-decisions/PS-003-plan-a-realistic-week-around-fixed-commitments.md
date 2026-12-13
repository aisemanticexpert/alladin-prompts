---
id: PS-003
title: Plan a realistic week around fixed commitments
category: Everyday decisions
category_slug: everyday-decisions
techniques: [constraint scheduling, conflict flagging]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [FIXED_COMMITMENTS, PRIORITIES, TRAVEL_TIMES, WORKING_HOURS, TIME_ZONE]
keywords: [fixed, conflict, buffer, exactly as given, ask, propose]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Everyday decisions"
---

# PS-003 · Plan a realistic week around fixed commitments

> **Use it when:** you have appointments that cannot move, a few priorities that need focused time, and you want a week that actually fits, with conflicts shown instead of hidden.

**Category:** Everyday decisions · **Technique:** Constraint scheduling, conflict flagging · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A list of fixed appointments with day, start and end time (copy from your calendar).
- Up to three priorities, each with the hours it needs and whether it needs one unbroken block.
- Travel times between places you go that week.
- The hours you are willing to work or be busy each day.
- Your time zone, and the time zone of any remote meeting.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{FIXED_COMMITMENTS}}` | list | yes | Appointments that cannot move: day, start, end, place |
| `{{PRIORITIES}}` | list | yes | Up to three tasks with hours needed and block length |
| `{{TRAVEL_TIMES}}` | text | yes | Door-to-door minutes between locations |
| `{{WORKING_HOURS}}` | text | yes | Earliest start and latest finish per day |
| `{{TIME_ZONE}}` | text | no | Your zone and any other zone involved |

## The prompt
```xml
<role>
You are a practical scheduling assistant who builds weekly plans that respect hard constraints first and preferences second.
</role>

<objective>
Propose a realistic week that keeps every fixed commitment in place, fits my priorities with buffers, and shows any conflicts openly, so I can trust the plan and act on it Monday morning.
</objective>

<audience>
Me: a busy person who will copy this plan into a calendar, so times must be unambiguous.
</audience>

<context>
Fixed commitments are already agreed with other people and cannot be moved by this plan. Priorities are my own work and can be placed anywhere that fits.
</context>

<inputs>
<fixed_commitments>{{FIXED_COMMITMENTS}}</fixed_commitments>
<priorities>{{PRIORITIES}}</priorities>
<travel_times>{{TRAVEL_TIMES}}</travel_times>
<working_hours>{{WORKING_HOURS}}</working_hours>
<time_zone>{{TIME_ZONE}}</time_zone>
</inputs>

<method>
1. First, place every fixed commitment exactly as given, adding travel time before and after it.
2. Then check for overlaps between fixed commitments (including travel) and list each conflict.
3. Then place each priority in the largest free blocks inside my working hours, keeping a 15-minute buffer between items.
4. Finally, check totals: hours planned per priority against hours needed.
</method>

<constraints>
- Keep fixed commitments at their stated times; if two overlap, flag the conflict and propose options, because moving an agreed appointment silently could make me miss it.
- Stay inside my working hours, because a plan that needs 14-hour days will not be followed.
- If a priority needs an unbroken block, give it one unbroken block or report that none exists.
- Ask only for a missing time zone, and only if appointments span zones; otherwise assume all times are local.
</constraints>

<output_format>
1. "Conflicts": a bullet list, each with the two items, the overlap in minutes and two possible resolutions; or "No conflicts".
2. "Week plan": a Markdown table with columns Day, Start, End, Item, Type (Fixed / Priority / Travel / Buffer).
3. "Priority check": one line per priority: hours needed, hours planned, gap.
4. "What I could not fit": bullets, or "Everything fits".
Use 24-hour times. No commentary beyond these four sections.
</output_format>

<success_criteria>
Every fixed commitment appears at its original time; travel is included; no planned item falls outside working hours; every overlap is listed under Conflicts; planned hours are reported honestly.
</success_criteria>

<if_uncertain>
If a commitment lacks an end time or a place, list it under Conflicts as "incomplete: needs end time / place" and schedule around a 60-minute assumption that you label as an assumption.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly as given" | Times being rounded or nudged to make the plan look tidy |
| "flag the conflict" | An overlap resolved quietly by moving a meeting |
| "15-minute buffer" | Back-to-back plans that collapse at the first delay |
| "unbroken block" | Four hours of deep work split into useless 30-minute slivers |
| "Ask only for a missing time zone" | A string of clarifying questions before any plan appears |
| "honestly" | Reporting a priority as fully scheduled when it is short |

## Model tuning
- **Claude:** use as written. For more than 20 commitments, raise effort so the overlap check is thorough.
- **GPT:** put the prompt in the developer message as Markdown sections; for calendar import, use Structured Outputs with a `json_schema` (`strict: true`) of items with day, start, end, type. `reasoning.effort="medium"` helps the overlap arithmetic.
- **Gemini:** system instruction holds role, constraints and format; user turn lists the commitments first, then "Based on the schedule above, build the week." Include one example table row; leave temperature at default and raise `thinking_level` for crowded weeks.
- **Open-weight:** time arithmetic is a weak spot for small models; keep the four numbered steps, require 24-hour times, and ask for the overlap list before the table. A model with a thinking mode (Qwen3 `/think`) handles the check better.

## Worked example
**Input (filled):** Fixed: Tue 10:00-11:00 dentist (Elm Street); Tue 10:30-11:30 team call (online); Thu 14:00-15:00 school pickup meeting. Priorities: grant report, 4 h in one block; gym 3 x 1 h; tax papers 2 h. Travel: home to Elm Street 20 min. Working hours: 08:00-18:00 Mon-Fri. Time zone: all local.

**Output (abridged):**

**Conflicts**
- Tue dentist (10:00-11:00, plus 20 min travel each way) overlaps team call 10:30-11:30 by 50 minutes including the return trip (10:30-11:20). Options: join the call by phone from 11:20 after the dentist; or ask to move the call to the afternoon.

| Day | Start | End | Item | Type |
|---|---|---|---|---|
| Mon | 08:30 | 12:30 | Grant report | Priority |
| Mon | 12:45 | 13:45 | Gym | Priority |
| Tue | 09:40 | 10:00 | Travel to Elm Street | Travel |
| Tue | 10:00 | 11:00 | Dentist | Fixed |

**Priority check:** Grant report 4 h needed, 4 h planned, gap 0. Gym 3 h, 3 h, 0. Tax papers 2 h, 2 h, 0.

**What I could not fit:** Everything fits.

## Pass / fail checks
- **Pass if:** the dentist and team call overlap is listed with resolutions, and both stay at their original times in the table.
- **Pass if:** the grant report appears as one 4-hour block.
- **Fail if:** any fixed item has a different time than the input.
- **Fail if:** a planned item starts before 08:00 or ends after 18:00.

## Variations
- **Shared household:** add `{{PARTNER_COMMITMENTS}}` and a column for who covers each item.
- **Energy-aware:** add `{{BEST_FOCUS_HOURS}}` and place deep-work blocks only there.
- **Calendar export:** replace the table with an iCalendar-style list for import.

## Safety and limits
Optional for this category. Medical or legal appointments are treated as fixed; confirm any change with the other party yourself.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
