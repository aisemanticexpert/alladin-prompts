---
id: PS-074
title: Brief a cover image with a clear title area and no lettering
category: Image understanding and creation
category_slug: image-understanding-and-creation
techniques: [art direction brief, thumbnail-first composition, typography separation]
difficulty: Intermediate
best_on: [gpt-image, gemini-image, midjourney, flux, stable-diffusion]
modality: image
variables: [COVER_CONCEPT, GENRE_AND_MOOD, PALETTE, FOCAL_POINT, TITLE_AREA, ASPECT_RATIO, STYLE_REFERENCE]
keywords: [no text, empty title area, thumbnail, single focal point, palette]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Image understanding and creation"
---

# PS-074 · Brief a cover image with a clear title area and no lettering

> **Use it when:** you need cover art for a book, report or podcast that reads at thumbnail size and leaves a clean area where a designer will set the title in real type.

**Category:** Image understanding and creation · **Technique:** Art direction brief, thumbnail-first composition, typography separation · **Difficulty:** Intermediate · **Best on:** GPT Image, Gemini image, Midjourney, FLUX, Stable Diffusion XL

## Prerequisites
- A one-sentence cover concept (the visual idea, not the plot summary).
- Genre and mood, a palette of three to five named colours, and the single focal point.
- Where the title and author name will go (for example, top third), and the final aspect ratio (2:3 is common for book covers).
- Optional: a style reference image you own or are licensed to use.
- A designer or layout tool for the typography; the image model supplies art only.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{COVER_CONCEPT}}` | text | yes | One-sentence visual idea |
| `{{GENRE_AND_MOOD}}` | text | yes | Genre and two or three mood words |
| `{{PALETTE}}` | list | yes | Three to five named colours |
| `{{FOCAL_POINT}}` | text | yes | The one element the eye should land on |
| `{{TITLE_AREA}}` | text | yes | Region kept clear for typography, for example "top third" |
| `{{ASPECT_RATIO}}` | text | yes | For example 2:3 |
| `{{STYLE_REFERENCE}}` | text or image | no | Description or owned reference image, or "none" |

## The prompt
```xml
<role>
You are a cover art director and illustrator. You design images that work as a small retail thumbnail first and as a full-size cover second, and you leave typography to the typesetter.
</role>

<objective>
Create cover art for this concept: {{COVER_CONCEPT}}. The image must be recognisable at thumbnail size and leave a clean, calm area for the title. This matters because covers are chosen from small grids, and generated lettering is unreliable, so the title will be set separately in real type.
</objective>

<audience>
Browsers scanning a grid of small cover thumbnails, and the designer who will place the title and author name on top of this art.
</audience>

<context>
Genre and mood: {{GENRE_AND_MOOD}}
Style reference: {{STYLE_REFERENCE}}
</context>

<inputs>
<palette>{{PALETTE}}</palette>
<focal_point>{{FOCAL_POINT}}</focal_point>
<title_area>{{TITLE_AREA}}</title_area>
<aspect_ratio>{{ASPECT_RATIO}}</aspect_ratio>
</inputs>

<method>
1. Place a single focal point ({{FOCAL_POINT}}) in the lower two thirds, large enough to read at thumbnail size.
2. Keep {{TITLE_AREA}} as a smooth, low-detail field of one palette colour so type will sit cleanly on it.
3. Build the image from the palette only, with strong value contrast between the focal point and its background.
4. Use simple, bold shapes and one light source so the composition survives reduction.
</method>

<constraints>
- No text, letters, numbers, logos, signatures or watermarks anywhere in the image, because the title is set separately and generated lettering is often misspelled.
- Keep the title area empty of detail and texture, because busy backgrounds make type illegible.
- Use only the named palette colours and their tints, because the cover must match the series and brand.
- One focal point only, because competing subjects disappear at thumbnail size.
- Keep important elements away from the outer edges, because printers trim and retailers crop.
</constraints>

<output_format>
One image at aspect ratio {{ASPECT_RATIO}}, full bleed, with {{TITLE_AREA}} left as a clean field and no lettering of any kind.
</output_format>

<success_criteria>
At 120 pixels wide the focal point is still recognisable; the title area is calm enough for type; no text-like marks appear; colours match the palette.
</success_criteria>

<if_uncertain>
If the concept cannot fit with a clear title area, simplify the background rather than shrinking the focal point.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "No text, letters, numbers, logos" | Garbled pseudo-lettering baked into the art |
| "title area" / "smooth, low-detail field" | Title type fighting a busy background |
| "thumbnail size" | Detailed art that becomes mush in a retail grid |
| "single focal point" | Several small subjects that cancel each other out |
| "only the named palette colours" | Off-brand colours that break a series look |
| "away from the outer edges" | Key elements lost to trim or crop |

## Model tuning
The examples below fill the card for one brief: a cover for a non-fiction book about clear thinking with AI. Concept: a small brass oil lamp whose light forms a precise geometric path into darkness. Palette: deep navy, warm brass, soft amber, off-white. Title area: top third. Aspect: 2:3.

