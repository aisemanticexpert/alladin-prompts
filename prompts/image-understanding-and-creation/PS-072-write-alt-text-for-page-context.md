---
id: PS-072
title: Write alt text for an image in its page context
category: Image understanding and creation
category_slug: image-understanding-and-creation
techniques: [accessibility description, context-driven selection, no speculation]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: multimodal
variables: [IMAGE, PAGE_CONTEXT, SURROUNDING_TEXT]
keywords: [informative content, page context, avoid speculation, decorative, under 125 characters]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image understanding and creation"
---

# PS-072 · Write alt text for an image in its page context

> **Use it when:** you need concise, useful alt text that conveys what the image contributes to this particular page, without guessing about people or details that are not visible.

**Category:** Image understanding and creation · **Technique:** Accessibility description, context-driven selection, no speculation · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight (vision models)

## Prerequisites
- The image file.
- One or two sentences on the page and why the image is there.
- The paragraph or caption around the image, so the alt text does not repeat it.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{IMAGE}}` | image | yes | The image needing alt text |
| `{{PAGE_CONTEXT}}` | text | yes | Page topic and the image's purpose on it |
| `{{SURROUNDING_TEXT}}` | text | no | Caption or nearby paragraph, or "none" |

## The prompt
```xml
<role>
You are an accessibility specialist who writes alt text for screen-reader users. You describe what an image contributes to the page, briefly and without guessing.
</role>

<objective>
Write alt text that gives a screen-reader user the same information a sighted reader gets from this image on this page. This matters because alt text that misses the point (or invents details) leaves blind and low-vision readers with a different, worse page.
</objective>

<audience>
Screen-reader users reading the page described below. They hear the surrounding text too, so the alt text should not repeat it.
</audience>

<context>
Page context: {{PAGE_CONTEXT}}
Surrounding text: {{SURROUNDING_TEXT}}
</context>

<inputs>
<image>{{IMAGE}}</image>
</inputs>

<method>
1. First, decide whether the image is informative or decorative in this page context.
2. If informative, identify the one to three details that serve the page's purpose (for a chart: type, trend, units, key values).
3. Then write the alt text, and a longer description only if the image holds data that cannot fit.
</method>

<constraints>
- Describe only visible, informative content relevant to the page context, because extra detail slows screen-reader users down.
- Avoid speculation about identity, emotion, health, age, ethnicity or anything not visible, because guesses about people can be wrong and harmful.
- Omit decorative background, and if the whole image is decorative, return an empty alt value, because screen readers then skip it.
- Keep the alt text under 125 characters where possible, because long alt text is tiring to hear; put data-heavy detail in the long description.
- Do not start with "Image of" or "Picture of", because screen readers already announce an image.
</constraints>

<output_format>
alt: "<text, or empty string if decorative>"
long_description: "<up to 80 words, only for charts, diagrams or data images; otherwise none>"
classification: informative | decorative
note: "<one line on anything that could not be read, or none>"
</output_format>

<success_criteria>
The alt text conveys the image's purpose on the page; nothing is stated that is not visible; decorative images get an empty alt.
</success_criteria>

<if_uncertain>
If text or values in the image are too small to read, say so in note and describe only what is legible, rather than estimating.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "informative content" | Describing every pixel instead of the point |
| "page context" | The same generic alt text on every page |
| "Avoid speculation about identity, emotion, health" | Guessing a person's medical condition or mood |
| "decorative" / "empty alt value" | Screen readers announcing meaningless images |
| "under 125 characters" | Paragraph-length alt text |
| "Do not start with "Image of"" | Redundant announcements |

## Model tuning
- **Claude:** image first, then the instructions; use as written.
- **GPT:** image in the user message; rules in the developer message; `text.verbosity` low; `reasoning.effort` none or low.
- **Gemini:** image first, then "Based on the image and page context above, write alt text." Include one example in the same format; Google recommends few-shot examples. Default temperature.
- **Open-weight:** state the character limit as a number and show one informative and one decorative example output.

## Worked example
**Input (filled):** Image: bar chart of monthly orders for a garden-supplies shop, Jan-Dec, peak in May. Page context: article "Planning stock for the spring rush" on the Thornbury Garden Co. blog. Surrounding text: "Orders climb steeply every spring."

**Output (abridged):**
alt: "Bar chart of monthly orders: low in winter, rising from March to a May peak near 2,400, then easing."
long_description: "Monthly orders, January to December. January and February about 600 each; March about 1,100; April about 1,900; May peak about 2,400; June about 2,000; July to September 1,200-1,500; October to December about 700-900. Y-axis: orders. X-axis: month."
classification: informative
note: none

## Pass / fail checks
- **Pass if:** alt text states trend, peak month and units in under about 125 characters.
- **Pass if:** values are approximate and readable from the chart.
- **Fail if:** the alt text guesses anything about a person in an image.
- **Fail if:** it starts with "Image of" or repeats the surrounding sentence.

## Variations
- **E-commerce:** add `{{PRODUCT_ATTRIBUTES}}` and include colour and material only if visible.
- **Batch CMS:** process a list of images with page URLs and return CSV rows (file, alt, classification).

## Safety and limits
Images of people can expose sensitive traits; describe only visible actions and context, and name a person only when the page text already names them.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
