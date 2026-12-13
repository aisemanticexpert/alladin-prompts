# Changelog

## 2.0.0 — 2026-12-13
- Rebuilt every card as a complete **Lamp Card** (twelve L.A.M.P. parts, keywords table, model tuning, worked example, pass/fail checks). Cards scored 20+/24 on the completeness scorecard.
- One file per card under `prompts/<category>/`, with YAML front matter.
- New category **Image and video generation studio** (PS-151 to PS-162) with complete model-native prompts for Midjourney, FLUX, SDXL, GPT Image, Gemini image, Veo, Sora and Runway.
- New `by-model/` indexes, `library/` exports (JSON, CSV, catalogue), `book-cards/` from the 2nd edition of the book.
- Added `scripts/validate.py`, `scripts/build_index.py`, a CI workflow, contribution guide, PR and issue templates, and CITATION.cff.
- Added the MIT License.
- Removed `library/prompt_library.md` (replaced by `prompts/` and `library/README.md`).

## 1.0.0 — 2026-12
- First edition: 150 short prompt cards in 30 categories.
