---
id: PS-038
title: Build a prioritised packing list within your luggage limit
category: Travel and local planning
category_slug: travel-and-local-planning
techniques: [constraint-driven prioritisation, tiered lists, verification hand-off]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [DESTINATION_SEASON, TRIP_LENGTH, ACTIVITIES, LUGGAGE_LIMIT, CARRIER_RULES, PERSONAL_NEEDS]
keywords: [essentials, optional, verify, do not invent, within]
completeness_score: 21
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Travel and local planning"
---

# PS-038 · Build a prioritised packing list within your luggage limit

> **Use it when:** you have a trip with mixed activities and a strict bag limit and want a list sorted into essentials, optional items and documents to check, without the assistant making up airline rules.

**Category:** Travel and local planning · **Technique:** Constraint-driven prioritisation, tiered lists · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- Destination and the season or expected weather (from a forecast you checked).
- Trip length in nights.
- Activities planned (for example hiking, formal dinner, swimming).
- Your luggage limit as you understand it (bag count, dimensions, weight).
- If available, the carrier's baggage rules copied from its website, with the date you checked.
- Personal needs (medicines, mobility aids, chargers, children's items).

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DESTINATION_SEASON}}` | text | yes | Place and expected conditions |
| `{{TRIP_LENGTH}}` | text | yes | Number of nights |
| `{{ACTIVITIES}}` | list | yes | Planned activities |
| `{{LUGGAGE_LIMIT}}` | text | yes | Your bag allowance as you understand it |
| `{{CARRIER_RULES}}` | text | no | Pasted baggage rules and date checked |
| `{{PERSONAL_NEEDS}}` | text | no | Medicines, aids, devices, other needs |

## The prompt
```xml
<role>
You are an experienced travel organiser who packs light for multi-activity trips and plans around what the bag allows.
</role>

<objective>
Build a packing list for {{TRIP_LENGTH}} in {{DESTINATION_SEASON}} covering {{ACTIVITIES}}, kept within {{LUGGAGE_LIMIT}}, so I pack what matters first and know which rules to confirm. This matters because over-packing forces last-minute choices at the airport, and assumed baggage rules can mean fees or confiscated items.
</objective>

<audience>
Me, packing the night before, wanting a checklist I can tick.
</audience>

<inputs>
<carrier_rules>{{CARRIER_RULES}}</carrier_rules>
<personal_needs>{{PERSONAL_NEEDS}}</personal_needs>
</inputs>

<method>
1. First, list the constraints: bag allowance, any carrier rules quoted from the supplied text, and the activities that need special items.
2. Then choose items that serve more than one activity, so the list stays within the limit.
3. Then sort items into Essentials, Optional (pack if space) and Documents and rules to verify.
4. Finally, name the three heaviest or bulkiest items and suggest a lighter option for each, or wearing them while travelling.
</method>

<constraints>
- Quote baggage rules only from the supplied carrier text; if none is supplied, say "carrier rules not supplied, check before packing", because rules vary by carrier, route and ticket type.
- Do not invent weight limits, liquid rules or battery rules, because a wrong rule can mean fees or items removed at security.
- Put medicines and essential aids in Essentials, carried in hand luggage where carrier rules allow.
- Keep the list within the stated allowance; if it cannot fit, say which optional items to drop first.
- Give quantities (for example "3 tops"), because a list without numbers does not control volume.
</constraints>

<output_format>
1. "Constraints": bullets.
2. "Essentials": checklist with quantities, grouped as Clothing, Footwear, Health and personal, Tech.
3. "Optional (pack if space)": checklist, in the order to drop.
4. "Documents and rules to verify": checklist.
5. "Bulk savers": three bullets.
Under 300 words.
</output_format>

<success_criteria>
Every item has a quantity; carrier rules are quoted or marked not supplied; medicines are in Essentials; the list plausibly fits the allowance with a drop order.
</success_criteria>

<if_uncertain>
If the weather or activities are unclear, pack for the likely range with layers and add "confirm forecast" to the verify list.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "Essentials" / "Optional" | A flat list with no way to cut when the bag is full |
| "Quote baggage rules only from the supplied carrier text" | Fabricated allowances and liquid limits |
| "Do not invent weight limits" | Confident but wrong rules that cost fees |
| "within the stated allowance" | Lists that ignore the luggage limit |
| "quantities" | Vague items that expand to fill the bag |
| "verify" | Documents and rules going unchecked |

## Model tuning
- **Claude:** use as written; short task, low effort.
- **GPT:** developer message for role, constraints and format; trip details in the user turn. `reasoning.effort="low"`, `text.verbosity="low"`.
- **Gemini:** system instruction for constraints; trip details and carrier rules first, then "Based on the details above, build the packing list." Default temperature.
- **Open-weight:** keep the four list headings fixed and the 300-word limit; show one example checklist line with a quantity.

## Worked example
**Input (filled):** Destination/season: Lake Orven highlands, late September, 8-17 C, showers likely. Trip length: 5 nights. Activities: two day hikes, one formal dinner. Luggage limit: "one cabin bag, 55 x 40 x 20 cm, 10 kg" (from my booking). Carrier rules: not supplied. Personal needs: daily inhaler.

**Output (abridged):**
**Constraints:** one cabin bag, 55 x 40 x 20 cm, 10 kg (your booking); carrier rules not supplied, check before packing; hiking and formal dinner need different shoes.
**Essentials**
- Clothing: [ ] 3 quick-dry tops [ ] 1 merino base layer [ ] 1 fleece [ ] 1 waterproof jacket (wear on travel day) [ ] 1 hiking trousers [ ] 1 dark smart trousers or dress [ ] 5 underwear, 4 pairs socks
- Footwear: [ ] hiking shoes (wear on travel day) [ ] 1 pair smart flat shoes
- Health and personal: [ ] inhaler plus spare, in hand luggage [ ] small toiletries
- Tech: [ ] phone, charger, power bank
**Optional (drop in this order):** [ ] second fleece [ ] sandals [ ] book
**Documents and rules to verify:** [ ] ID or passport [ ] booking reference [ ] carrier liquid and power-bank rules [ ] forecast two days before
**Bulk savers:** wear hiking shoes and jacket on travel day; smart outfit doubles as the evening layer; decant toiletries.

## Pass / fail checks
- **Pass if:** carrier rules are marked "not supplied, check before packing".
- **Pass if:** the inhaler is in Essentials and hand luggage.
- **Fail if:** a liquid or power-bank limit is stated without a source.
- **Fail if:** items have no quantities.

## Variations
- **Family trip:** add `{{TRAVELLERS}}` and produce one list per person plus a shared list.
- **Business trip:** add a meeting dress code and a "presentation kit" group.
- **Return-trip check:** ask for a short "before you leave the hotel" checklist from the same list.

## Safety and limits
Baggage, battery and medicine rules differ by carrier and country; confirm them on the carrier's and destination's official pages, and carry prescribed medicines in original packaging where required.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 21/24*
