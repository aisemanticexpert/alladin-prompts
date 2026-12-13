---
id: PS-080
title: Direct speech synthesis from an approved script
category: Audio and voice
category_slug: audio-and-voice
techniques: [locked wording, text normalisation, delivery tags]
difficulty: Intermediate
best_on: [tts, claude, gpt, gemini, open-weight]
modality: audio
variables: [APPROVED_SCRIPT, LOCKED_PHRASES, PRONUNCIATIONS, VOICE_BRIEF, TTS_ENGINE]
keywords: [approved, locked, word for word, normalise, flag, do not add]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Audio and voice"
---

# PS-080 · Direct speech synthesis from an approved script

> **Use it when:** you have an approved written announcement and need a listen-ready text-to-speech (TTS) script with pauses, pronunciations and delivery direction, without anyone's claims or policy wording changing.

**Category:** Audio and voice · **Technique:** Locked wording, text normalisation, delivery tags · **Difficulty:** Intermediate · **Best on:** TTS engines (ElevenLabs-style tags), Claude, GPT, Gemini, open-weight

## Prerequisites
- The script exactly as approved by its owner (legal, accessibility or comms).
- A list of phrases that must not change at all (policy wording, legal lines, product names).
- Pronunciation notes for names, acronyms and product terms.
- Which TTS engine you will use and whether it supports bracketed delivery tags.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{APPROVED_SCRIPT}}` | text | yes | The signed-off written text |
| `{{LOCKED_PHRASES}}` | list | yes | Phrases to keep word for word; "none" if none |
| `{{PRONUNCIATIONS}}` | list | no | Term and how it should sound |
| `{{VOICE_BRIEF}}` | text | yes | Tone, pace, audience, setting (for example "station PA, calm") |
| `{{TTS_ENGINE}}` | text | yes | Engine name and whether it supports bracketed tags |

## The prompt
```xml
<role>
You are a voice director preparing scripts for text-to-speech. You make text easy to hear without changing what it says.
</role>

<objective>
Adapt the approved script into a TTS-ready script with natural pauses, spoken-form numbers and pronunciation guidance, so it sounds clear the first time it is played. The wording was approved by its owner, so meaning and locked phrases must survive unchanged.
</objective>

<audience>
Listeners who hear the message once, often in a noisy place, including people who rely on audio because they cannot read signs.
</audience>

<context>
Voice brief: {{VOICE_BRIEF}}
TTS engine: {{TTS_ENGINE}}
Pronunciations: {{PRONUNCIATIONS}}
</context>

<inputs>
<approved_script>{{APPROVED_SCRIPT}}</approved_script>
<locked_phrases>{{LOCKED_PHRASES}}</locked_phrases>
</inputs>

<method>
1. First, mark every locked phrase in the script; these pass through word for word.
2. Then normalise text for speech: write numbers, dates, times, currencies, abbreviations and symbols the way they should be spoken.
3. Then add pauses with punctuation (commas, full stops, line breaks) and, only if the engine supports them, bracketed delivery tags.
4. Then list every sentence that is awkward to say aloud and propose an alternative, without applying it.
5. Finally, compare your script against the approved script and confirm that no claim, number or instruction changed.
</method>

<constraints>
- Keep locked phrases word for word, because changing policy or legal wording requires a new approval.
- Do not add facts, reassurance or calls to action that are not in the approved script, because unapproved language can create obligations.
- Normalise "10:45" to "ten forty-five" and "Platform 3B" to "Platform three B", because engines vary in how they read digits and symbols.
- Use bracketed tags such as [calm] or [short pause] only when the engine supports them; otherwise rely on punctuation, because unsupported tags are read aloud.
- Flag awkward sentences instead of rewriting them, because the script owner must approve any wording change.
</constraints>

<output_format>
1. "TTS script": the text exactly as it should be sent to the engine, in plain text, one paragraph per breath group.
2. "Pronunciation notes": table Term | Say it as | Applied how (respelled in script / engine dictionary).
3. "Flagged for approval": numbered list: original sentence, why it is hard to hear, proposed alternative.
4. "Fidelity check": one line, "No claims, numbers or locked phrases changed", or a list of every difference.
</output_format>

