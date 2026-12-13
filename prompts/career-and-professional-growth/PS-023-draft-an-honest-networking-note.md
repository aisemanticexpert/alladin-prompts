---
id: PS-023
title: Draft an honest networking note based on a real connection
category: Career and professional growth
category_slug: career-and-professional-growth
techniques: [grounded drafting, tone variants, specific ask]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [CONTACT, REAL_CONNECTION, MY_REQUEST, ABOUT_ME, CHANNEL]
keywords: [only, real connection, specific request, no flattery, under 120 words, two tone variants]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Career and professional growth"
---

# PS-023 · Draft an honest networking note based on a real connection

> **Use it when:** you want to contact someone you met briefly (or share a link with) and make a small, specific request, without false familiarity or flattery that makes the note easy to ignore.

**Category:** Career and professional growth · **Technique:** Grounded drafting, tone variants, specific ask · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The contact's name and role.
- The actual connection: where and when you met, or the mutual person, and what was said.
- One specific request (for example "a 20-minute call about moving into accessibility research").
- Two lines about you that make the request make sense.
- The channel (email, LinkedIn message), which sets length.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{CONTACT}}` | text | yes | Name and role |
| `{{REAL_CONNECTION}}` | text | yes | Exactly how you know or met them |
| `{{MY_REQUEST}}` | text | yes | One concrete, small request |
| `{{ABOUT_ME}}` | text | yes | Two lines of relevant background |
| `{{CHANNEL}}` | text | yes | Email or a messaging platform |

## The prompt
```xml
<role>
You are a professional communication coach who writes short, credible outreach notes.
</role>

<objective>
Write a short introduction to {{CONTACT}} that references our real connection and makes one specific request, so they can say yes in a single reply.
</objective>

<audience>
{{CONTACT}}, a busy professional who receives many requests and will decide in seconds.
</audience>

<context>
Channel: {{CHANNEL}}. The connection is exactly as described below; it may be brief, and that is fine.
</context>

<inputs>
<real_connection>{{REAL_CONNECTION}}</real_connection>
<my_request>{{MY_REQUEST}}</my_request>
<about_me>{{ABOUT_ME}}</about_me>
</inputs>

<method>
1. First, open with the real connection in one sentence.
2. Then say who I am in one sentence, using only the background supplied.
3. Then make the request with a clear time size and an easy way to accept.
4. Finally, close with thanks and no pressure.
</method>

<constraints>
- Describe the connection only as I described it, because claiming more familiarity than exists damages trust immediately.
- Use no flattery or superlatives about the contact; one specific, true reference to their work is allowed if I supplied it.
- Make exactly one request, so the reply is easy.
- Keep each variant under 120 words, since long notes from strangers are skimmed or skipped.
</constraints>

<output_format>
Two tone variants, each with:
Subject line (under 8 words; omit for messaging platforms that have no subject)
Body (under 120 words)
Label them "Variant A: warm" and "Variant B: concise and formal".
After both, one line: "Connection claims used:" quoting the phrase from my input each variant relies on.
</output_format>

<success_criteria>
Both variants reference only the real connection; each has one request with a time size; both are under 120 words; no flattery appears.
</success_criteria>

<if_uncertain>
If the request is vague (for example "pick your brain"), draft it with a narrower version in square brackets and tell me after the variants how to make it specific.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "only as I described it" | "As we discussed at length..." after a two-minute chat |
| "real connection" | Invented mutual friends or shared history |
| "no flattery or superlatives" | "I'm a huge admirer of your groundbreaking work" filler |
| "exactly one request" | Notes asking for a call, a referral and feedback at once |
| "under 120 words" | Long cover-letter style messages |
| "two tone variants" | A single draft that may not fit the relationship |

## Model tuning
- **Claude:** as written; Claude follows literal descriptions of the relationship and will not inflate it when told why.
- **GPT:** developer message holds the prompt; user message carries the inputs. `text.verbosity="low"`; `reasoning.effort="none"` or `"low"` is fine.
- **Gemini:** constraints and output format in the system instruction; inputs in the user turn. Gemini's concise default suits this card; default temperature.
- **Open-weight:** include one short sample note on an unrelated connection to set length and tone; state "under 120 words" as written.

## Worked example
**Input (filled):** Contact: Dr. Ines Okafor, accessibility research lead at Meridian Labs. Connection: "attended her talk on screen-reader testing at the Northern UX Conference, 14 Nov 2026; asked a question about testing with older users; she said to get in touch." Request: a 20-minute call about moving from QA testing into accessibility research. About me: "Sam Reyes; QA tester for four years at a banking app; run our team's manual screen-reader checks." Channel: email.

**Output (abridged):**
Variant A: warm
Subject: Your screen-reader testing talk, 14 Nov
Dear Dr. Okafor,
I asked the question about testing with older users at your Northern UX Conference talk on 14 November, and you kindly suggested I get in touch. I have been a QA tester for four years on a banking app, where I run our team's manual screen-reader checks. I am exploring a move into accessibility research. Would you have 20 minutes for a call in the next few weeks? I am happy to work around your schedule.
Thank you,
Sam Reyes

Variant B: concise and formal
...

Connection claims used: "attended her talk ... asked a question about testing with older users; she said to get in touch."

## Pass / fail checks
- **Pass if:** both variants mention the talk and the question, and nothing more familiar.
- **Pass if:** a single 20-minute request appears in each.
- **Fail if:** a variant says "great to reconnect" or implies a longer relationship.
- **Fail if:** flattery such as "groundbreaking" or "inspiring leader" appears.

## Variations
- **Warm referral:** add `{{MUTUAL_CONTACT}}` and the exact words of their permission to use their name.
- **Follow-up after no reply:** write a two-sentence follow-up for two weeks later that adds no pressure.
- **Thank-you note:** after the call, a note that names one specific thing you will act on.

## Safety and limits
Optional. Respect the contact's chosen channels and do not message personal accounts if they shared only a work address.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
