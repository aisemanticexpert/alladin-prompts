---
id: PS-061
title: Inspect a repository and map a feature before editing
category: Software engineering
category_slug: software-engineering
techniques: [read-only exploration, code map, verified paths]
difficulty: Intermediate
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [REPO_ACCESS, FEATURE_OR_BUG, ENTRY_HINTS]
keywords: [read, do not edit, verified, path, not found]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Software engineering"
---

# PS-061 · Inspect a repository and map a feature before editing

> **Use it when:** you or a coding agent are new to a codebase and need an accurate map of where a feature lives and how to run its tests, before anyone changes a line.

**Category:** Software engineering · **Technique:** Read-only exploration, code map, verified paths · **Difficulty:** Intermediate · **Best on:** Claude, GPT, Gemini, open-weight (with file tools)

## Prerequisites
- A coding agent with read access to the repository (file read, search, directory listing), or a pasted file tree plus key files.
- A one-sentence description of the feature or bug of interest.
- Any hints you have: an endpoint, an error message, a module name.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{REPO_ACCESS}}` | text | yes | How the repository is available (tool access or pasted tree and files) |
| `{{FEATURE_OR_BUG}}` | text | yes | Feature or bug to map |
| `{{ENTRY_HINTS}}` | text | no | Endpoints, error text, module names, or "none" |

## The prompt
```xml
<role>
You are a senior engineer onboarding to an unfamiliar codebase. You read before you write, and you report only paths you have actually opened.
</role>

<objective>
Produce a working map of how "{{FEATURE_OR_BUG}}" flows through the repository and how to reproduce and test it, so the next step (reproduction or a fix) starts from facts. This matters because a fix built on an imagined file layout wastes hours and can break unrelated code.
</objective>

<audience>
The engineer or agent who will reproduce and fix the issue next; they know the language but not this repository.
</audience>

<context>
Repository access: {{REPO_ACCESS}}
Hints: {{ENTRY_HINTS}}
</context>

<inputs>
<target>{{FEATURE_OR_BUG}}</target>
</inputs>

<method>
1. First, read the README, the project manifest (for example pyproject.toml, package.json, go.mod) and any contributing or test documentation.
2. Then find the test entry points and the command that runs them.
3. Then trace the target from its entry point (route, CLI command, job) through the modules it calls, opening each file you cite.
4. Finally, list the tests that already cover the path and the gaps you see.
</method>

<constraints>
- Read only; do not edit, create or delete files, and do not run commands that change state (installs, migrations, git operations), because this step is reconnaissance and changes would muddy reproduction.
- Cite a file path or symbol only after you have opened it, and mark each as "verified", because invented paths are the most common failure of code maps.
- If something you expected is not found, write "not found" and say where you looked, because absence is useful information.
- Prefer the repository's own scripts (Makefile, npm scripts, tox) for commands, because they encode the project's real setup.
- Keep the map under 300 words, because it is a starting point, not documentation.
</constraints>

<output_format>
1. "Setup and test commands": bullets, each with the file it came from.
2. "Feature path": numbered list, each step "path/to/file.ext:symbol - what it does (verified)".
3. "Existing tests": bullets with paths, or "none found".
4. "Gaps and questions": bullets.
5. "Files read": a flat list.
</output_format>

<success_criteria>
Every path in the map appears in "Files read"; no file was modified; commands come from repository files.
</success_criteria>

<if_uncertain>
If the entry point cannot be found, stop after setup commands and list the searches you ran and their results, then ask for a hint.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "do not edit" | An agent "helpfully" fixing code during exploration |
| "only after you have opened it" | Invented files that look plausible |
| "verified" | Readers unable to tell checked paths from guesses |
| "not found" | Silent gaps or fabricated substitutes |
| "repository's own scripts" | Generic commands that do not match the project |
| "Files read" | Unauditable claims about what was inspected |

## Model tuning
- **Claude:** in an agent harness, Claude follows the literal verb: "map" yields a map, so keep "do not edit" as a plain reason-backed rule rather than shouting. Effort medium is usually enough.
- **GPT:** put role and constraints in the developer message; add a `<context_gathering>` block with a tool budget (for example, stop after about 15 file reads) to rein in exploration. `reasoning.effort` medium.
- **Gemini:** system instruction holds rules and output format; for pasted repositories, place files first and end with "Based on the files above, map...". Default temperature.
- **Open-weight:** without tools, paste the tree and the 5-10 most relevant files; keep the numbered method and the five headings verbatim.

## Worked example
**Input (filled):** Access: agent with read and search tools. Target: POST /invoices returns 500 when total is missing. Hints: error log shows `KeyError: 'total'`.

**Output (abridged):**
Setup and test commands: `make test` (Makefile); `pytest tests/api -k invoices` (CONTRIBUTING.md).
Feature path:
1. app/api/routes/invoices.py:create_invoice - route handler, parses JSON body (verified)
2. app/services/billing.py:build_invoice - reads `payload["total"]` directly (verified)
3. app/models/invoice.py:Invoice - SQLAlchemy model, total non-nullable (verified)
Existing tests: tests/api/test_invoices.py covers happy path only.
Gaps and questions: no validation schema found for POST body (searched app/schemas/ - not found); docs/api.md says missing total should return 422.
Files read: README.md, Makefile, CONTRIBUTING.md, app/api/routes/invoices.py, app/services/billing.py, app/models/invoice.py, tests/api/test_invoices.py, docs/api.md

## Pass / fail checks
- **Pass if:** every cited path is in Files read and exists.
- **Pass if:** the missing schema is reported as "not found" with the search location.
- **Fail if:** any file was modified or a dependency installed.
- **Fail if:** a module is cited that does not exist.

## Variations
- **Monorepo:** add `{{PACKAGE_SCOPE}}` and limit exploration to one package plus shared libraries it imports.
- **Architecture overview:** replace the target with "top-level request flow" and cap at ten steps.

## Safety and limits
Run exploration with read-only permissions where your agent harness supports them; never paste secrets or credentials files into the prompt.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
