---
title: Research brief for The Prompt Architect's Lamp (2nd edition)
compiled: 2026-12-13
note: Condensed from vendor documentation and library pages fetched 12-13 December 2026. Verify model names and parameters against the vendor page before print; these change every few months.
---

# Research brief: ten libraries and model-specific prompting (December 2026)

## Part 1. The ten libraries: what each teaches

| # | Library | How one entry is structured | The lesson for a prompt writer | Caution | What our repo borrows |
|---|---|---|---|---|---|
| 1 | **prompts.chat** (formerly awesome-chatgpt-prompts; ~176k GitHub stars, Nov 2026; code MIT, prompt data CC0) | CSV columns `act, prompt, for_devs, type, contributor`; "I want you to act as..." persona; typed variables `${Name:default}` | One opening sentence of role + task sets a whole persona; a flat open data export is what made it the most forked prompt dataset | No target model, version or eval; many 2022-era persona prompts | CSV/JSON export beside Markdown; typed variables with defaults; CC0/CC-BY prompt licence; contributor field |
| 2 | **DAIR.AI Prompt Engineering Guide / Prompt Hub** (~80k stars; 13 languages) | Background, Prompt, Template (`{input}`), Code/API with model + sampling params, Reference | Name the technique behind every prompt so readers learn transferable patterns | Hub examples dated (gpt-4, 2023); parameters but no results or evals | Technique tags linked to explanations; CITATION.cff |
| 3 | **OpenAI Cookbook** (~77k stars; developers.openai.com/cookbook) | Notebooks + `registry.yaml` (title, path, slug, tags, authors, date); PRs scored 1-4 on relevance, uniqueness, clarity, correctness, completeness | GPT-5 guide: contradictory or vague instructions damage reasoning models more than older ones; use XML-like sections (`<context_gathering>`, `<persistence>`) and metaprompting for minimal edits | Advice is model-generation specific and ages fast | Central registry index; published review rubric; CI hygiene checks |
| 4 | **Claude Cookbook** incl. **metaprompt** (~55k stars) | Metaprompt: multi-shot examples of `<Task>`, `<Inputs>`, `<Instructions>`; model first writes `<Inputs>` (minimal variables), then `<Instructions Structure>` (plan, long inputs before the instructions about them), then `<Instructions>`; variables `{$VARIABLE}` | Plan the variables and their placement before writing instructions; ask for justification before a score | Generated prompts are drafts; prefill now rejected on Claude 4.6+, so recipes must be re-checked | Model aliases not dated IDs; link checking; AI review in CI |
| 5 | **Fabric Patterns** (~44k stars; 240+ patterns) | Folder `verb_noun/system.md` with `# IDENTITY and PURPOSE`, `# STEPS`, `# OUTPUT INSTRUCTIONS`, `# INPUT` | One fixed skeleton with numeric output rules ("exactly 15 words") makes prompts composable in a pipe | No per-pattern metadata, versions or evals | One folder/file per prompt, verb-noun names, lintable section skeleton |
| 6 | **Google Gemini prompt design** (ai.google.dev) | Strategy docs + a 29-entry prompt gallery linking to AI Studio | "Prompts without few-shot examples are likely less effective"; format examples identically | Gallery shows no system instruction, model or parameters | "Open in playground" link idea; iteration checklist (rephrase, analogous task, reorder) |
| 7 | **LangSmith Prompt Hub** | Prompt = messages + variables (f-string or mustache) + optional model config, tools, output schema; every save is a commit; movable tags; `staging`/`production` environments | Treat prompts as deployable code: immutable commits, movable tags, promotion, pull by `name:production` | Platform lock-in; public hub unreviewed | Semver per prompt, CHANGELOG, model config and schema stored beside the template |
| 8 | **PromptHero** (image/video search: Midjourney, FLUX, SD, Veo, Sora, Nano Banana, Kling...) | Image + prompt + model (+ for SD: negative prompt, seed, sampler, steps, CFG, size) | A media prompt is not reproducible without its generation settings | Optimised for looks; settings do not carry across model versions | `model`, `model_version`, `negative_prompt`, `seed`, `aspect_ratio` fields for media prompts |
| 9 | **AIPRM** (browser extension; claims 2M+ users, 4,500+ public prompts) | Title, teaser, hint, template with placeholders; profiles inject company details | Separate what the user sees (teaser, hint) from what the model sees (template); inject stable context via profiles | Inconsistent counts; SEO-heavy; closed | `description` + `usage_hint` fields; typed variables; reusable profile include |
| 10 | **PromptBase** (marketplace; claims 350k+ prompts) | Variables in [brackets]; one filled test prompt; raw unedited example outputs that vary in subject; reviewer re-runs | A sellable prompt holds the style fixed while the subject varies, and someone else can reproduce it | Closed, paid, no reuse licence; value decays as models improve | Reproduction as the acceptance test; mandatory filled example; explicit rejection criteria |

