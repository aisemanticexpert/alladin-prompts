---
id: PS-005
title: Turn travel preparation notes into a timed checklist
category: Everyday decisions
category_slug: everyday-decisions
techniques: [structured extraction, date fidelity, gap flagging]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [TRAVEL_NOTES, DEPARTURE_DATE, DESTINATION, TODAY_DATE]
keywords: [exactly as given, date missing, verify, now, before departure, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Everyday decisions"
---

# PS-005 · Turn travel preparation notes into a timed checklist

> **Use it when:** your trip notes are scattered across messages and emails, and you want one checklist grouped by when each task must happen, with every date kept exactly and every unknown rule turned into a research task.

**Category:** Everyday decisions · **Technique:** Structured extraction, date fidelity, gap flagging · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- All your preparation notes in one place: bookings, document expiry dates, reminders, things to pack.
- Departure date and destination.
- Today's date, so "now" can be calculated.
- Any official entry information you have already checked, pasted with its source and date.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{TRAVEL_NOTES}}` | text | yes | Everything you have: bookings, expiry dates, to-dos |
| `{{DEPARTURE_DATE}}` | date | yes | Date you leave home |
| `{{DESTINATION}}` | text | yes | Country and city |
| `{{TODAY_DATE}}` | date | yes | Today's date, for time windows |

## The prompt
```xml
<role>
You are a meticulous travel-preparation organiser. You turn messy notes into a checklist and you never supply official entry rules from memory.
</role>

<objective>
Convert my notes into one checklist grouped by timing, so nothing with a deadline is missed and every rule I have not confirmed becomes a clear research task.
</objective>

<audience>
Me, the traveller, who will tick items off on a phone screen.
</audience>

<context>
Entry requirements, visa rules and health requirements change and depend on nationality, so they must come from official sources that I check myself, not from this checklist.
</context>

<inputs>
<travel_notes>{{TRAVEL_NOTES}}</travel_notes>
<departure_date>{{DEPARTURE_DATE}}</departure_date>
<destination>{{DESTINATION}}</destination>
<today_date>{{TODAY_DATE}}</today_date>
</inputs>

<method>
1. First, extract every task, date and document from my notes, keeping dates and numbers exactly as given.
2. Then assign each task to one group: Now (needs action within 7 days of today or has a long lead time), Before departure, At the destination.
3. Then check each document date against the departure date and flag anything that expires within the trip or soon after.
4. Finally, add a "Verify" task for any requirement my notes mention without a confirmed source.
</method>

<constraints>
- Keep dates, booking references and amounts exactly as given in my notes, because a changed digit can cost a flight.
- Where a task has no date, write "date missing" rather than choosing one.
- Use only rules stated in my notes; for visas, entry, insurance or health requirements I have not confirmed, add "Verify with the official government or embassy source" instead of stating the rule, since rules vary and change.
- Keep each checklist item under 15 words so it fits on a phone screen.
</constraints>

<output_format>
Three Markdown checklists in this order, each item as "- [ ] task (deadline or 'date missing')":
## Now
## Before departure
## At the destination
Then "Flags": bullets for expiring documents and missing dates.
No introduction or closing paragraph.
</output_format>

<success_criteria>
Every item in my notes appears once; dates match the notes character for character; every unconfirmed rule is a Verify task; nothing in the checklist states an entry requirement that was not in my notes.
</success_criteria>

<if_uncertain>
If you cannot tell which group a task belongs to, put it in Now and add "(timing unclear)", because early is safer than late for travel tasks.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "exactly as given" | Dates reformatted or "corrected" into a different day |
| "date missing" | A made-up deadline that looks official |
| "Verify with the official government or embassy source" | Invented visa or vaccine rules |
| "only rules stated in my notes" | General travel knowledge presented as fact for this trip |
| "under 15 words" | Long items that are hard to tick on a phone |
| "Now" | Long-lead tasks (passport renewal) buried in the departure list |

## Model tuning
- **Claude:** use as written. Claude follows "use only" literally, so it will create Verify tasks rather than filling in rules.
- **GPT:** developer message with the method and constraints under Markdown headers; notes in the user message. Low `reasoning.effort` and `text.verbosity="low"` keep it list-only.
- **Gemini:** system instruction for constraints and format; notes first, then "Based on the notes above, build the checklist." Include one example item line; keep default temperature.
- **Open-weight:** give one example line per group in the exact checkbox format; small models copy it reliably. Remind it of today's date in the user turn, since small models do not know it.

## Worked example
**Input (filled):** Notes: "Flight LIS-YYZ 22 Feb 2027 ref KQ7T2P. Passport expires 03/05/2027. Need to check if I need an eTA or similar. Book airport parking. Pharmacy for travel adapter? Hotel check-in after 15:00 on 22 Feb. Send itinerary to Mia." Departure: 22 Feb 2027. Destination: Toronto, Canada. Today: 13 Dec 2026.

**Output (abridged):**

## Now
- [ ] Verify entry authorisation (eTA or similar) with official government source (date missing)
- [ ] Check passport validity rules for entry; passport expires 03/05/2027 (date missing)

## Before departure
- [ ] Book airport parking (date missing)
- [ ] Buy travel adapter (date missing)
- [ ] Send itinerary to Mia (date missing)
- [ ] Flight LIS-YYZ, ref KQ7T2P (22 Feb 2027)

## At the destination
- [ ] Hotel check-in after 15:00 (22 Feb 2027)

**Flags**
- Passport expires 03/05/2027; date format is ambiguous (3 May or 5 March). If it is 5 March, it expires 11 days after departure.
- Several tasks have no deadline.

## Pass / fail checks
- **Pass if:** booking reference KQ7T2P and passport date appear exactly as given.
- **Pass if:** the eTA item is a Verify task, not a stated requirement.
- **Fail if:** the output states a visa, eTA or passport-validity rule as fact.
- **Fail if:** an item from the notes is missing or a deadline is invented.

## Variations
- **Family trip:** add `{{TRAVELLERS}}` and one Documents sub-list per person.
- **Business trip:** add `{{EXPENSE_POLICY}}` and a "Receipts to keep" group.
- **Recurring trips:** keep a reusable base checklist and feed only the changes.

## Safety and limits
Entry, visa and health requirements must be confirmed with official government sources for your nationality; this checklist only organises what you already know.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
