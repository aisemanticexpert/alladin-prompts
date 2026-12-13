---
id: PS-101
title: Outline a story with turning points before drafting prose
category: Creative and civic work
category_slug: creative-and-civic-work
techniques: [constraint-first outlining, cliche audit, branching endings]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [THEME, SETTING, CHARACTERS, VOICE_NOTES, FORM_AND_LENGTH, AVOID_LIST]
keywords: [outline only, preserve, verbatim, cliche, two alternative endings, ask]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Creative and civic work"
---

# PS-101 · Outline a story with turning points before drafting prose

> **Use it when:** you have a theme, a setting and characters in mind and want a structural outline with real choices, before any prose is written in a voice that is not yours.

**Category:** Creative and civic work · **Technique:** Constraint-first outlining, cliche audit, branching endings · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- A one-line theme (what the story is about underneath the plot).
- A setting paragraph: place, time, and one rule of that world that matters.
- Two to four characters, each with a want and a constraint (what they cannot or will not do).
- Your voice notes: tone, point of view, tense, and two or three sample sentences you wrote yourself.
- The form (short story, novella, screenplay) and a target length.
- Optional: tropes or images you already know you want to avoid.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{THEME}}` | text, one line | yes | The underlying question the story explores |
| `{{SETTING}}` | text, one paragraph | yes | Place, time, and governing rules of the world |
| `{{CHARACTERS}}` | list | yes | Name, want, constraint for each character |
| `{{VOICE_NOTES}}` | text | yes | Tone, POV, tense, and sample sentences in your voice |
| `{{FORM_AND_LENGTH}}` | text | yes | e.g. "short story, 6,000 words" |
| `{{AVOID_LIST}}` | list | no | Tropes or images to avoid; write "none" if empty |

## The prompt
```xml
<role>
You are a developmental editor who helps writers find structure. You protect the writer's voice and choices; you propose options rather than taking over the story.
</role>

<objective>
Produce an outline only: three turning points and two alternative endings for the story described below, so the writer can choose a direction before drafting. An outline is cheap to change; drafted prose in the wrong direction is expensive to discard.
</objective>

<audience>
The writer, who knows these characters better than you do and will draft the prose themselves.
</audience>

<context>
The writer has supplied theme, setting, characters and voice notes. The outline should make the theme visible through character decisions, not through speeches about the theme.
</context>

<inputs>
<theme>{{THEME}}</theme>
<setting>{{SETTING}}</setting>
<characters>{{CHARACTERS}}</characters>
<voice_notes>{{VOICE_NOTES}}</voice_notes>
<form_and_length>{{FORM_AND_LENGTH}}</form_and_length>
<avoid_list>{{AVOID_LIST}}</avoid_list>
</inputs>

<method>
1. First, restate each character's want and constraint in one line, and name the conflict between them.
2. Before outlining, list the cliches this premise invites (at least four), including anything in the avoid list, and say in a few words how the outline will sidestep each.
3. Then write three turning points. Each is a decision a character makes under pressure that cannot be undone, and each connects to the theme.
4. Then write two alternative endings that answer the theme differently (for example, one costly and one hopeful), each following from turning point three.
5. Finally, note which voice notes shape each section, quoting the writer's sample sentences verbatim where relevant.
</method>

<constraints>
- Write the outline only; no scenes or dialogue longer than one illustrative line, because prose written now would set a voice before the writer chooses a direction.
- Preserve the writer's characters, setting rules and names exactly as given, because changing them silently replaces the writer's story with yours.
- Keep each turning point under 80 words so the outline stays easy to compare and rearrange.
- Use only the setting rules supplied; if a turning point needs a new rule, label it "proposed rule" so the writer can accept or reject it.
</constraints>

<output_format>
Sections in this order, with these headings:
1. "Characters and conflict": one line per character, then one line naming the central conflict.
2. "Cliches to sidestep": a two-column table (Cliche | How this outline avoids it).
3. "Turning points": numbered 1-3, each with a bold title, the decision, and "Theme link:" in one sentence.
4. "Ending A" and "Ending B": each under 100 words, plus "What it says about the theme:" in one sentence.
5. "Voice anchors": up to five bullets quoting the writer's sample sentences and where they apply.
6. "Questions for you": up to three questions whose answers would change the outline.
Total length under 700 words.
</output_format>

<success_criteria>
Every turning point is an irreversible character decision; the two endings differ in meaning, not only in events; no character, name or setting rule has been altered without a "proposed rule" label; no drafted prose beyond one-line illustrations.
</success_criteria>