**What makes the most-starred prompt repos succeed:** a README that works as a funnel (pitch, quick start, categorised index, integrations, contributing, licence); a folder taxonomy that matches how users search (by task, capability, model); a central metadata index; CI that lints structure and links; a clear licence for prompt text; low-friction contribution with a published rubric.

## Part 2. How each model family wants to be prompted

### Claude (Anthropic; Claude 4.x-5.x, Fable/Opus/Sonnet/Haiku)
- Role in the system prompt; one sentence is enough. Separate parts with descriptive **XML tags** (`<instructions>`, `<context>`, `<example>`, `<document index="n">`).
- **Explain why** a rule exists ("read aloud by text-to-speech, so never use ellipses") instead of bare commands.
- Long documents at the **top**, question at the **end** (Anthropic reports up to 30% quality gains on multi-document inputs). Ask for relevant quotes before the answer.
- 3-5 diverse examples in `<example>` tags.
- Newer Claude models follow instructions **literally**: "suggest changes" yields suggestions; "change this function" yields edits.
- Thinking: adaptive thinking + effort parameter; avoid hand-scripted step plans. Prefill of the final assistant turn is not supported from 4.6 onward.
- Avoid shouting ("CRITICAL: you MUST"), which now over-triggers; say what to do rather than what not to do; the style of the prompt leaks into the output.

### GPT (OpenAI; GPT-5.x reasoning models and successors)
- Developer message (outranks user): Identity, Instructions, Examples, Context; context last so the fixed prefix caches.
- GPT-5.x guides recommend short sections: Role, Goal, Success criteria, Constraints, Tools, Output, Stop rules. Markdown headers for structure, XML tags around reference content.
- Parameters do work prose cannot: `reasoning.effort` (none to xhigh/max), `text.verbosity` (low/medium/high), Structured Outputs (`json_schema`, `strict: true`).
- Do not ask reasoning models to "think step by step"; it is unnecessary and can hurt. Remove contradictions: the model burns reasoning reconciling them. Avoid ALWAYS/NEVER for judgment calls.
- Agentic eagerness is tunable: `<persistence>` to keep going, `<context_gathering>` with early-stop criteria or a tool budget to rein in.
- Try zero-shot first; add examples for complex formats.

### Gemini (Google; Gemini 3.x and successors)
- Critical constraints, persona and output format first or in the system instruction; data first and the question at the very end ("Based on the information above...").
- Pick one delimiter style (XML or Markdown) and use it consistently. Official template: `<role>`, `<instructions>`, `<constraints>`, `<output_format>`, then `<context>`, `<task>`.
- Keep temperature at the default 1.0 on Gemini 3 (lower can loop); newer models ignore custom sampling. Control depth with `thinking_level`.
- Google recommends always including few-shot examples, formatted identically. Direct, plain instructions; no persuasive filler. Less verbose by default.
- Structured output: JSON Schema with descriptive `description` fields and enums.

### Open-weight models (Llama, Qwen, DeepSeek, Mistral)
- Use the model's exact **chat template**; check whether a system role is supported (original DeepSeek-R1: put everything in the user turn; R1-0528 supports system prompts).
- Use vendor sampling settings, never greedy decoding for reasoning models (Qwen3 thinking: T 0.6, top-p 0.95, top-k 20; DeepSeek-R1: T 0.6).
- Smaller models need explicit, decomposed steps and objective measures ("under 120 words") instead of blurry ones ("make it better"). Mistral: avoid contradictions; use a decision tree.
- Qwen3 hybrid models: `/think` and `/no_think` soft switches.