- **GPT Image:** use labelled sections and state the constraints plainly; request a portrait size (for example `size="1024x1536"`, `quality="high"`) instead of describing the ratio in prose.
  ```text
  Scene: A dark, calm space of deep navy, fading gently to a slightly lighter navy at the top.
  Subject: A small antique brass oil lamp sits in the lower third, slightly left of centre. Its warm flame casts a beam of soft amber light that forms a precise path of thin geometric lines stretching up and to the right into the darkness.
  Details: Smooth matte surfaces, one light source (the flame), strong contrast between the glowing lamp and the navy background, simple bold shapes, subtle film grain. Palette limited to deep navy, warm brass, soft amber and off-white.
  Composition: Portrait book cover, full bleed. The top third is an empty, smooth navy field reserved for the title. Keep the lamp and light path well inside the edges.
  Constraints: No text, letters, numbers, logos, signatures or watermarks anywhere in the image.
  ```
- **Gemini image:** lead with style, then subject, setting, action and composition, in natural sentences; set the aspect ratio in the image generation config where your API exposes it.
  ```text
  A refined editorial illustration with a calm, modern feel. A small antique brass oil lamp rests in the lower third of the frame, slightly left of centre, its flame glowing warm amber. The lamp sits in a deep navy space that grows slightly lighter towards the top. From the flame, a beam of soft amber light unfolds into a precise path of thin geometric lines rising up and to the right. Lighting comes only from the flame, giving strong contrast and gentle shadows. The upper third of the image is a smooth, empty navy area kept clear for a book title. Portrait 2:3 book cover composition with every key element well inside the edges. The image contains no words, letters, numbers or logos. Colours: deep navy, warm brass, soft amber, off-white.
  ```
- **Midjourney:** prose first, parameters at the end; use `--no` for the lettering exclusion and `--ar` for the ratio. Check which parameters your current version supports before running.
  ```text
  minimalist editorial book cover illustration, a small antique brass oil lamp in the lower third, its warm amber flame casting a precise geometric path of thin light lines rising into deep navy darkness, single light source, strong contrast, smooth empty navy upper third, bold simple shapes, matte texture, palette of deep navy, warm brass, soft amber and off-white --ar 2:3 --stylize 150 --raw --no text, letters, words, typography, logo, watermark, signature
  ```
- **FLUX:** one natural-language paragraph, most important content first; FLUX has no negative prompt, so describe the positive opposite (a smooth, unmarked field) rather than listing what to avoid.
  ```text
  A small antique brass oil lamp glowing with a warm amber flame sits in the lower third of a portrait book cover, slightly left of centre. From the flame, a beam of soft amber light forms a precise path of thin geometric lines rising up and to the right into a deep navy darkness. The single light source creates strong contrast and gentle shadows on smooth matte surfaces. The upper third of the image is a perfectly smooth, plain, unmarked field of deep navy, clean and calm, ready for typography to be added later. Minimalist editorial illustration style, bold simple shapes, limited palette of deep navy, warm brass, soft amber and off-white, all key elements kept well inside the frame edges.
  ```
- **Stable Diffusion XL:** subject, style and context in the prompt, weights for emphasis, exclusions in `negative_prompt`; use an SDXL-native portrait size and a moderate guidance scale.
  ```text
  prompt: (small antique brass oil lamp:1.3) in lower third, warm amber flame, precise geometric path of thin light lines rising into deep navy darkness, (empty smooth navy upper third:1.2), minimalist editorial book cover illustration, single light source, strong contrast, bold simple shapes, matte texture, palette deep navy, brass, amber, off-white
  negative_prompt: text, letters, words, typography, watermark, logo, signature, cluttered background, multiple lamps, people, frame, border, lowres, blurry
  settings: width=832, height=1216, guidance_scale=6.5, steps=30, fixed seed recorded for reproducibility
  ```

## Worked example
**Input (filled):** Concept: a small brass oil lamp whose light forms a precise geometric path into darkness. Genre and mood: non-fiction, technology; calm, precise, hopeful. Palette: deep navy, warm brass, soft amber, off-white. Focal point: the lamp and its flame. Title area: top third. Aspect: 2:3. Style reference: none.

**Output (abridged):** A 2:3 image: deep navy field, lighter towards the top; brass lamp in the lower left third with a bright amber flame; thin amber lines fan up and right, ending below the top third. The top third is a smooth navy band with no marks. At 120 pixels wide, the glowing lamp remains the clear focal point. Designer note recorded with the image: model, version, full prompt, seed and size.

## Pass / fail checks
- **Pass if:** no letters or letter-like marks appear anywhere, including on the lamp.
- **Pass if:** the top third is plain enough for white or brass title type.
- **Fail if:** the model adds a title, author name or fake publisher logo.
- **Fail if:** the focal point is unrecognisable at thumbnail size.

## Variations
- **Series covers:** keep palette and composition fixed and vary only the focal object; on Midjourney add `--sref` with the first approved cover, and on Gemini image supply it as a reference image.
- **Podcast square:** set aspect to 1:1 and move the title area to the top quarter, since podcast apps show tiny squares.
- **Back cover extension:** generate a matching wide image and crop for spine and back, keeping the palette identical.

## Safety and limits
Use only reference images you own or are licensed to use, avoid naming living artists as styles to imitate, and check your publisher's and retailer's rules on disclosing AI-generated cover art.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
