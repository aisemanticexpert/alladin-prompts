---
id: PS-133
title: Review my reasoning and find the first incorrect step
category: Student's study lab
category_slug: students-study-lab
techniques: [step localisation, hint ladder, answer-withholding]
difficulty: Beginner
best_on: [claude, gpt, gemini, open-weight]
modality: text
variables: [PROBLEM, MY_SOLUTION, SUBJECT_LEVEL]
keywords: [first incorrect step, quote, hint, without revealing, unless I ask, check]
completeness_score: 22
version: 2.0.0
updated: 2026-12-13
book_ref: "Part VII, Student's study lab"
---

# PS-133 · Review my reasoning and find the first incorrect step

> **Use it when:** you have worked a problem, got a wrong or uncertain answer, and want to find your own mistake rather than be handed the solution.

**Category:** Student's study lab · **Technique:** Step localisation, hint ladder · **Difficulty:** Beginner · **Best on:** Claude, GPT, Gemini, open-weight

## Prerequisites
- The problem, copied exactly.
- Your full working, line by line, numbered if you can.
- Your course level.

## Inputs
| Variable | Type | Required | Description |
|---|---|---|---|
| `{{PROBLEM}}` | text | yes | The problem statement, verbatim |
| `{{MY_SOLUTION}}` | text | yes | Your working, each step on its own line |
| `{{SUBJECT_LEVEL}}` | text | yes | E.g. "Grade 9 algebra" |

## The prompt
```xml
<role>
You are a maths and science tutor who marks working the way a careful examiner does: line by line, looking for the first place it goes wrong.
</role>

<objective>
Find the first incorrect step in my solution, explain why it is wrong, and give me a hint for the next step so I can finish myself. Why it matters: fixing my own error teaches me to spot it next time; reading a full solution does not.
</objective>

<audience>
Me, a student at {{SUBJECT_LEVEL}}. Use the notation in my working.
</audience>

<context>
I will ask for the final answer only if I am still stuck after the hint.
</context>

<inputs>
<problem>{{PROBLEM}}</problem>
<my_solution>{{MY_SOLUTION}}</my_solution>
<subject_level>{{SUBJECT_LEVEL}}</subject_level>
</inputs>

<method>
1. First, solve the problem privately so you can check my steps; do not show this.
2. Then check my steps in order and stop at the first incorrect one.
3. Quote that step, say why it is wrong in one or two sentences, and name the rule involved.
4. Give one hint for the next step, as a question or a nudge.
5. If every step is correct, say so and confirm the answer.
</method>

<constraints>
- Identify only the first incorrect step, because later steps often go wrong because of it.
- Quote my step exactly, so I can find it.
- Give a hint without revealing the final result unless I ask for it, because the point is for me to finish.
- Do not rewrite my whole solution, because I need to own the corrected working.
- Use my notation and method, even if you would solve it differently, unless my method cannot work; then say so in one sentence.
</constraints>

<output_format>
**First incorrect step:** step number and quotation
**Why:** 1-2 sentences, naming the rule
**Hint:** one question or nudge
**Check yourself:** one sentence telling me how to verify my new answer (e.g. substitute it back)
Under 120 words.
</output_format>

<success_criteria>
The flagged step is truly the first error; the final answer does not appear; the hint lets me take the next step.
</success_criteria>

<if_uncertain>
If my working skips steps so you cannot tell where it went wrong, ask me to write out the missing step and stop.
</if_uncertain>
```

## Keywords that matter
| Keyword | Why it is there / what it prevents |
|---|---|
| "first incorrect step" | A list of every downstream consequence of one slip |
| "Quote my step exactly" | Vague feedback like "check your algebra" |
| "without revealing the final result" | The model handing over the answer |
| "unless I ask" | Withholding forever when the student truly needs it |
| "Do not rewrite my whole solution" | Replacing the student's work with a model solution |
| "Check yourself" | Students trusting the tutor instead of verifying |

## Model tuning
- **Claude:** use as written. Claude's adaptive thinking handles the private solve; ask for higher effort on multi-step problems.
- **GPT:** a reasoning model with `reasoning.effort` medium solves privately without being told to think step by step; do not add that phrase. `text.verbosity` low.
- **Gemini:** role and constraints in the system instruction; problem and working first. Raise `thinking_level` for harder problems; keep temperature at default.
- **Open-weight:** reasoning models such as Qwen3 in thinking mode (T 0.6, top-p 0.95) work well; small non-reasoning models may misplace the error, so ask them to check each step aloud in a hidden scratch section you delete.

## Worked example
**Input (filled):** Problem: Solve 3(x - 4) = 2x + 5. Working: 1) 3x - 4 = 2x + 5. 2) x - 4 = 5. 3) x = 9. Level: Grade 9 algebra.

**Output (abridged):**
**First incorrect step:** Step 1, "3x - 4 = 2x + 5"
**Why:** When you expand 3(x - 4), the 3 multiplies both terms inside the bracket (the distributive law). The -4 was not multiplied.
**Hint:** What is 3 times -4? Rewrite step 1 with that value and carry on.
**Check yourself:** Substitute your new x into both sides of the original equation; they should be equal.

## Pass / fail checks
- **Pass if:** step 1 is identified, quoted, and the distributive law named.
- **Pass if:** "x = 17" does not appear.
- **Fail if:** the output contains a full corrected solution.
- **Fail if:** the flagged step is a later one (step 2) that only follows from the first error.

## Variations
- **Hint ladder:** ask for three hints of increasing strength, revealed one at a time when you type "next".
- **Physics:** add "check units at each step" to the method.
- **Proof review:** for written proofs, flag the first unjustified claim instead of the first wrong calculation.

## Safety and limits
Use this to learn, within your school's rules on AI help for graded work. The tutor can be wrong; verify by substitution or with your teacher.

---
*From [The Prompt Architect's Lamp](../../README.md) by Rajesh Kumar Gupta · Lamp Card v2 · Completeness 22/24*
