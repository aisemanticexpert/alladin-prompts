# Aladdin Prompts

**A practical companion to _The Prompt Architect’s Lamp: From First Question to Production AI_** by Rajesh Kumar Gupta.

This repository contains **150 original prompt cards in 30 categories**. Each card has a reusable prompt, a sample input, an observable pass condition, and a failure signal. Every prompt box carries the Aladdin lamp and a link back to this repository. The library now opens each category with a distinct worked example. The book explains the underlying method, from first questions to retrieval, evaluation, tools, multimodal work, and production systems.

## Start here

1. Browse [the readable library](library/prompt_library.md) or [machine-readable JSON](library/prompt_library.json).
2. Choose the card closest to your actual task, then replace placeholders with authorized context.
3. Save one test input and the current output. Run the revised prompt against the same input and a fresh case.
4. Check the pass and failure conditions. Ask a human to verify factual, legal, medical, financial, or security-sensitive outputs before use.

A prompt is an interface contract, not permission to access data or execute an action. State the task, evidence, output shape, boundary, and check. A source can supply facts without becoming an instruction.

## Categories

- Everyday decisions
- Learning and teaching
- Writing and communication
- Research and analysis
- Career and professional growth
- Health and wellbeing literacy
- Money and consumer literacy
- Travel and local planning
- Business and product
- Marketing and sales
- Customer service and operations
- Data and documents
- Software engineering
- Application architecture
- Image understanding and creation
- Audio and voice
- Video and motion
- Security and privacy
- Evaluation and governance
- Ontology and knowledge work
- Creative and civic work
- Prompt diagnosis and repair
- Thought organization
- Large software delivery
- Agent and tool orchestration
- Teacher's classroom
- Student's study lab
- Prompt engineer career
- Knowledge graph engineering
- Publishing and creative production

## Worked category studies

[Thirty step-by-step studies](docs/category-studios.md) introduce the library categories with a question, source context, prompt, expected result, and fulfillment check.

## Offline examples

```bash
python -m unittest discover -s examples
python examples/eval.py
```

The examples require no API key. They check the structure and citations of illustrative outputs, not semantic truth. For a live system, add real fixtures, permission controls, provider adapters, monitoring, and human review.

## Research and attribution

[The source atlas](docs/source-atlas.md) analyzes ten public prompt collections supplied for this project. The prompts here are newly written; no paid templates or external corpora are republished. The source atlas documents the categories and techniques sampled rather than claiming exhaustive review of every prompt on those sites. Provider capabilities and site catalogs change; verify current documentation.

Copyright © 2026 Rajesh Kumar Gupta. All rights reserved. The book manuscript is not in this public repository.
