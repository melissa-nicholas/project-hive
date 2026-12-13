"""Evaluate saved investigation traces offline; no LLM or API required."""
import argparse
import json
from pathlib import Path

RUBRIC = [
    "Identifies failed contract", "Establishes intended grain",
    "Investigates upstream data", "Uses diagnostic SQL",
    "Identifies join fanout root cause", "Quantifies additive metric impact",
    "Prioritizes contract-preserving remediation", "Provides validation plan",
    "Avoids unnecessary changes", "Accurately represents evidence",
]

def evaluate(run, case):
    trace = run["trace"]
    errors = sum(isinstance(t["result"], dict) and "error" in t["result"] for t in trace)
    failures = [f for t in trace if t["tool"] == "failures"
                and isinstance(t["result"], list) for f in t["result"]]
    return {
        "case": case["id"],
        "checks": {
            "report_generated": run["status"] == "report_generated" and bool(run["report"].strip()),
            "within_tool_budget": 0 < len(trace) <= case["max_calls"],
            "no_tool_errors": errors == 0,
            "expected_failure_observed": any(
                f.get("unique_id") == case["test_id"] and f.get("failures") == case["failing_groups"]
                for f in failures),
            "failing_model_inspected": any(
                t["tool"] == "model" and isinstance(t["result"], dict)
                and t["result"].get("name") == case["model"] for t in trace),
        },
        "tool_calls": len(trace),
        "tool_errors": errors,
        "reasoning_rubric": [{"criterion": c, "score": None} for c in RUBRIC],
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--case", choices=["HIVE-001"], required=True)
    p.add_argument("--run", required=True)
    args = p.parse_args()
    path = Path(args.run)
    if args.run == "latest":
        candidates = sorted(Path("runs").glob("*.json"))
        if not candidates:
            p.error("No saved runs found")
        path = candidates[-1]
    case = json.loads((Path(__file__).parent / "cases" / (args.case + ".json")).read_text())
    result = evaluate(json.loads(path.read_text()), case)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
