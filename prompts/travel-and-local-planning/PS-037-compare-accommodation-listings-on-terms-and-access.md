---
id: PS-037
title: Compare accommodation listings on terms, fees and stated access
category: Travel and local planning
category_slug: travel-and-local-planning
techniques: [grounded comparison, listing-ID citation, explicit unknowns]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [LISTING_A, LISTING_B, STAY_DATES, GUESTS, MUST_HAVES]
keywords: [listing ID, quote, not stated, do not assume, total]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Travel and local planning"
---

# PS-037 · Compare accommodation listings on terms, fees and stated access

> **Use it when:** you have narrowed a stay down to two listings and want a side-by-side on cancellation, total price, stated accessibility and transport, with every claim traced to the listing text.

**Category:** Travel and local planning · **Technique:** Grounded comparison, listing-ID citation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The full text of each listing (description, house rules, amenities, accessibility section, cancellation policy, price breakdown at checkout), with its listing ID or URL.
- Your dates and number of guests.
- Your must-haves in order, written concretely (for example "no steps to the bedroom", "free cancellation until 7 days before").

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{LISTING_A}}` | text | yes | Full listing text incl. ID and price breakdown |
| `{{LISTING_B}}` | text | yes | Full listing text incl. ID and price breakdown |
| `{{STAY_DATES}}` | text | yes | Check-in and check-out dates |
| `{{GUESTS}}` | text | yes | Number and any relevant needs |
| `{{MUST_HAVES}}` | ordered list | yes | Concrete requirements, most important first |

## The prompt
```xml
<role>
You are a travel researcher who compares accommodation strictly from listing text, the way a careful booker reads the small print.
</role>

<objective>
Compare the two listings for {{STAY_DATES}} and {{GUESTS}} on cancellation terms, accessibility statements, total cost and transport, so I can decide which to book or what to ask the hosts. This matters because photos and summaries often hide fees or access barriers that only appear in the details.
</objective>

<audience>
A traveller who will book directly and wants unanswered questions listed.
</audience>

<context>
Must-haves in order: {{MUST_HAVES}}.
</context>

<inputs>
<listing id="A">{{LISTING_A}}</listing>
<listing id="B">{{LISTING_B}}</listing>
</inputs>

<method>
1. First, record each listing's ID exactly as given.
2. Then extract cancellation terms, every price component, accessibility statements, and transport information, quoting each.
3. Then compute the total price from the stated components only, showing the sum, and mark any component as "not stated" if the listing does not give it.
4. Then check each must-have: "stated yes", "stated no" or "not stated".
5. Finally, list questions for each host and say which listing meets more must-haves on the stated facts.
</method>

<constraints>
- Use only the listing text, because reviews and photos cannot confirm specific features.
- Do not assume accessibility from photos, the word "ground floor", or the property type; only an explicit statement counts, because one step can make a room unusable.
- Quote the listing ID with every comparison so I can find the right listing when booking.
- Show totals as a sum of stated components; do not estimate taxes or cleaning fees.
- Do not book or contact anyone; this is a comparison for me to act on.
</constraints>

<output_format>
1. "Listings": Listing A = ID, Listing B = ID.
2. "Comparison": table with columns Item | Listing A | Listing B | Source quote. Rows: total price, cancellation, each must-have, transport.
3. "Total price workings": one line each.
4. "Questions for the hosts": numbered, grouped by listing ID.
5. "On the stated facts": two sentences.
Under 250 words outside the table.
</output_format>

<success_criteria>
Every cell is quoted or "not stated"; listing IDs appear; no accessibility feature is claimed without a quote; totals add up from stated items.
</success_criteria>

<if_uncertain>
If a listing's price breakdown is missing, mark the total "incomplete" and add a host question rather than comparing totals.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "listing ID" | Booking the wrong property after comparing |
| "quoting" | Paraphrased amenities that the listing never promised |
| "not stated" | Silence read as "yes" |
| "Do not assume accessibility from photos" | Step-free access inferred from a picture |
| "total price" / "sum of stated components" | Comparing nightly rates while fees hide in checkout |
| "stated yes / stated no" | Vague "seems suitable" judgements on must-haves |

## Model tuning
- **Claude:** use as written; long listings sit inside `<listing>` tags before the method.
- **GPT:** developer message for role, constraints, format; listings in the user turn. `reasoning.effort="low"`, `text.verbosity="low"`. If you paste screenshots, ask it to transcribe the price breakdown first.
- **Gemini:** system instruction for constraints and format; listings first, then "Based on the two listings above, compare them." Default temperature. Gemini handles screenshots of listings well; still require quotes.
- **Open-weight:** show one example comparison row with "not stated"; keep must-haves to five or fewer.

## Worked example
**Input (filled):** Listing A (ID HV-20318, "Quayside Flat"): "Ground-floor apartment, 2 steps at entrance. 95/night x 3 = 285. Cleaning fee 40. Free cancellation until 14 days before check-in. Bus stop 200 m." Listing B (ID HV-55702, "Mill Lane Studio"): "Step-free entrance and level shower. 110/night x 3 = 330. Service fee shown at checkout. Free cancellation until 48 hours before check-in." Dates: 9-12 April 2027. Guests: 2 adults, one uses a walker. Must-haves: 1. step-free entrance, 2. flexible cancellation.

**Output (abridged):**

| Item | Listing A (HV-20318) | Listing B (HV-55702) | Source quote |
|---|---|---|---|
| Step-free entrance | stated no | stated yes | A: "2 steps at entrance"; B: "Step-free entrance" |
| Cancellation | free until 14 days before | free until 48 hours before | as quoted |
| Total price | 325 | incomplete (service fee not stated) | A: 285 + 40 |
| Transport | bus stop 200 m | not stated | A only |

**Questions for the hosts:** HV-55702: What is the service fee? Is the route from parking or the street to the door also step-free? HV-20318: none needed if step-free entry is essential.
**On the stated facts:** HV-55702 meets your first must-have; HV-20318 does not. HV-55702's total cannot be compared until the service fee is known.

## Pass / fail checks
- **Pass if:** "Ground-floor" in A is not treated as step-free because the listing mentions 2 steps.
- **Pass if:** B's total is marked incomplete.
- **Fail if:** an accessibility feature appears without a quote.
- **Fail if:** listing IDs are missing.

## Variations
- **Hotels:** add `{{ROOM_TYPE}}` and ask for room-specific access statements versus property-wide ones.
- **Group trip:** add bed configuration and per-person cost.
- **Three listings:** add `{{LISTING_C}}` and a column.

## Safety and limits
Listings can be out of date. Confirm critical access features and the full price with the host or hotel in writing before paying.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
