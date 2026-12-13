"""A tiny deterministic eval harness; no model call and no semantic grader."""
import json
from pathlib import Path
from contract import validate_policy_answer

def score(records: list[dict]) -> dict:
    totals={"cases":len(records),"status_correct":0,"citations_valid":0}
    for case in records:
        output=case["observed"]
        totals["status_correct"] += output.get("status")==case["expected_status"]
        try:
            validate_policy_answer(output,set(case["allowed_ids"]))
        except (ValueError,TypeError):
            continue
        totals["citations_valid"] += 1
    return totals

if __name__ == "__main__":
    fixture=Path(__file__).with_name("policy_cases.json")
    print(json.dumps(score(json.loads(fixture.read_text())),indent=2))
