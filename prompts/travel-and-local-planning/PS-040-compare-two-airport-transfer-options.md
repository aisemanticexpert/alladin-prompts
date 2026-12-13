---
id: PS-040
title: Compare two airport transfer options with stale-data checks
category: Travel and local planning
category_slug: travel-and-local-planning
techniques: [grounded comparison, data-freshness labelling, scenario check]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [OPTION_A, OPTION_B, ARRIVAL_DETAILS, LUGGAGE, DESTINATION_ADDRESS, TODAY]
keywords: [only, date checked, check before booking, luggage fit, not stated]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Travel and local planning"
---

# PS-040 · Compare two airport transfer options with stale-data checks

> **Use it when:** you land late or with heavy bags and want to compare two ways into town (for example a shuttle and a train) on cost, time, luggage and cancellation, with old timetable information flagged.

**Category:** Travel and local planning · **Technique:** Grounded comparison, data-freshness labelling · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Details of both options copied from the operator pages: price, journey time, timetable or operating hours, luggage policy, cancellation or refund terms, and the date you checked each page.
- Your flight arrival time and date, and the terminal.
- Your luggage (number, size, any special items).
- The destination address.
- Today's date, so the model can judge how old the information is.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{OPTION_A}}` | text | yes | Operator details and date checked |
| `{{OPTION_B}}` | text | yes | Operator details and date checked |
| `{{ARRIVAL_DETAILS}}` | text | yes | Flight arrival date, time, terminal |
| `{{LUGGAGE}}` | text | yes | Bags and sizes |
| `{{DESTINATION_ADDRESS}}` | text | yes | Where you are going |
| `{{TODAY}}` | date | yes | Today's date |

## The prompt
```xml
<role>
You are a ground-transport planner who checks transfers against real arrival conditions: late flights, delays and heavy luggage.
</role>

<objective>
Compare the two transfer options for my arrival using only the supplied details, so I can choose one and know what to recheck before booking. This matters because a transfer that stops running before a delayed flight lands, or refuses large bags, leaves a tired traveller stranded at night.
</objective>

<audience>
A traveller arriving tired, who wants a clear answer and a short checklist.
</audience>

<context>
Arrival: {{ARRIVAL_DETAILS}}. Luggage: {{LUGGAGE}}. Destination: {{DESTINATION_ADDRESS}}. Today is {{TODAY}}.
</context>

<inputs>
<option id="A">{{OPTION_A}}</option>
<option id="B">{{OPTION_B}}</option>
</inputs>

<method>
1. First, note the date each option's information was checked and label it "current" if checked within 30 days of {{TODAY}}, otherwise "check before booking".
2. Then extract cost, journey duration, first and last service times, luggage policy and cancellation terms, quoting each.
3. Then estimate my earliest realistic departure from the airport (arrival plus 45 minutes for disembarking and baggage, stated as an assumption) and check whether each option is still running then, and if my flight is one hour late.
4. Finally, compare and say which option fits the stated facts better, with the main reason.
</method>

<constraints>
- Use only the supplied details, because timetables and prices change and remembered data may be out of date.
- Label any information older than 30 days "check before booking", because schedules change seasonally.
- Write "not stated" for missing luggage or cancellation terms; do not assume large bags are allowed.
- State the 45-minute assumption openly, because it can be wrong for my airport.
- Do not book anything.
</constraints>

<output_format>
1. "Freshness": one line per option with date checked and label.
2. "Comparison": table with columns Item | Option A | Option B | Source quote. Rows: cost, duration, last service, luggage fit, cancellation.
3. "Arrival scenarios": on time and one hour late, per option.
4. "Better fit on these facts": one sentence plus up to two sentences of reasons.
5. "Check before booking": numbered list.
Under 250 words outside the table.
</output_format>

<success_criteria>
Every cell is quoted or "not stated"; freshness labels follow the 30-day rule; both arrival scenarios are checked; the choice follows from the facts shown.
</success_criteria>

<if_uncertain>
If neither option clearly runs after a one-hour delay, say so and suggest I ask each operator about late arrivals, rather than choosing one.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only the supplied details" | Outdated remembered timetables or fares |
| "date checked" / "check before booking" | Old schedules presented as current |
| "luggage fit" / "not stated" | Assuming two large cases are allowed |
| "one hour late" | Plans that only work if the flight is on time |
| "State the 45-minute assumption" | Hidden assumptions that make timings look precise |
| "First ... Then ... Finally" | Recommending before checking last-service times |

## Model tuning
- **Claude:** use as written; supply `{{TODAY}}` explicitly because the model cannot know the date otherwise.
- **GPT:** developer message for role, method and constraints; option details in the user turn. `reasoning.effort="low"` handles the time arithmetic; `text.verbosity="low"`.
- **Gemini:** system instruction for constraints and format; options first, then "Based on the two options above, compare them for my arrival." Default temperature.
- **Open-weight:** time arithmetic across midnight is error-prone in small models; give times in 24-hour format and check the scenario lines yourself.

## Worked example
**Input (filled):** Today: 13 Dec 2026. Option A (Coastline Airport Shuttle, checked 10 Dec 2026): "Shared shuttle, 18 per person, approx. 50 min to city centre, last departure 23:30, one large bag and one small bag per passenger, free cancellation up to 24 h before." Option B (Airport Rail Link, checked 2 Sep 2026): "Train, 9.50, 25 min, last train 23:55, luggage: no restrictions stated, tickets non-refundable." Arrival: 20 Dec 2026, 22:40, Terminal 2. Luggage: two large suitcases (one traveller). Destination: Harbour Inn, Quay Street.

**Output (abridged):**
**Freshness:** A: checked 10 Dec 2026, current. B: checked 2 Sep 2026, check before booking.

| Item | Option A | Option B | Source quote |
|---|---|---|---|
| Cost | 18 | 9.50 | as stated |
| Duration | approx. 50 min | 25 min | as stated |
| Last service | 23:30 | 23:55 | "last departure 23:30" / "last train 23:55" |
| Luggage fit | one large bag allowed; you have two | not stated | A: "one large bag and one small bag per passenger" |
| Cancellation | free up to 24 h before | non-refundable | as stated |

**Arrival scenarios (assume 45 min to exit):** On time, ready 23:25: A just possible, B possible. One hour late, ready 00:25: neither running.
**Better fit on these facts:** Neither fits fully: A does not allow your second large bag, and B's timetable is old and does not cover a delay.
**Check before booking:** 1. Ask Coastline about a second large bag. 2. Recheck the rail timetable for 20 December. 3. Find a late-night option, such as a taxi rank or pre-booked car.

## Pass / fail checks
- **Pass if:** B is labelled "check before booking" because its data is over 30 days old.
- **Pass if:** the two-suitcase conflict with A's luggage policy is caught.
- **Fail if:** B's 23:55 last train is presented as confirmed.
- **Fail if:** the delay scenario is missing.

## Variations
- **Departure transfer:** reverse the direction and add check-in closing time as a hard deadline.
- **Group travel:** add `{{GROUP_SIZE}}` and compare per-person and total cost.
- **Three options:** add a taxi or ride-hail option with "fare not fixed" handling.

## Safety and limits
Late-night arrivals carry real risk of being stranded; confirm last services and luggage rules with the operator close to the travel date, and keep a backup plan such as a licensed taxi rank or pre-booked car.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
