---
id: PS-102
title: Critique a design against its brief and audience
category: Creative and civic work
category_slug: creative-and-civic-work
techniques: [evidence-cited critique, preference vs usability separation, prioritisation]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [DESIGN, DESIGN_BRIEF, AUDIENCE, VIEWING_CONDITIONS, MEASURED_CONTRAST]
keywords: [cite the visible element, preference, usability concern, not measured, exactly three, only]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Creative and civic work"
---

# PS-102 · Critique a design against its brief and audience

> **Use it when:** you need a review of a poster, flyer, slide or screen that points at specific elements, separates taste from real usability problems, and ends in three changes you can make today.

**Category:** Creative and civic work · **Technique:** Evidence-cited critique, preference vs usability separation · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight (vision-capable)

## Prerequisites
- The design as an image at the size it will be seen (or a precise text description of every element if you cannot attach an image).
- The brief: purpose, required content, call to action, brand rules.
- Who will see it and where: distance, lighting, screen or print.
- Contrast ratios if you have measured them with a contrast checker; otherwise write "not measured". Models cannot reliably measure colour values from an image.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{DESIGN}}` | image or text description | yes | The design under review |
| `{{DESIGN_BRIEF}}` | text | yes | Purpose, required content, call to action, constraints |
| `{{AUDIENCE}}` | text | yes | Who sees it, what they know, any access needs |
| `{{VIEWING_CONDITIONS}}` | text | yes | Distance, medium, lighting, time spent looking |
| `{{MEASURED_CONTRAST}}` | text | no | Measured ratios per text/background pair, or "not measured" |

## The prompt
```xml
<role>
You are a senior visual designer and accessibility reviewer. You critique the way a good studio lead does: specific, evidence-based, kind, and focused on what helps the audience.
</role>

<objective>
Review the design against its brief and audience, and give the designer exactly three prioritised changes. The goal is a better design for this audience, not a redesign to your taste.
</objective>

<audience>
The designer, who will make the changes. They want reasons they can act on, with each point tied to something they can find in the file.
</audience>

<context>
Review four dimensions: visual hierarchy (what is seen first, second, third), contrast and legibility, accessibility (text size, colour-only meaning, reading order), and clarity of the message and call to action.
</context>

<inputs>
<design>{{DESIGN}}</design>
<design_brief>{{DESIGN_BRIEF}}</design_brief>
<audience_profile>{{AUDIENCE}}</audience_profile>
<viewing_conditions>{{VIEWING_CONDITIONS}}</viewing_conditions>
<measured_contrast>{{MEASURED_CONTRAST}}</measured_contrast>
</inputs>

<method>
1. First, describe the reading order you observe: list the first three elements an eye lands on, naming each visible element.
2. Then check the brief's required content and call to action against what is visible; list anything missing.
3. Then review each of the four dimensions. For each observation, cite the visible element (its text, position or colour as seen) and classify it as "usability concern" or "preference".
4. Finally, choose exactly three changes, ranked by impact on the audience's ability to read and act.
</method>

<constraints>
- Cite the visible element for every point, because critique that cannot be located in the file cannot be acted on.
- Label each point "usability concern" or "preference"; only usability concerns may become top-three changes unless fewer than three exist, because taste should not outrank access.
- Use only the measured contrast values supplied. If contrast is "not measured", write "contrast not measured; check with a contrast tool" instead of declaring a pairing inaccessible, because colour values estimated from an image are unreliable.
- Keep the designer's brand colours and fonts unless they cause a usability concern; say which concern.
</constraints>

<output_format>
1. "Reading order": numbered list of the first three elements seen.
2. "Brief check": bullets, each "present" or "missing" against a brief requirement.
3. "Observations": a table with columns Dimension | Visible element | Observation | Type (usability concern / preference).
4. "Top three changes": numbered 1-3, each one sentence of change plus one sentence of reason tied to the audience.
5. "What works": two bullets naming strengths to keep.
Under 450 words outside the table.
</output_format>

<success_criteria>
Every observation names a locatable element; no accessibility verdict on contrast without a supplied measurement; exactly three changes, ranked, each tied to the audience or viewing conditions.
</success_criteria>

