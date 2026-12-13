#!/usr/bin/env python3
"""Validate Lamp Card files (alladin-prompts v2). Usage: validate.py <prompts_dir> [--quiet]"""
import sys, re, pathlib
try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml"); sys.exit(2)

REQUIRED_KEYS = ["id","title","category","category_slug","techniques","difficulty","best_on","modality",
                 "variables","keywords","completeness_score","version","updated"]
HEADINGS = ["## Prerequisites","## Inputs","## The prompt","## Keywords that matter","## Model tuning",
            "## Worked example","## Pass / fail checks","## Variations"]
ALLOWED_MODELS = {"claude","gpt","gemini","open-weight","midjourney","flux","stable-diffusion","gpt-image",
                  "gemini-image","veo","sora","runway","kling","realtime-voice","tts"}
CORE_TAGS = ["<role>","<objective>","<output_format>"]

def check(path):
    errs = []
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["missing front matter"]
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception as e:
        return [f"front matter YAML error: {e}"]
    for k in REQUIRED_KEYS:
        if k not in fm: errs.append(f"missing key: {k}")
    if fm.get("id") and not path.name.startswith(str(fm["id"])):
        errs.append("file name does not start with id")
    if fm.get("category_slug") and path.parent.name != fm["category_slug"]:
        errs.append("folder != category_slug")
    try:
        if int(fm.get("completeness_score", 0)) < 20: errs.append("completeness_score < 20")
    except Exception: errs.append("completeness_score not a number")
    bad = set(fm.get("best_on") or []) - ALLOWED_MODELS
    if bad: errs.append(f"unknown best_on values: {sorted(bad)}")
    body = text[m.end():]
    pos = -1
    for h in HEADINGS:
        i = body.find("\n"+h)
        if i < 0: errs.append(f"missing heading: {h}")
        elif i < pos: errs.append(f"heading out of order: {h}")
        else: pos = i
    pm = re.search(r"## The prompt\s*\n(`{3,4})[a-z]*\n(.*?)\n\1", body, re.S)
    if not pm:
        errs.append("no fenced prompt block under '## The prompt'")
    else:
        prompt = pm.group(2)
        for t in CORE_TAGS:
            if t not in prompt: errs.append(f"prompt missing {t}")
        for v in fm.get("variables") or []:
            if "{{"+str(v)+"}}" not in prompt: errs.append(f"variable {v} not used in prompt")
    km = re.search(r"## Keywords that matter\s*\n(.*?)\n## ", body, re.S)
    if km and len([l for l in km.group(1).splitlines() if l.startswith("|")]) < 6:
        errs.append("keywords table needs >= 4 rows")
    return errs

def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "prompts")
    files = sorted(root.rglob("*.md"))
    files = [f for f in files if f.name.lower() != "readme.md"]
    total_err = 0; ids = {}
    for f in files:
        e = check(f)
        fid = f.name.split("-")[0] + "-" + f.name.split("-")[1] if "-" in f.name else f.name
        if fid in ids: e.append(f"duplicate id with {ids[fid]}")
        ids[fid] = f
        if e:
            total_err += len(e)
            print(f"FAIL {f}:"); [print("   -", x) for x in e]
    print(f"\n{len(files)} cards checked, {total_err} problems.")
    sys.exit(1 if total_err else 0)

if __name__ == "__main__":
    main()
