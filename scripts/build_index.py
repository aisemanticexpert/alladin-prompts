#!/usr/bin/env python3
"""Regenerate the library indexes from the card files.

Outputs (relative to the repository root):
  library/prompt_library.json   machine-readable index of every card (metadata + prompt text)
  library/prompts.csv           flat export (id, title, category, best_on, techniques, path, prompt)
  library/README.md             human-readable catalogue by category
  by-model/<model>.md           cards tuned for each model family

Usage: python scripts/build_index.py
"""
import csv, json, re, pathlib
from collections import OrderedDict

try:
    import yaml
except ImportError:
    raise SystemExit("PyYAML required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts"

MODELS = OrderedDict([
    ("claude", ("Claude (Anthropic)", "Role in the system prompt; descriptive XML tags; long documents at the top and the question last; explain why each rule exists; calm wording (no CAPS); adaptive thinking and effort instead of scripted steps. Newer models follow instructions literally: ask for edits when you want edits.")),
    ("gpt", ("GPT (OpenAI)", "Rules in the developer message (it outranks the user); Markdown headers for sections, XML tags around reference content; set reasoning.effort and text.verbosity as parameters; use Structured Outputs (strict JSON schema) for machine-read output; do not ask reasoning models to think step by step; remove contradictions.")),
    ("gemini", ("Gemini (Google)", "Critical constraints, persona and format in the system instruction; data first, then the question ('Based on the information above...'); one delimiter style; keep the default temperature on Gemini 3; thinking_level for depth; include few-shot examples with identical formatting; response schema with descriptions and enums.")),
    ("open-weight", ("Open-weight models (Llama, Qwen, DeepSeek, Mistral)", "Use the model's exact chat template; check system-role support; use the vendor's sampling settings (never greedy decoding for reasoning models); decompose into numbered steps; state limits as numbers; show one example row of the output format.")),
    ("midjourney", ("Midjourney", "Descriptive prose first, parameters at the end (--ar, --stylize, --chaos, --sref, --no, --raw). Parameters, not prose, control aspect, stylization and references. Check which parameters the current version supports.")),
    ("flux", ("FLUX (Black Forest Labs)", "Natural-language paragraph, most important content first. No negative prompts: describe the positive opposite ('an empty street', not 'no people').")),
    ("stable-diffusion", ("Stable Diffusion / SDXL", "Subject, style, context; negative_prompt for exclusions; weights like (term:1.3); record seed, sampler, steps and guidance scale for reproducibility.")),
    ("gpt-image", ("GPT Image (OpenAI)", "Labelled sections (Scene, Subject, Details, Constraints); exact text in quotes with placement and typography; for edits say 'change only X' and list what must stay the same.")),
    ("gemini-image", ("Gemini image", "Style, subject, setting, action, composition; quoted text with a named font; named characters plus reference images for consistency; state the aspect ratio.")),
    ("veo", ("Veo (Google)", "Cinematography + Subject + Action + Context + Style & Ambiance; dialogue in quotes; SFX: and Ambient noise: lines; timestamped beats for multi-shot clips.")),
    ("sora", ("Sora (OpenAI)", "Brief a cinematographer; duration and size are API parameters, not prose; one camera move and one subject action per shot; name 3-5 palette colors.")),
    ("runway", ("Runway", "'[camera] shot of [subject] [action] in [environment]'; for image-to-video describe motion only; positive phrasing; start simple.")),
    ("kling", ("Kling", "Subject + movement + scene, then camera, lighting and atmosphere; simple sentences. Check the current official guide.")),
    ("realtime-voice", ("Realtime voice agents", "Short labelled sections (Role & Objective, Personality & Tone, Language, Verbosity, Tools, Unclear audio, Escalation); confirm before write actions; read identifiers back digit by digit.")),
    ("tts", ("Text-to-speech", "Bracketed delivery tags where the engine supports them ([whispers]); punctuation for pauses; normalize numbers and abbreviations before sending.")),
])

def load_cards():
    cards = []
    for f in sorted(PROMPTS.rglob("*.md")):
        if f.name.lower() == "readme.md":
            continue
        text = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1))
        body = text[m.end():]
        use = re.search(r"\*\*Use it when:\*\*\s*(.+)", body)
        pm = re.search(r"## The prompt\s*\n(`{3,4})[a-z]*\n(.*?)\n\1", body, re.S)
        fm["use_it_when"] = use.group(1).strip() if use else ""
        fm["prompt"] = pm.group(2) if pm else ""
        fm["path"] = f.relative_to(ROOT).as_posix()
        for k in ("updated",):
            if k in fm:
                fm[k] = str(fm[k])
        cards.append(fm)
    cards.sort(key=lambda c: c["id"])
    return cards

def main():
    cards = load_cards()
    lib = ROOT / "library"
    lib.mkdir(exist_ok=True)
    (lib / "prompt_library.json").write_text(json.dumps(cards, indent=1, ensure_ascii=False), encoding="utf-8")
    with open(lib / "prompts.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "title", "category", "difficulty", "best_on", "techniques", "use_it_when", "path", "prompt"])
        for c in cards:
            w.writerow([c["id"], c["title"], c["category"], c.get("difficulty", ""), ";".join(c.get("best_on", [])),
                        ";".join(c.get("techniques", [])), c["use_it_when"], c["path"], c["prompt"]])
    cats = OrderedDict()
    for c in cards:
        cats.setdefault(c["category"], []).append(c)
    L = ["# The Lamp Library: catalogue", "",
         f"{len(cards)} complete Lamp Cards in {len(cats)} categories. Generated by `scripts/build_index.py`; do not edit by hand.", ""]
    for cat, cs in cats.items():
        L += [f"## {cat}", "", "| ID | Card | Use it when | Difficulty | Best on |", "|---|---|---|---|---|"]
        for c in cs:
            u = c["use_it_when"].replace("|", "/")
            u = u[:1].upper() + u[1:]
            L.append(f"| {c['id']} | [{c['title']}](../{c['path']}) | {u} | {c.get('difficulty','')} | {', '.join(c.get('best_on', []))} |")
        L.append("")
    (lib / "README.md").write_text("\n".join(L), encoding="utf-8")
    bm = ROOT / "by-model"
    bm.mkdir(exist_ok=True)
    idx = ["# Prompts by model", "", "Every card carries a **Model tuning** section. These pages list the cards that were written and tuned for each family, with a one-paragraph reminder of how that family reads a prompt. Full guidance: [docs/model-quick-reference.md](../docs/model-quick-reference.md).", "", "| Model family | Cards |", "|---|---|"]
    for key, (name, tip) in MODELS.items():
        cs = [c for c in cards if key in (c.get("best_on") or [])]
        if not cs:
            continue
        idx.append(f"| [{name}]({key}.md) | {len(cs)} |")
        P = [f"# {name}", "", f"**How this family reads a prompt (as of December 2026):** {tip}", "",
             "Check the vendor's current documentation before relying on a specific parameter; defaults change with each model generation.", "",
             f"## {len(cs)} cards tuned for {name}", "", "| ID | Card | Category |", "|---|---|---|"]
        for c in cs:
            P.append(f"| {c['id']} | [{c['title']}](../{c['path']}) | {c['category']} |")
        (bm / f"{key}.md").write_text("\n".join(P) + "\n", encoding="utf-8")
    (bm / "README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    print(f"{len(cards)} cards indexed")

if __name__ == "__main__":
    main()
