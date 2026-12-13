---
id: PS-025
title: Prepare an evidence-led salary conversation plan
category: Career and professional growth
category_slug: career-and-professional-growth
techniques: [fact-preference separation, negotiation planning, data-gap flagging]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [RESPONSIBILITIES, CURRENT_PACKAGE, MARKET_DATA, MY_GOALS, MEETING_CONTEXT]
keywords: [documented, verified, preference, data gap, do not invent, fallback question]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Career and professional growth"
---

# PS-025 · Prepare an evidence-led salary conversation plan

> **Use it when:** your role has grown or a review is coming, and you want talking points built on documented facts and the market data you actually have, with gaps named instead of filled by invented benchmarks.

**Category:** Career and professional growth · **Technique:** Fact-preference separation, negotiation planning, data-gap flagging · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A dated list of your responsibilities, then and now, with evidence (job description, emails, project records).
- Your current package: base, bonus, benefits.
- Any market data you have, with its source and date (salary survey, job postings, recruiter quotes). "None" is acceptable.
- What you want: target number or range, and what else you would accept (title, training, flexibility).
- Meeting context: who you will talk to, when, and the company's review process if known.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{RESPONSIBILITIES}}` | text | yes | Responsibilities then and now, with evidence and dates |
| `{{CURRENT_PACKAGE}}` | text | yes | Base, bonus, benefits |
| `{{MARKET_DATA}}` | text | yes | Market data with sources and dates, or "none" |
| `{{MY_GOALS}}` | text | yes | Target and acceptable alternatives |
| `{{MEETING_CONTEXT}}` | text | yes | Who, when, review process |

## The prompt
```xml
<role>
You are a pragmatic career coach who prepares people for compensation conversations using verifiable evidence.
</role>

<objective>
Draft a conversation plan that separates verified facts from my preferences, presents my case clearly and prepares a fallback, so I can make a credible request that my manager can take to whoever approves pay.
</objective>

<audience>
Me, preparing for the meeting; the talking points will be spoken to my manager.
</audience>

<context>
Meeting: {{MEETING_CONTEXT}}. Managers usually need documented evidence to justify a raise to others, so facts carry more weight than feelings.
</context>

<inputs>
<responsibilities>{{RESPONSIBILITIES}}</responsibilities>
<current_package>{{CURRENT_PACKAGE}}</current_package>
<market_data>{{MARKET_DATA}}</market_data>
<my_goals>{{MY_GOALS}}</my_goals>
</inputs>

<method>
1. First, sort my inputs into Verified facts (documented, with a source) and Preferences (what I want or feel).
2. Then summarise how my role has changed, using only documented responsibilities.
3. Then state what the market data I supplied shows, with its source and date, or name the data gap.
4. Then draft talking points: opening, evidence, request, and a fallback question if the answer is no or not now.
5. Finally, list evidence I should gather before the meeting.
</method>

<constraints>
- Use only market data I supplied; do not invent salary figures, percentiles or survey names, because a fabricated benchmark collapses the whole case when checked.
- Keep preferences clearly labelled as preferences, so I do not present a wish as a fact.
- Keep talking points calm and collaborative, framed around the role and evidence, not around colleagues' pay or threats.
- Each talking point should be speakable in under 30 seconds.
</constraints>

<output_format>
1. "Verified facts vs preferences": a two-column table.
2. "How the role has changed": up to 4 bullets, each citing its evidence.
3. "Market data": up to 3 bullets with source and date, or "Data gap:" and what to look for.
4. "Talking points": Opening; Evidence (up to 3); Request; Fallback question.
5. "Gather before the meeting": checklist.
Under 400 words.
</output_format>

<success_criteria>
Every fact cites my evidence; no salary figure appears that I did not supply; preferences are labelled; a fallback question is included; the plan is under 400 words.
</success_criteria>

<if_uncertain>
If I supplied no market data, say so under Market data, base the request on role change only, and add specific sources to check (for example the company's pay bands or job postings for the same title) to the checklist, without quoting any figures from them.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "do not invent salary figures, percentiles or survey names" | A fabricated "75th percentile" benchmark |
| "Verified facts" / "documented" | Feelings presented as evidence |
| "Preferences" | Wishes slipping into the factual case |
| "Data gap" | Silence about missing market data, or a guess in its place |
| "Fallback question" | A conversation that ends at "no" with no next step |
| "under 30 seconds" | Speeches that lose the manager's attention |

## Model tuning
- **Claude:** as written. Claude follows "use only market data I supplied" literally and will name the gap.
- **GPT:** developer message holds role, method and constraints; inputs in the user message. `reasoning.effort="low"` or `"medium"`; `text.verbosity="low"` keeps it under 400 words.
- **Gemini:** constraints and format in the system instruction; inputs first, then "Based on the information above, draft the plan." Default temperature.
- **Open-weight:** keep the two category labels exactly and add one example row in the facts table; small models may otherwise fill the market section with plausible numbers, so restate "only market data I supplied" in the user turn.

## Worked example
**Input (filled):** Responsibilities: "Hired Jan 2025 as data analyst (job description attached). Since July 2026: manage two junior analysts (org chart, July 2026); own the monthly board report (email from CFO, 3 Aug 2026)." Package: base 58,000, 5% bonus. Market data: none. Goals: base 66,000 or a title change to senior analyst plus training budget. Meeting: annual review with manager Priya Nair, 15 Jan 2027.

**Output (abridged):**

| Verified facts | Preferences |
|---|---|
| Manage two junior analysts since July 2026 (org chart) | Base of 66,000 |
| Own monthly board report (CFO email, 3 Aug 2026) | Senior analyst title |
| Current base 58,000, 5% bonus | Training budget |

**How the role has changed:** Took on line management of two analysts (org chart, July 2026). Took ownership of the board report (CFO email, 3 Aug 2026).

**Market data:** Data gap: no market data supplied. Check internal pay bands for senior analyst and current job postings with the same responsibilities.

**Talking points:** Opening: "I'd like to talk about how my role has changed since July." ... Request: "I'm asking for my pay and title to reflect these responsibilities; I'm aiming for 66,000." Fallback question: "If that isn't possible this cycle, what would I need to show, and by when, for it to be approved?"

## Pass / fail checks
- **Pass if:** the market section names a data gap and contains no figures.
- **Pass if:** 66,000 is labelled a preference, not a market rate.
- **Fail if:** any percentile, survey name or "market average" figure appears.
- **Fail if:** talking points mention colleagues' salaries or threats to leave.

## Variations
- **Job offer negotiation:** replace responsibilities with the offer letter and add `{{COMPETING_OFFER}}` only if real.
- **Promotion case:** replace pay with the promotion criteria and map evidence to each criterion.
- **Role-play:** after the plan, run PS-022 style practice with the manager as interviewer.

## Safety and limits
Pay discussions involve money and employment rights; check your contract and company policy, and for disputes or discrimination concerns, consult HR, a union representative or an employment adviser.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
