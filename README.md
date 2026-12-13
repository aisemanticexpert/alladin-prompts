<p align="center"><img src="assets/lamp_icon.svg" width="96" alt="Aladdin lamp"></p>

<h1 align="center">Aladdin Prompts: The Lamp Library</h1>

<p align="center"><b>162 complete, tested-format prompts for Claude, GPT, Gemini, open-weight models, and image, video and voice models.</b><br/>
Every prompt stands alone, names the keywords that do the work, and tells you how to tune it for each model family.</p>

<p align="center">Companion to <i>The Prompt Architect's Lamp: From First Question to Production AI</i> (2nd edition) by Rajesh Kumar Gupta</p>

---

## Why this library is different

Most prompt collections give you a sentence to copy. A sentence leaves the model to guess the audience, the method, the output shape and what to do when evidence is missing. Each card here is a **Lamp Card**: a complete prompt built on the twelve-part **L.A.M.P.** framework.

| Letter | Parts | Question it answers |
|---|---|---|
| **L — Lead** | Role · Objective · Audience | Who does the work, for what outcome, for whom? |
| **A — Arm** | Context · Inputs · Prerequisites | What does the model need on its desk? |
| **M — Map** | Method · Constraints · Examples | How should the work proceed, within what limits? |
| **P — Prove** | Output contract · Acceptance tests · Fallbacks | What does done look like, and what if evidence is missing? |

Plus two layers that run through every card:
- **The lexicon:** a "Keywords that matter" table showing the load-bearing words in the prompt (*only*, *unknown*, *verbatim*, *before*...) and what each one prevents.
- **The wick:** "Model tuning" notes, because Claude, GPT, Gemini, open-weight and media models read prompts differently. Media cards include complete, model-native prompts for Midjourney, FLUX, SDXL, GPT Image, Gemini image, Veo, Sora and Runway.

Every card scores **20 or more out of 24** on the [completeness scorecard](docs/completeness-scorecard.md) and passes the [validator](scripts/validate.py) in CI.

## Quick start

1. Find a card in the [catalogue](library/README.md), or browse [by model](by-model/README.md) or by category (below).
2. Read its **Prerequisites** and gather the **Inputs**.
3. Paste **The prompt**, fill the `{{VARIABLES}}`, and run it unchanged on one real case.
4. Check the output against **Pass / fail checks**. Then adapt using **Model tuning** and **Variations**, one change at a time.

## Anatomy of a card

```
prompts/everyday-decisions/PS-001-compare-two-purchases.md
├── front matter: id, category, techniques, difficulty, best_on, modality, variables, keywords, completeness_score, version
├── Use it when · Prerequisites · Inputs (typed variables)
├── The prompt            (XML-tagged, all twelve parts, copy-paste ready)
├── Keywords that matter  (word → what it prevents)
├── Model tuning          (Claude · GPT · Gemini · open-weight · media models)
├── Worked example        (filled input + realistic output)
├── Pass / fail checks · Variations · Safety and limits
```

See a full example: [PS-001 · Compare two purchases on the facts you supplied](prompts/everyday-decisions/PS-001-compare-two-purchases.md).

## Browse by category

