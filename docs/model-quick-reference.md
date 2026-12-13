# Model Quick Reference (December 2026)

**Read this first.** Everything in this appendix reflects vendor documentation reviewed on 12-13 December 2026. Model names, parameters and defaults change every few months, sometimes between minor releases. Treat each row as a starting point and check the vendor's current page (listed in Appendix E) before you rely on it in production. When this appendix and the vendor page disagree, the vendor page wins.

The task contract (the twelve parts) does not change between families. The packaging does.

### Claude (Anthropic; Claude 4.x-5.x: Opus, Sonnet, Haiku and newer tiers)

| Dimension | Guidance |
|---|---|
| Where rules go | Role in the system prompt (one sentence is enough); task in a user turn with XML-tagged sections |
| Delimiters | Descriptive XML tags: `<instructions>`, `<context>`, `<example>`, `<document index="n">` |
| Long documents | At the top of the prompt, question at the end; ask for relevant quotes before the answer |
| Examples | 3-5 diverse examples in `<example>` tags |
| Reasoning control | Adaptive thinking with the effort parameter; ask it to think thoroughly rather than scripting steps |
| Output control | Positive instructions; the prompt's own style leaks into the output (prose prompts get prose) |
| Instruction style | Calm, explanatory; explain why each rule exists |
| Prefill | Prefill of the final assistant turn is not supported from Claude 4.6 onward |
| Traps | Literal reading of verbs ("suggest changes" gets suggestions, "change this" gets edits); shouting over-triggers; vague action verbs make agents over-eager |

### GPT (OpenAI; GPT-5.x reasoning models and successors)

| Dimension | Guidance |
|---|---|
| Where rules go | Developer message (outranks the user): Identity, Instructions, Examples, Context, with context last so the fixed prefix caches |
| Structure | Short sections: Role, Goal, Success criteria, Constraints, Tools, Output, Stop rules |
| Delimiters | Markdown headers for structure; XML tags around reference content |
| Examples | Zero-shot first; add examples for complex formats |
| Reasoning control | `reasoning.effort` (from none up to xhigh/max, depending on model) |
| Output control | `text.verbosity` (low, medium, high); Structured Outputs with `json_schema` and `strict: true` |
| Agent eagerness | `<persistence>` to keep going; `<context_gathering>` with early-stop criteria or a tool budget to rein in |
| Instruction style | Precise, non-contradictory; no capitals for emphasis; avoid ALWAYS/NEVER for judgment calls |
| Traps | Contradictions burn reasoning; "think step by step" is unnecessary and can hurt |

### Gemini (Google; Gemini 3.x and successors)

| Dimension | Guidance |
|---|---|
| Where rules go | System instruction: persona, critical constraints and output format first |
| Delimiters | One style, used consistently (XML or Markdown); official template order: `<role>`, `<instructions>`, `<constraints>`, `<output_format>`, then `<context>`, `<task>` |
| Long documents | Data first; the question at the very end ("Based on the information above...") |
| Examples | Always include few-shot examples, formatted identically |
| Reasoning control | `thinking_level` |
| Sampling | Keep temperature at the default 1.0 on Gemini 3; newer models ignore custom sampling |
| Output control | Concise by default; JSON Schema with descriptive `description` fields and enums |
| Instruction style | Direct and plain; no persuasive filler |
| Traps | Lowering temperature on Gemini 3 can cause looping; mixing delimiter styles |

### Open-weight models (Llama, Qwen, DeepSeek, Mistral)

| Dimension | Llama | Qwen3 | DeepSeek-R1 | Mistral |
|---|---|---|---|---|
| Where rules go | The model's exact chat template; check system-role support | Exact chat template | Original R1: everything in the user turn; R1-0528 supports system prompts | Exact chat template |
| Reasoning control | Model-dependent; check the model card | `/think` and `/no_think` soft switches on hybrid models | Reasons in `<think>` blocks | Model-dependent |
| Sampling | Vendor settings from the model card | Thinking mode: temperature 0.6, top-p 0.95, top-k 20 | Temperature 0.6 | Vendor settings |
| Instruction style | Explicit, decomposed steps; numeric limits | Explicit steps; numeric limits | Goals in the user turn | Avoid contradictions; use a decision tree for branching rules |
| Traps | Wrong chat template | Greedy decoding on thinking models | Greedy decoding; a system prompt on the original R1 | Contradictory rules |

General guidance for all open-weight models: more examples and simpler wording than for frontier models; objective measures ("under 120 words") instead of blurry ones ("make it better"); shorter chunks of context with explicit references; never greedy decoding for reasoning models.

### Image models

| Model | Prompt shape | Negatives | Key controls | Text in image | Trap |
|---|---|---|---|---|---|
| Midjourney | Prose description, parameters at the end | `--no` parameter | `--ar`, `--stylize`, `--chaos`, `--sref`, `--raw` | Check the current version's docs | Parameters vary by version; check what the current version supports |
| FLUX | Natural-language paragraphs, most important content first | None: describe the positive opposite | Model settings in the API | Check the vendor guide | Writing "no X" invites X |
| Stable Diffusion / SDXL | Subject, style, context | `negative_prompt` | Weights such as `(term:1.3)`, guidance scale, seed | Check the vendor guide | Settings do not carry across checkpoints |
| GPT Image | Labelled sections: Scene, Subject, Details, Constraints | State constraints positively | Edits: "change only X" and list what stays the same | Exact text in quotes with placement and typography | Unlisted elements drift during edits |
| Gemini image ("Nano Banana") | Style, subject, setting, action, composition | Describe what you want | Reference images for character consistency | Quoted text with a named font | Characters drift without named references |

### Video and voice models

| Model | Prompt shape | Parameters vs prose | Sound | Trap |
|---|---|---|---|---|
| Veo | [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance] | Timestamped beats for multi-shot | Dialogue in quotes; `SFX:` and `Ambient noise:` lines | Negative phrasing |
| Sora | Brief a cinematographer: one camera move and one subject action per shot; name 3-5 palette colors | Duration and size are API parameters, not prose | Dialogue written into the shot description | Putting duration or size in the text |
| Runway | "[camera] shot of [subject] [action] in [environment]" | For image-to-video, describe motion only | n/a | Negative phrasing; re-describing the input image |
| OpenAI realtime voice agents | Labelled sections: Role & Objective, Personality & Tone, Language, Verbosity, Tools, Unclear audio, Escalation | Tools defined separately | Confirm before write actions; read identifiers back digit by digit | No instruction for unclear audio |
| ElevenLabs TTS | Text with bracketed delivery tags such as `[whispers]` | Voice settings in the API | Punctuation for pauses; normalize numbers before sending | Raw numbers and abbreviations read wrongly |

---