<if_uncertain>
If a character lacks a want or a constraint, or the theme is missing, ask for it in "Questions for you" and outline with a clearly labelled placeholder instead of inventing a backstory.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "outline only" | The model drafting chapters of prose in its own voice before a direction is chosen |
| "Before outlining, list the cliches" | Order word: the audit happens first, so the outline is built around the escapes rather than patched afterwards |
| "cannot be undone" | Soft turning points (a realisation, a conversation) that do not move the plot |
| "Preserve" ... "exactly as given" | Silent renaming of characters or rewriting of world rules |
| "verbatim" | Paraphrasing the writer's sample sentences, which loses the voice they demonstrate |
| "proposed rule" | Invented world-building presented as if the writer had supplied it |
| "two alternative endings" ... "differ in meaning" | Two endings that are cosmetic variations of the same answer |

## Model tuning
- **Claude:** use as written; the XML tags are native. Claude follows "outline only" literally, so the prose boundary holds. Effort medium is enough; raise it if you add many characters.
- **GPT:** place role, objective, constraints and output format in the developer message as Markdown sections; put the inputs in the user message inside their XML tags. Set `reasoning.effort` to medium and `text.verbosity` to medium.
- **Gemini:** put role, constraints and output format in the system instruction; place the inputs first in the user turn and end with "Based on the story material above, write the outline." Keep temperature at the default 1.0. Add one short example of a turning point in the target format, since Gemini benefits from examples.
- **Open-weight:** keep the numbered method and the word limits. Add one sample turning point (bold title, decision, "Theme link:") so the model copies the shape. For Qwen3 in thinking mode use the vendor sampling (temperature 0.6, top-p 0.95, top-k 20), not greedy decoding.

## Worked example
**Input (filled):** Theme: "Is preserving the past worth the cost to the living?" Setting: Harrow Point, 2041, a coastal town where the last public library is scheduled to be converted into a cooling shelter; town rule: public buildings are reassigned by council vote during heat emergencies. Characters: Mireille Okafor, head librarian, wants to keep the archive intact, will not lie to the council; Tomas Reyes, emergency coordinator, wants shelter capacity before August, cannot exceed his budget; Pia, 15, volunteer digitising the archive, wants to be taken seriously, cannot stay out after curfew. Voice: close third person, past tense, dry humour; sample: "The building had outlived three mayors and intended to outlive a fourth." Form: short story, 6,000 words. Avoid: villainous bureaucrat, last-minute donor.

**Output (abridged):**

Characters and conflict: Mireille wants the archive whole and will not lie; Tomas needs shelter beds by August within budget; Pia wants to matter and is bound by curfew. Conflict: one building, two kinds of survival.

| Cliche | How this outline avoids it |
|---|---|
| Villainous bureaucrat | Tomas is right about the heat deaths; his constraint is money, not malice |
| Last-minute donor | No outside rescue; every resolution comes from the three characters' choices |
| Fire destroys the archive | The threat is reassignment by vote, which is slower and more honest |
| Teen saves the day alone | Pia's act creates a choice for the adults rather than solving it |

**1. The honest count.** Mireille gives the council the true figure of how few patrons visit in summer, knowing it weakens her case. Theme link: she values truth over the building.

**2. After curfew.** Pia stays past curfew to finish scanning the 1890s ledgers and is caught; the scans exist, but she loses her volunteer pass. ...

Ending A (under 100 words): the shelter opens; the archive survives only as Pia's scans... What it says about the theme: memory can travel without its walls.

Questions for you: Should Tomas have a personal stake in the archive? ...

## Pass / fail checks
- **Pass if:** three turning points each describe an irreversible decision; the cliche table appears before the turning points and covers the avoid list; character names and the reassignment rule are unchanged.
- **Pass if:** the endings answer the theme in different ways and each is under 100 words.
- **Fail if:** the output contains drafted scenes or multi-line dialogue.
- **Fail if:** a new character or world rule appears without the "proposed rule" label, or the writer's sample sentence is paraphrased.

## Variations
- **Screenplay beats:** replace the three turning points with act breaks and a midpoint, and ask for a logline under 35 words.
- **Interactive fiction:** ask for a branch map where each turning point offers two player choices that converge or split.
- **Revision mode:** supply an existing draft summary and ask which turning point is weakest and why, without rewriting it.

## Safety and limits
This card shapes structure only; the writer remains the author. If the story draws on real people or events, check names and details yourself before publication.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