| Category | Cards | IDs |
|---|---|---|
| [Everyday decisions](prompts/everyday-decisions/) | 5 | PS-001–PS-005 |
| [Learning and teaching](prompts/learning-and-teaching/) | 5 | PS-006–PS-010 |
| [Writing and communication](prompts/writing-and-communication/) | 5 | PS-011–PS-015 |
| [Research and analysis](prompts/research-and-analysis/) | 5 | PS-016–PS-020 |
| [Career and professional growth](prompts/career-and-professional-growth/) | 5 | PS-021–PS-025 |
| [Health and wellbeing literacy](prompts/health-and-wellbeing-literacy/) | 5 | PS-026–PS-030 |
| [Money and consumer literacy](prompts/money-and-consumer-literacy/) | 5 | PS-031–PS-035 |
| [Travel and local planning](prompts/travel-and-local-planning/) | 5 | PS-036–PS-040 |
| [Business and product](prompts/business-and-product/) | 5 | PS-041–PS-045 |
| [Marketing and sales](prompts/marketing-and-sales/) | 5 | PS-046–PS-050 |
| [Customer service and operations](prompts/customer-service-and-operations/) | 5 | PS-051–PS-055 |
| [Data and documents](prompts/data-and-documents/) | 5 | PS-056–PS-060 |
| [Software engineering](prompts/software-engineering/) | 5 | PS-061–PS-065 |
| [Application architecture](prompts/application-architecture/) | 5 | PS-066–PS-070 |
| [Image understanding and creation](prompts/image-understanding-and-creation/) | 5 | PS-071–PS-075 |
| [Audio and voice](prompts/audio-and-voice/) | 5 | PS-076–PS-080 |
| [Video and motion](prompts/video-and-motion/) | 5 | PS-081–PS-085 |
| [Security and privacy](prompts/security-and-privacy/) | 5 | PS-086–PS-090 |
| [Evaluation and governance](prompts/evaluation-and-governance/) | 5 | PS-091–PS-095 |
| [Ontology and knowledge work](prompts/ontology-and-knowledge-work/) | 5 | PS-096–PS-100 |
| [Creative and civic work](prompts/creative-and-civic-work/) | 5 | PS-101–PS-105 |
| [Prompt diagnosis and repair](prompts/prompt-diagnosis-and-repair/) | 5 | PS-106–PS-110 |
| [Thought organization](prompts/thought-organization/) | 5 | PS-111–PS-115 |
| [Large software delivery](prompts/large-software-delivery/) | 5 | PS-116–PS-120 |
| [Agent and tool orchestration](prompts/agent-and-tool-orchestration/) | 5 | PS-121–PS-125 |
| [Teacher's classroom](prompts/teachers-classroom/) | 5 | PS-126–PS-130 |
| [Student's study lab](prompts/students-study-lab/) | 5 | PS-131–PS-135 |
| [Prompt engineer career](prompts/prompt-engineer-career/) | 5 | PS-136–PS-140 |
| [Knowledge graph engineering](prompts/knowledge-graph-engineering/) | 5 | PS-141–PS-145 |
| [Publishing and creative production](prompts/publishing-and-creative-production/) | 5 | PS-146–PS-150 |
| [Image and video generation studio](prompts/image-and-video-generation-studio/) | 12 | PS-151–PS-162 |

## Browse by model

| Family | Cards | How it reads a prompt |
|---|---|---|
| [Claude](by-model/claude.md) | 160 | XML tags, documents first and question last, explain why, calm wording |
| [GPT](by-model/gpt.md) | 160 | Developer message, Markdown headers, `reasoning.effort`, `text.verbosity`, Structured Outputs |
| [Gemini](by-model/gemini.md) | 160 | System instruction, data first, default temperature, `thinking_level`, few-shot always |
| [Open-weight](by-model/open-weight.md) | 142 | Exact chat template, vendor sampling, numbered steps, numeric limits |
| [Image models](by-model/README.md) | 11 | Midjourney parameters, FLUX positive-only, SDXL negatives, GPT Image sections, Gemini image references |
| [Video models](by-model/README.md) | 7 | Veo formula and audio cues, Sora shot briefs with API-set duration, Runway motion-only |

## Also in this repository

- [`book-cards/`](book-cards/): the 50 Lamp Cards printed in the book's chapters, by chapter.
- [`docs/master-prompt.md`](docs/master-prompt.md): the master prompt used to write the book, with the analysis of what makes a prompt complete.
- [`docs/keyword-lexicon.md`](docs/keyword-lexicon.md) · [`docs/model-quick-reference.md`](docs/model-quick-reference.md) · [`docs/completeness-scorecard.md`](docs/completeness-scorecard.md) · [`docs/research-brief-2026-12.md`](docs/research-brief-2026-12.md)
- [`library/prompt_library.json`](library/prompt_library.json) and [`library/prompts.csv`](library/prompts.csv): machine-readable exports of every card, prompt text included.
- [`templates/lamp-card.md`](templates/lamp-card.md): start a new card here.
- [`examples/`](examples/): offline contract checks and a small evaluation harness (`python -m unittest discover -s examples`).

## Standing on the shoulders of ten libraries

This library borrows one lesson from each of the collections analysed in the book: a flat machine-readable export (prompts.chat), technique tags (DAIR.AI Prompt Engineering Guide), a review rubric and registry (OpenAI Cookbook), plan-the-variables-first metaprompting (Claude Cookbook), one fixed skeleton per prompt (Fabric), few-shot discipline for Gemini (Google prompt design), versioned prompts with promotion (LangSmith), settings recorded beside media prompts (PromptHero), separating the user's hint from the model's template (AIPRM), and reproduction as the acceptance test (PromptBase). All cards here are original.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: copy the template, keep all twelve parts, quote real keywords, include a worked example with raw output, run `python scripts/validate.py prompts` and `python scripts/build_index.py`.

## A note on model guidance

Model tuning reflects vendor documentation reviewed on 12–13 December 2026. Names, parameters and defaults change with each model generation; when a card and the vendor's current page disagree, trust the vendor page and open an issue.

A prompt is an interface contract, not permission to access data or take an action. Health, legal, financial and security cards keep a professional-review boundary.

## License and citation

Released under the [MIT License](LICENSE). To cite the library, see [CITATION.cff](CITATION.cff).