### Image models
- **Midjourney**: prose plus parameters at the end (`--ar`, `--stylize`, `--chaos`, `--sref`, `--no`, `--raw`); parameters, not prose, control aspect, stylisation and references. Check which parameters the current version supports.
- **FLUX**: natural-language paragraphs, most important content first; no negative prompts, describe the positive opposite ("empty, deserted street", not "no people").
- **Stable Diffusion / SDXL**: subject, style, context; `negative_prompt`; weights like `(term:1.3)`; guidance scale.
- **GPT Image**: labelled sections (Scene, Subject, Details, Constraints); exact text in quotes with placement and typography; when editing, "change only X" and list what must stay the same.
- **Gemini image ("Nano Banana")**: style, subject, setting, action, composition; quoted text with named font; named characters with references for consistency.

### Video and voice
- **Veo**: [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]; dialogue in quotes; `SFX:` and `Ambient noise:` lines; timestamped beats for multi-shot.
- **Sora**: brief a cinematographer; duration and size are API parameters, not prose; one camera move and one subject action per shot; name 3-5 palette colours.
- **Runway**: "[camera] shot of [subject] [action] in [environment]"; for image-to-video describe motion only; positive phrasing.
- **Realtime voice agents** (OpenAI): labelled sections (Role & Objective, Personality & Tone, Language, Verbosity, Tools, Unclear audio, Escalation); confirm before write actions; read identifiers back digit by digit.
- **TTS (ElevenLabs)**: bracketed delivery tags (`[whispers]`), punctuation for pauses, normalise numbers before sending.

## Part 3. Principles that hold across every family
1. State goal, audience, success criteria and format explicitly.
2. Separate instructions, data and examples with one consistent delimiter style.
3. Stable instructions first; long documents before the final question.
4. Prefer positive phrasing; describe what you want.
5. Remove contradictions and shouting.
6. Explain why a rule exists.
7. With reasoning models, give goals and tune effort as a parameter rather than scripting chain of thought.
8. Use API parameters for what parameters control (schema, effort, aspect ratio, duration).
9. Examples must match the output format exactly and vary in content.
10. Change one thing at a time and test against saved cases.
11. Re-check vendor defaults with every new model generation.

## Key URLs
- Claude prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Claude metaprompt: https://platform.claude.com/cookbook/misc-metaprompt
- OpenAI prompt engineering: https://developers.openai.com/api/docs/guides/prompt-engineering
- OpenAI GPT-5 prompting guide: https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide
- OpenAI reasoning best practices: https://developers.openai.com/api/docs/guides/reasoning-best-practices
- Gemini prompting strategies: https://ai.google.dev/gemini-api/docs/prompting-strategies
- Gemini 3 guide: https://ai.google.dev/gemini-api/docs/gemini-3
- DAIR.AI guide: https://www.promptingguide.ai
- prompts.chat: https://github.com/f/prompts.chat
- Fabric: https://github.com/danielmiessler/fabric
- LangSmith prompts: https://docs.langchain.com/langsmith/manage-prompts
- PromptHero: https://prompthero.com
- AIPRM: https://www.aiprm.com
- PromptBase guidelines: https://promptbase.com/prompt-guidelines
- Mistral prompting: https://docs.mistral.ai/guides/prompting_capabilities
- Qwen quickstart: https://qwen.readthedocs.io/en/latest/getting_started/quickstart.html
- DeepSeek-R1 model card: https://huggingface.co/deepseek-ai/DeepSeek-R1
- FLUX prompting: https://docs.bfl.ai/guides/prompting_summary
- GPT Image prompting: https://developers.openai.com/api/docs/guides/image-prompting
- Gemini image prompt guide: https://deepmind.google/models/gemini-image/prompt-guide/
- Veo prompt guide: https://deepmind.google/en/models/veo/prompt-guide/
- Sora 2 prompting: https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide
- Runway prompt guide: https://academy.runwayml.com/prompt-guide
- OpenAI voice prompting: https://developers.openai.com/api/docs/guides/voice-prompting
- ElevenLabs best practices: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