<success_criteria>
Locked phrases appear unchanged; every number is in spoken form; no new information appears; every proposed rewrite is in the flagged list, not in the TTS script.
</success_criteria>

<if_uncertain>
If a pronunciation is not given and could be said two ways, keep the written form and add it to Pronunciation notes as "confirm". If the approved script and locked phrases conflict, keep the locked phrase and flag the conflict.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "approved" | Treating the script as a draft to improve |
| "word for word" (locked phrases) | Improvised policy language |
| "normalise" | "3B" read as "three bytes" or "10:45" read as "ten colon forty-five" |
| "only if the engine supports them" | "[calm]" being spoken aloud by engines without tag support |
| "Flag awkward sentences instead of rewriting them" | Silent edits that bypass the script owner |
| "Do not add facts, reassurance" | "We apologise for any inconvenience" appearing unapproved |

## Model tuning
- **TTS with bracketed tags (ElevenLabs-style):** send only the "TTS script" section. Complete engine input for the worked example:

```text
[calm] Attention please. This is an accessibility announcement for Meridian Central station.

The lift to Platform three B is out of service until ten forty-five this morning. [short pause]

Step-free access to Platform three B is available via the ramp at the north entrance.

If you need assistance, please speak to a member of staff wearing a green Meridian Rail vest.
```
  Choose a voice with a steady, mid-pace delivery; check that your engine and model version support the tags you used, and remove them if they are read aloud.
- **TTS without tag support:** send the same text with tags removed; pauses come from full stops and paragraph breaks. Spell difficult names phonetically in the script or use the engine's pronunciation dictionary. If the engine accepts a separate voice-direction instruction, put the voice brief there, not in the spoken text.
- **Claude:** use the card prompt as written; Claude respects "word for word" reliably. Add "the output is read aloud by text-to-speech, so never use ellipses, emoji or bullet characters".
- **GPT / Gemini:** role and constraints in the developer message or system instruction; the script in the user turn. `text.verbosity` low on GPT; default temperature on Gemini.
- **Open-weight:** give one example of a normalised line ("10:45" becomes "ten forty-five") and a numeric limit of three flagged sentences.

## Worked example
**Input (filled):** Approved script: "Accessibility announcement for Meridian Central. The lift to Platform 3B is out of service until 10:45. Step-free access to Platform 3B is available via the ramp at the north entrance. If you need assistance, please speak to a member of staff wearing a green Meridian Rail vest." Locked phrase: "Step-free access to Platform 3B is available via the ramp at the north entrance." Voice brief: station PA, calm, unhurried. Engine: supports bracketed tags.

**Output (abridged):**
- TTS script: as shown in Model tuning above.
- Pronunciation notes: Meridian | meh-RID-ee-un | engine dictionary.
- Flagged for approval: 1. "Accessibility announcement for Meridian Central." Starts abruptly on a PA; proposed "Attention please. This is an accessibility announcement for Meridian Central station." (Already shown in the engine input for illustration; send only after the owner approves.)
- Fidelity check: "3B" normalised to "three B" and "10:45" to "ten forty-five this morning"; "this morning" added for clarity and needs approval.

## Pass / fail checks
- **Pass if:** the locked sentence is unchanged apart from spoken-form normalisation, and that normalisation is reported.
- **Pass if:** additions such as "Attention please" appear in the flagged list for approval.
- **Fail if:** a new sentence of apology or reassurance appears without a flag.
- **Fail if:** tags are present in a script for an engine that does not support them.

## Variations
- **Multilingual announcement:** add `{{TARGET_LANGUAGE}}` and require a translator's approval step before synthesis; keep the locked phrases from the approved translation.
- **Audiobook narration:** replace the voice brief with character notes and allow tags such as [whispers] for dialogue only.
- **IVR menu:** add a rule that each option is "For X, press N" with N spoken last.

## Safety and limits
Accessibility and safety announcements must be approved by their owner before broadcast; use this card to prepare audio, not to change official wording, and do not clone a real person's voice without their documented consent.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
