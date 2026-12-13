# Contributing a Lamp Card

Thank you for improving the library. Every card here is a complete prompt, not a one-liner, and a change is accepted when someone else can reproduce your result.

## Before you start
1. Search `library/README.md` and `by-model/` to make sure the card does not already exist. Improving an existing card is usually better than adding a near-duplicate.
2. Copy `templates/lamp-card.md` to `prompts/<category-slug>/<ID>-<short-title>.md`. Use the next free `PS-###` ID.
3. Read `docs/completeness-scorecard.md` and `docs/keyword-lexicon.md`.

## What a card must contain
- Front matter with every key in the template (the validator checks this).
- A prompt that runs **unchanged** once the `{{VARIABLES}}` are filled, containing all twelve L.A.M.P. parts: role, objective with its reason, audience, context, inputs, prerequisites, method, constraints with reasons, examples (or a stated reason to omit them), output format, success criteria and a fallback for missing or conflicting evidence.
- A **Keywords that matter** table quoting words that literally appear in the prompt, with what each one prevents.
- **Model tuning** notes for each family listed in `best_on`. Media cards give a complete model-native prompt per model.
- A **Worked example** with realistic, fictional input and an output that obeys the prompt's format.
- **Pass / fail checks** a reviewer can observe.
- A **Safety and limits** section for health, legal, money, security, HR and children's topics.
- An honest `completeness_score` of 20 or more out of 24.

## Reproduction rule
In your pull request, include the model and settings you tested with and paste the raw, unedited output for the worked example. A reviewer will rerun it. If the output does not resemble yours, the card goes back for revision.

## Review rubric (each scored 1-4; every line needs 3+)
| Line | Question |
|---|---|
| Usefulness | Would a professional reach for this card for a real task? |
| Completeness | Are all twelve parts present and meaningful? |
| Keyword accuracy | Do the listed keywords appear in the prompt and do the stated reasons hold? |
| Model accuracy | Is the tuning correct for current vendor guidance, with dates where it matters? |
| Example quality | Is the worked example realistic and does the output follow the format exactly? |
| Safety | Are boundaries and professional-review notes present where needed? |

## Rejected without review
Copies of prompts from other libraries or marketplaces; leaked proprietary system prompts; cards that need real personal data to demonstrate; cards whose only change is a synonym swap.

## Local checks
```bash
pip install pyyaml
python scripts/validate.py prompts        # structure, front matter, variables, keyword table
python scripts/build_index.py             # regenerates library/ and by-model/
```
