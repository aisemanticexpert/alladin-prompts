# The Completeness Scorecard

Use this worksheet to score any prompt before you share it, ship it or add it to a library. It takes five minutes. Photocopy it, or copy the table into your notes.

### How to score

Score each of the twelve parts 0, 1 or 2:

- **0, absent.** The part is missing, and the model has to guess it.
- **1, implied.** A reader could infer the part, but it is not stated: "keep it short" implies a length without giving one.
- **2, explicit.** The part is stated plainly enough that a stranger could check it. A part that is deliberately empty also scores 2 if the prompt says so and why ("Examples: none needed; the schema is enforced by the API").

Score what is on the page, not what the author meant. If you have to ask the author, it is not a 2.

### The worksheet

**Prompt name:** ______________________ **Version:** ______ **Scored by:** ______________ **Date:** __________

**Target model family and alias:** ________________________________________________

| Letter | # | Part | The question it answers | 0 | 1 | 2 | Evidence or note |
|---|---|---|---|---|---|---|---|
| **Lead** | 1 | Role | Who is doing the work, to what professional standard? | ☐ | ☐ | ☐ | |
| | 2 | Objective | What outcome, for what decision or use, and why does it matter? | ☐ | ☐ | ☐ | |
| | 3 | Audience | Who reads or uses the result, and what do they already know? | ☐ | ☐ | ☐ | |
| **Arm** | 4 | Context | What background governs the task: policy, domain, situation? | ☐ | ☐ | ☐ | |
| | 5 | Inputs | Is each piece of data named, typed and in its own slot? | ☐ | ☐ | ☐ | |
| | 6 | Prerequisites | What must exist before the prompt runs, and what should the model ask for if it is missing? | ☐ | ☐ | ☐ | |
| **Map** | 7 | Method | In what order should the work happen? (Goals for reasoning models, steps for smaller ones.) | ☐ | ☐ | ☐ | |
| | 8 | Constraints | What are the boundaries (scope, sources, length, tone, safety), each with its reason? | ☐ | ☐ | ☐ | |
| | 9 | Examples | Do one to five examples show the boundary, formatted exactly like the desired output? | ☐ | ☐ | ☐ | |
| **Prove** | 10 | Output contract | Is the exact shape stated: format, sections, schema, length, citation style? | ☐ | ☐ | ☐ | |
| | 11 | Acceptance tests | How does a person or a program decide pass or fail? | ☐ | ☐ | ☐ | |
| | 12 | Fallbacks | What happens when evidence is missing, conflicting or out of scope? | ☐ | ☐ | ☐ | |
| | | | **Subtotals** | | | | |

**Total (out of 24):** ________

**Lexicon check (not scored):** List the load-bearing keywords in the prompt and what each prevents. If you cannot name at least three, the constraints are probably vague.

______________________________________________________________________________

**Wick check (not scored):** Is the packaging right for the target family (where the rules go, delimiters, parameters)? ☐ yes ☐ no ☐ not yet checked

**The three zeros or ones to fix first:** 1. ____________ 2. ____________ 3. ____________

### Interpreting the score

| Total | Meaning | What to do |
|---|---|---|
| **20-24** | Production-ready specification | Test it on saved cases (normal, missing information, boundary) before release |
| **14-19** | Usable for personal work | Fix every zero before you share it; a colleague will hit the gap you skipped |
| **Below 14** | A wish, not a specification | Start from a Lamp Card template rather than patching the sentence |

Three notes on reading the number:

1. **Fix zeros before ones.** A zero is a decision the model makes for you. Fallbacks and acceptance tests are the most common zeros, and the most expensive.
2. **A high score is not a passing test.** The scorecard measures whether every part was considered, not whether the prompt works. A 22 that fails its boundary case is still a failing prompt.
3. **Completeness is not length.** A complete prompt can be short. Many parts can be one line, and the best repair is often a single sentence in the right slot.

---

