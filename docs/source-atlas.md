# Source atlas: ten prompt collections, ten different lessons

This atlas examines the ten resources named for this edition. They contain changing collections, sometimes many thousands of entries. The analysis is of their public category structure, representative examples, documentation, and workflow patterns as observed in December 2026. It does not claim to inspect every item, copy paywalled prompts, or certify any marketplace seller's claims. The original prompts in this book were designed from task contracts and tests, not transcribed from these sites.

## 1. prompts.chat: the breadth of human jobs

The public category directory ranges from coding and web development to writing, business, education, image and video generation, productivity, health, and agent workflows. That breadth is its lesson. People do not arrive asking for a "few-shot technique"; they arrive with a job. A library should therefore let a reader enter by role or task, then show the underlying technique. Community prompts vary in quality and may encode assumptions that do not fit a reader's data or model. Our adaptation is a role-to-task index with a visible input, expected behavior, and failure check for every card. [W01]

## 2. DAIR.AI Prompt Hub: the method behind a template

DAIR.AI organizes foundational elements and techniques, including zero-shot and few-shot prompting, chaining, retrieval, tool use, and agent context. Its prompt examples illustrate that a template makes more sense when the reader knows *why* the technique is appropriate. This edition puts a failure mode before each technique: use examples when the decision boundary is unclear; use retrieval when the needed fact is absent; use a tool when arithmetic or a current state must be checked. Older technique pages may discuss chain-of-thought in ways that differ from current reasoning-model guidance, so test with the provider and model in use. [W02]

## 3. OpenAI Cookbook: prompts inside working systems

The Cookbook is organized around implementation: agents, evaluations, retrieval, audio, images, and tool use. The useful lesson is that a prompt is one component of a runnable workflow. A voice agent needs turn handling; a retrieval answer needs sources; a tool call needs a server implementation; an evaluation needs labeled cases. This book's repository therefore includes fixtures, deterministic checks, and a release manifest rather than a text-only gallery. Recipes are versioned examples, not permanent API specifications. [W03]

## 4. Claude Cookbook: clear roles and tool-aware workflows

Claude's recipes cover context management, tool discovery, programmatic tool calling, security review, and agent patterns. The current prompting guidance emphasizes clarity, examples, and structure when a prompt mixes instructions, context, and variable input. The lesson is to make boundaries legible and give an agent a narrow mission, stopping rule, and observable handoff. A tool schema and application permission gate enforce actions; prose alone does not. This book compares provider adapters on the same task contract instead of treating one model's favored syntax as a universal spell. [W04]

## 5. Fabric patterns: reusable named operations

Fabric groups repeatable operations as patterns that can be run on supplied content. A useful pattern has a recognizable verb, such as extract, analyze, or summarize, and a known output. Its modularity suggests a library organization around operations rather than vague personas. The limitation is equally important: a named pattern must still receive the right source, authority boundary, and task-specific test. Our cards use stable IDs and verbs, and the application chapters show how to chain small operations without losing evidence. [W05]

## 6. Gemini prompt design: input and modality matter

Google's guide distinguishes clear instructions, input types, examples, and iteration, with separate paths for image and video generation. It reinforces a provider-neutral lesson: a prompt is a request plus the actual input and output contract. Text, files, images, audio, and video do not share one review procedure. We use separate media briefs and quality checks, then compare provider-specific capabilities only after defining the job. [W06]

## 7. LangSmith Prompt Hub: version and deployment discipline

LangSmith's prompt management describes commits, staging and production environments, owners, and rollback. This is the missing half of many public prompt libraries. A useful template should have a version, a test set, and a record of what changed. Our companion catalog is a public teaching resource; a production team must add its own owner, schema, model configuration, evaluation, approval, and rollback. A popular prompt is not automatically a deployable one. [W07]

## 8. PromptHero: visual specificity and inspection

PromptHero exposes image and video prompts alongside visual outputs. The gallery demonstrates how composition, camera angle, lighting, motion, and style constraints affect media generation. It also shows a trap: a striking image can obscure a false product detail, unreadable lettering, or poor continuity. Our visual chapters separate generation brief from post-generation inspection and use precise typesetting for titles. We do not reproduce creators' prompt text or images. [W08]

## 9. AIPRM: business templates at scale

AIPRM's public directory includes writing, SEO, marketing, and business templates with engagement counts. A template can accelerate a first draft, but popularity and views do not prove that a claim is supported or that an output fits a particular company. Our marketing and sales cards require an approved claims ledger, an audience, and a measurable test. We treat "rank number one" or "100% unique" promises as claims to verify, not as outcomes produced by a prompt. [W09]

## 10. PromptBase: a market for specialized recipes

PromptBase sells individual prompts for text, code, images, and video. The marketplace illustrates that packaging, example outputs, and a narrow use case have value. It also makes quality hard to infer before a buyer sees a reproducible test. This book gives the reader a method to evaluate a paid or free prompt: identify inputs, inspect outputs on normal and boundary cases, check version and model dependence, and calculate the cost of adaptation. We did not use or reproduce paid prompt content. [W10]

## The synthesis

The ten resources suggest five complementary axes: **job** (who is trying to do what), **technique** (which failure is being addressed), **medium** (text, code, image, audio, video), **system boundary** (data, tools, permissions), and **lifecycle** (version, test, release, monitor). A professional library indexes all five. The first three help readers find a useful starting design. The last two decide whether it remains useful when embedded in a real application.

**[W01]** <https://prompts.chat/categories>  
**[W02]** <https://www.promptingguide.ai/prompts>  
**[W03]** <https://developers.openai.com/cookbook>  
**[W04]** <https://platform.claude.com/cookbook>  
**[W05]** <https://github.com/danielmiessler/Fabric>  
**[W06]** <https://ai.google.dev/gemini-api/docs/prompting-strategies>  
**[W07]** <https://docs.langchain.com/langsmith/manage-prompts>  
**[W08]** <https://prompthero.com/>  
**[W09]** <https://www.aiprm.com/prompts/>  
**[W10]** <https://promptbase.com/>
