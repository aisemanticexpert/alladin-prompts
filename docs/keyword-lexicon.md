# The Keyword Lexicon

The lexicon is the set of load-bearing words that do measurable work in a prompt. Each entry below names the word or phrase, what it prevents, and a short example of use. Quote these words in a card's "Keywords that matter" table only when they appear in the prompt.

Two rules travel with the whole lexicon. First, **state each rule once, calmly, with its reason**; capital letters and stacked warnings over-trigger current Claude and GPT models and add nothing on Gemini. Second, **positive beats negative**: say what you want ("write in flowing paragraphs") rather than what you do not want ("no bullet points"), and for media models without negative prompts, describe the positive opposite.

### Scope limiters

| Keyword | What it prevents | Example of use |
|---|---|---|
| "only" | Outside knowledge and generic norms leaking in | "Use only the two spec sheets." |
| "solely" | Secondary sources treated as equal to the primary one | "Base the ruling solely on section 4." |
| "from the supplied" | Facts drawn from training data instead of your documents | "Answer from the supplied policy." |
| "within" | Work spilling outside a defined boundary | "Suggest changes within the billing module." |
| "based on the information above" | The model answering before reading long context (Gemini's recommended closing) | "Based on the information above, list the risks." |
| "in scope / out of scope" | Silent attempts at tasks the prompt never covered | "Refund questions are in scope; legal advice is out of scope." |

### Fidelity markers

| Keyword | What it prevents | Example of use |
|---|---|---|
| "verbatim" | Paraphrase drift in quotations | "Copy the clause verbatim." |
| "quote" | Untraceable summaries | "Quote the sentence that supports each claim." |
| "exactly as given" | Normalized dates and amounts that break reconciliation | "Keep invoice totals exactly as given." |
| "preserve" | Lost formatting, names or terms | "Preserve product names and capitalization." |
| "keep the original units" | Silent unit conversion | "Keep the original units; add conversions in brackets." |
| "change only" | Unrequested edits to the rest of a text or image | "Change only the headline; keep everything else unchanged." |

### Honesty markers

| Keyword | What it prevents | Example of use |
|---|---|---|
| "unknown" | Invented values in empty slots | "If a value is not stated, write unknown." |
| "not stated" | Inference presented as fact | "Mark warranty as not stated if absent." |
| "insufficient evidence" | Confident conclusions from thin sources | "Say insufficient evidence if fewer than two sources agree." |
| "flag" | Problems handled silently | "Flag any option over budget." |
| "claimed" | Marketing or test figures treated as real-world performance | "Label battery hours as claimed." |
| "say so" | Guessing when unsure | "If the transcript is unclear, say so and quote the unclear part." |
| "confidence: high, medium, low" | Uniform certainty across uneven evidence | "Give a confidence level for each finding." |

### Order words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "first" | The model starting with the conclusion | "First, extract each value." |
| "before" | Steps happening in the wrong order | "Check units before comparing." |
| "then" | Merged or skipped steps | "Then compute the total." |
| "finally" | The decision being made mid-analysis | "Finally, recommend one option." |
| "after you have" | Answers written before evidence is gathered | "After you have listed the quotes, answer." |
| "justification, then score" | A number the reasoning is bent to defend | "Write the justification, then the score." |

### Format words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "table with columns" | Shapeless comparisons | "A table with columns Option, Price, Source." |
| "JSON matching this schema" | Output a program cannot parse | "Return JSON matching the schema below." |
| "exactly N bullets" | Lists that grow or shrink unpredictably | "Exactly 3 bullets." |
| "under N words" | Overlong answers | "Under 150 words." |
| "headings in this order" | Reports a reader cannot scan | "Use these headings in this order: ..." |
| "begin with" | Preambles and throat-clearing | "Begin with the recommendation." |
| "one sentence" | A paragraph where a line was needed | "State the decision in one sentence." |

### Decision words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "recommend one" | Fence-sitting summaries | "Recommend one vendor." |
| "rank" | Unordered lists when priority matters | "Rank the risks by likelihood." |
| "choose" | "Both have merits" answers | "Choose the stronger draft." |
| "pass/fail" | Vague grades no one can act on | "Mark each criterion pass or fail." |
| "exactly one of" | Hedged or blended labels | "Return exactly one of: refund, replace, escalate." |
| "if and only if" | Rules applied too broadly or too narrowly | "Escalate if and only if the amount exceeds the limit." |

### Audience words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "for a novice" | Unexplained jargon | "Explain for a novice investor." |
| "for an auditor" | Missing traceability | "Write for an auditor who will check each figure." |
| "plain English" | Dense or legalistic prose | "Rewrite in plain English." |
| "define terms at first use" | Readers lost on technical words | "Define each technical term at first use." |
| "reading level" | Text pitched too high or too low | "Write at a reading level suitable for age 12." |

### Interaction words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "ask" | The model filling gaps with assumptions | "Ask for the budget if it is missing." |
| "wait for my reply" | The model answering its own question | "Ask one question, then wait for my reply." |
| "one question at a time" | Question floods the user abandons | "Interview me one question at a time." |
| "confirm before" | Actions taken on a misheard request | "Read the account number back and confirm before you proceed." |

### Boundary words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "propose only" | A request turning into an action | "Propose only; do not modify files." |
| "requires approval" | Writes without a human decision | "Any refund requires approval." |
| "read-only" | Agents changing systems they were meant to inspect | "You have read-only access." |
| "do not act" | Over-eager execution from vague verbs | "Review the code; do not act on it." |
| "stop when" | Agents that keep searching after the answer is found | "Stop when two independent sources agree." |
| "escalate to" | Dead ends when the case is out of scope | "Escalate to a human agent when the customer disputes a charge." |

### Evidence words

| Keyword | What it prevents | Example of use |
|---|---|---|
| "cite the source ID" | Unverifiable claims | "Cite the source ID after each claim." |
| "quote the line" | Citations that point at the wrong passage | "Quote the line you relied on." |
| "ground in" | Answers drifting from documents to general knowledge | "Ground every recommendation in the audit findings." |
| "document index" | Confusion between several supplied documents | "Refer to documents by their index number." |
| "source span" | Citations too broad to check | "Give the source span for each extracted field." |

### Reason connectors

| Keyword | What it prevents | Example of use |
|---|---|---|
| "because" | Rules applied mechanically without judgment | "Avoid ellipses, because the text is read aloud." |
| "so that" | Instructions without purpose | "Keep it under 60 words so that it fits the SMS limit." |
| "why this matters" | Objectives with no stake | "Why this matters: the summary goes to the board." |

### Words to retire

| Habit | What it causes | Write this instead |
|---|---|---|
| "CRITICAL", "you MUST", capitals for emphasis | Over-triggering on current Claude and GPT models; rules applied where they do not fit | State the rule once with its reason |
| "Think step by step" (to a reasoning model) | Unnecessary on GPT reasoning models and can hurt; duplicates built-in reasoning | Set reasoning effort or thinking level as a parameter; state the goal |
| ALWAYS and NEVER on judgment calls | Contradictions the model spends reasoning reconciling | One rule, its reason, and the exception |
| "Make it better" | Fluency mistaken for quality | Name the criterion: "shorter", "for an auditor", "with sources" |
| "Be creative" with no target | Random variation | Name the dimension to vary and what must stay fixed |
| "No people" in a FLUX, Veo or Runway prompt | The unwanted subject appearing, since these models lack negative prompts | "An empty, deserted street" |
| "etc." | The model inventing the rest of the list | Give the full list, or say "including but not limited to" and why |

### Image and video vocabulary

Media models respond to visual and production vocabulary the way text models respond to the lexicon above. Parameters (aspect ratio, duration, size, seed) belong in the parameter fields, not in prose.

| Family | Vocabulary | What it controls |
|---|---|---|
| Shot size | extreme wide, wide, medium, medium close-up, close-up, extreme close-up | How much of the subject and setting is in frame |
| Camera angle | eye level, low angle, high angle, overhead (top-down), Dutch angle | Power, perspective and mood |
| Lens and focus | wide-angle, telephoto, macro, shallow depth of field, deep focus | Distortion, compression and what is sharp |
| Lighting | golden hour, soft overcast light, hard side light, rim light, practical lights, high-key, low-key | Mood, time of day and contrast |
| Composition | rule of thirds, centered symmetry, negative space, leading lines, foreground framing | Where the eye goes |
| Color | a named palette of three to five colors, warm or cool grade, muted or saturated | Consistency across a series (Sora guidance names 3-5 palette colors) |
| Style and medium | editorial photograph, 35mm film grain, watercolor, flat vector illustration, clay render | Overall look |
| Camera motion (video) | static locked-off, slow push-in, pull-back, dolly, tracking, pan, tilt, crane, handheld, orbit | How the frame moves; one move per shot works best |
| Subject action (video) | one clear verb per shot, timestamped beats for multi-shot | What happens and when |
| Sound (video) | dialogue in quotation marks, `SFX:` lines, `Ambient noise:` lines | Veo audio generation |
| Text in image | exact words in quotation marks, named font, placement, size | Legible, correctly spelled lettering (GPT Image, Gemini image) |
| Editing | "change only X", "keep Y unchanged" | Unwanted changes during edits |
| Midjourney parameters | `--ar`, `--stylize`, `--chaos`, `--sref`, `--no`, `--raw` | Aspect, stylization, variety, style reference, exclusions, literalness (check support per version) |
| Stable Diffusion controls | `negative_prompt`, weights such as `(term:1.3)`, guidance scale, seed | Exclusions, emphasis, prompt adherence, reproducibility |
| Voice delivery (TTS) | bracketed tags such as `[whispers]`, punctuation for pauses, numbers written out | Delivery and pronunciation (ElevenLabs) |

---

