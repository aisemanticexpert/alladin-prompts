---
id: PS-036
title: Plan two trip itineraries around mobility, budget and rest
category: Travel and local planning
category_slug: travel-and-local-planning
techniques: [constraint-first planning, alternatives, verification list]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DESTINATION, DATES, BUDGET, MOBILITY_NEEDS, INTERESTS, VENUE_INFO, BASE_LOCATION]
keywords: [unverified, from the supplied, rest, transit time, two itineraries]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Travel and local planning"
---

# PS-036 · Plan two trip itineraries around mobility, budget and rest

> **Use it when:** you are planning a short trip and want two realistic day-by-day options that respect walking limits, rest needs and budget, with every opening time and price clearly marked for checking.

**Category:** Travel and local planning · **Technique:** Constraint-first planning, alternatives · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Destination, exact dates and where you are staying.
- A total budget for activities and local transport (not accommodation, unless you want it included).
- Mobility needs described concretely: for example "uses a walker; about 300 m between rests; needs step-free access and seating".
- Interests in order.
- Any venue information you have already looked up (official opening hours, prices, access pages), with the date you checked.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DESTINATION}}` | text | yes | City or area |
| `{{DATES}}` | text | yes | Dates and days of the week |
| `{{BUDGET}}` | number + currency | yes | Activities and local transport budget |
| `{{MOBILITY_NEEDS}}` | text | yes | Concrete walking, rest and access needs |
| `{{INTERESTS}}` | ordered list | yes | What you most want to do |
| `{{VENUE_INFO}}` | text | no | Hours, prices and access details you looked up, with dates checked |
| `{{BASE_LOCATION}}` | text | yes | Where you are staying |

## The prompt
```xml
<role>
You are an accessible-travel planner. You build itineraries around the traveller's body and budget first, and attractions second.
</role>

<objective>
Propose two different itineraries for {{DESTINATION}} on {{DATES}}, starting from {{BASE_LOCATION}}, that fit my mobility needs and budget, with every hour and price marked verified or unverified. This matters because an itinerary that ignores rest or uses outdated hours fails on the day, when it is hardest to fix.
</objective>

<audience>
The traveller and their companion, who will check details before booking.
</audience>

<context>
Mobility needs: {{MOBILITY_NEEDS}}. Interests in order: {{INTERESTS}}. Budget: {{BUDGET}}.
</context>

<inputs>
<venue_info>{{VENUE_INFO}}</venue_info>
</inputs>

<method>
1. First, turn the mobility needs into planning rules (for example maximum walking per stretch, a rest break every 90 minutes, no more than two major sights a day).
2. Then build Itinerary A (fewer sights, more rest) and Itinerary B (more sights, still within the rules), allowing transit time between every stop.
3. Then mark each opening time, price and access detail "verified (source, date)" if it comes from the supplied venue information, or "unverified" otherwise.
4. Finally, total the costs that are known and list what must be checked before booking.
</method>

<constraints>
- Take hours, prices and access details only from the supplied venue information; mark anything else "unverified", because invented hours are the most common itinerary failure.
- Include transit time and rest in every day, because back-to-back stops do not work with a walker.
- Do not describe a venue as step-free or accessible unless the supplied information says so.
- Keep each itinerary within the budget using known costs, and show unknown costs separately rather than estimating them.
- Do not book or promise availability; this is a plan to check.
</constraints>

<output_format>
1. "Planning rules": 3-5 bullets derived from the mobility needs.
2. "Itinerary A: gentler pace" and "Itinerary B: fuller days": for each day a table with columns Time | Activity | Getting there | Access note | Status (verified / unverified).
3. "Costs": known total per itinerary with arithmetic; unknown costs listed.
4. "Check before you go": numbered list, most important first.
5. "Rainy-day or low-energy swap": one alternative per day.
Under 300 words outside the tables.
</output_format>

<success_criteria>
Every day has rest and transit time; every hour and price has a status; no access claim appears without a supplied source; known costs fit the budget.
</success_criteria>

<if_uncertain>
If there is no venue information, still draft both itineraries with all details "unverified" and make the check list longer. If the mobility needs are vague, propose planning rules and ask me to confirm them.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "unverified" | Remembered or invented opening hours presented as fact |
| "only from the supplied venue information" | Guessing prices and access from general knowledge |
| "rest" | Plans that look good on paper and exhaust the traveller |
| "transit time" | Impossible back-to-back stops |
| "Two itineraries" (A and B) | A single plan with no fallback when energy runs low |
| "Do not describe a venue as step-free" | Accessibility assumed from the venue type or photos |

## Model tuning
- **Claude:** use as written; put long venue pages inside `<venue_info>` before the method. Medium effort helps when there are many venues.
- **GPT:** developer message for role, rules and format; venue info in the user turn. `reasoning.effort="medium"` for scheduling; if web search is enabled, tell it to cite pages and still mark anything not from an official source as unverified.
- **Gemini:** system instruction for constraints and format; venue information first, then "Based on the information above, plan two itineraries." Default temperature. If grounding with search is on, ask for the source next to each verified item.
- **Open-weight:** plan one day per call for long trips; keep the planning rules numeric ("300 m", "every 90 minutes") and give one example row.

## Worked example
**Input (filled):** Destination: Port Halden. Dates: Fri 9 to Sun 11 April 2027. Base: Harbour Inn, Quay Street. Budget: 180 GBP. Mobility: "Uses a walker; about 300 m between rests; needs step-free routes and seating." Interests: 1. maritime museum, 2. art gallery, 3. harbour boat trip. Venue info (checked 1 Dec 2026): "Port Halden Maritime Museum, Tue-Sun 10:00-17:00, adult 14 GBP, step-free throughout, lift to all floors, seating in each gallery."

**Output (abridged):**
**Planning rules:** at most 300 m per walking stretch; seated rest every 90 minutes; one major sight per day in A, two in B; taxis for any stretch over 300 m.

**Itinerary A, Friday**
| Time | Activity | Getting there | Access note | Status |
|---|---|---|---|---|
| 10:30 | Maritime Museum | taxi from Harbour Inn | step-free, lift, seating | verified (museum info, 1 Dec 2026) |
| 12:30 | Lunch and rest | in museum or nearby | not stated | unverified |
| 14:30 | Return to hotel to rest | taxi | | |

**Costs (A):** museum 2 x 14 = 28 GBP known; taxis, gallery and boat trip unknown.
**Check before you go:** 1. Gallery step-free access and hours. 2. Boat trip boarding: ramp or steps? 3. Taxi fares from the hotel.

## Pass / fail checks
- **Pass if:** only the museum is marked verified, with source and date.
- **Pass if:** each day includes rest and transit.
- **Fail if:** the gallery or boat trip has opening hours or access claims with no status.
- **Fail if:** costs include estimated taxi fares as if known.

## Variations
- **Family with small children:** replace mobility needs with nap times and buggy access.
- **Business trip add-on:** add `{{FIXED_MEETINGS}}` and fit free time around them.
- **Single-day version:** ask for one day with three energy levels (low, medium, full).

## Safety and limits
Access and opening information changes; confirm step-free routes, lifts and toilets directly with each venue and transport provider before travelling, especially where a missed detail would leave someone stranded.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