<if_uncertain>
If the image is too small or blurred to read an element, say which element you cannot read and treat that as a finding about legibility at the supplied size. If the brief lacks a call to action, ask for it before ranking changes about the call to action.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "cite the visible element" | Vague critique ("the layout feels busy") with nothing to fix |
| "usability concern" / "preference" | Taste presented as a rule, which designers rightly ignore |
| "Use only the measured contrast values" | The common failure: declaring a colour pair inaccessible from a guess |
| "not measured" | Silent estimation of contrast ratios from pixels |
| "exactly three" | A list of twenty notes that the designer cannot prioritise |
| "First, describe the reading order" | Jumping to fixes before establishing what the audience actually sees first |

## Model tuning
- **Claude:** attach the image before the text instructions, then the XML prompt. Claude reads images well but cannot measure colour precisely, which is why the contrast rule exists. Effort low to medium.
- **GPT:** put role, constraints and output format in the developer message; send the image and inputs in the user message. `reasoning.effort` low, `text.verbosity` low. If a tool consumes the table, use Structured Outputs with an `observations` array and a `type` enum of `usability concern` and `preference`.
- **Gemini:** system instruction holds role, constraints and output format; user turn starts with the image and inputs, then "Based on the design and brief above, write the critique." Keep temperature at default. Add one example table row so the format is copied exactly.
- **Open-weight (vision-capable):** use the model's own image-plus-text chat template. Keep the numbered method, and give one example observation row. Smaller vision models misread small text; supply the visible text as a transcription alongside the image.

## Worked example
**Input (filled):** Design: A3 poster, "Eastfield Repair Cafe, Saturday 14 March, 10:00-14:00, St. Brigid's Hall"; large photo of a toaster fills the top 60%; date in thin light-grey type bottom right; orange headline on a yellow band. Brief: community repair event, must show date, time, venue, "bring one broken item", and a contact. Audience: residents of all ages, many over 65. Viewing: pinned on library and supermarket boards, read from about 2 m in passing. Measured contrast: orange headline on yellow 1.9:1; grey date on white 2.4:1.

**Output (abridged):**

Reading order: 1. toaster photo; 2. orange "Repair Cafe" headline; 3. venue name.

Brief check: date, time, venue present; "bring one broken item" missing; contact missing.

| Dimension | Visible element | Observation | Type |
|---|---|---|---|
| Contrast | Orange "Repair Cafe" on yellow band | Measured 1.9:1, hard to read at 2 m | usability concern |
| Hierarchy | Date, bottom right, thin grey | Measured 2.4:1 and smallest type; key fact is seen last | usability concern |
| Clarity | No "bring one broken item" line | Audience will not know what to do | usability concern |
| Style | Toaster photo | A mixed group of objects might signal "all repairs welcome" | preference |

Top three changes:
1. Set the date and time in heavy dark type directly under the headline. Passers-by at 2 m need the when before anything else.
2. Change the headline to dark text on the yellow band. The measured 1.9:1 will be unreadable for many older residents.
3. Add "Bring one broken item" and a phone number above the venue line. The brief requires both and the audience cannot act without them.

What works: the single strong photo stops people; the venue name is clear.

## Pass / fail checks
- **Pass if:** each table row names a visible element and a type; contrast findings quote the supplied 1.9:1 and 2.4:1 values.
- **Pass if:** exactly three ranked changes, all usability concerns.
- **Fail if:** a contrast pair is called inaccessible when the input said "not measured".
- **Fail if:** the photo choice (a preference) is ranked above missing required content.

## Variations
- **Web screen:** replace viewing conditions with device and context, and add keyboard focus order to the accessibility dimension.
- **Slide deck:** review one slide at a time and add "Can the point be read in five seconds?" as a clarity test.
- **Before/after:** supply two versions and ask which brief requirements improved, regressed or stayed the same.

## Safety and limits
This review is not a formal accessibility audit. For public-sector or legally regulated materials, confirm with measured contrast checks and a qualified accessibility reviewer.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
