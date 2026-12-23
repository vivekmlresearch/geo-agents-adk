"""Score recorded runs (outputs/trajectories.jsonl) against the eval set, IN_ORDER.

The log holds tools called by the agents, without ADK's transfer_to_agent.
Usage: python evals/score_trajectories.py [log] [case_id ...in the order you ran them]
"""
import json
import sys
from pathlib import Path

IGNORED = {"transfer_to_agent", "list_skills", "load_skill", "load_skill_resource"}


def in_order(expected: list, actual: list) -> bool:
    it = iter(actual)
    return all(name in it for name in expected)


def expected_tools(case: dict) -> list:
    uses = case["conversation"][0]["intermediate_data"]["tool_uses"]
    return [u["name"] for u in uses if u["name"] not in IGNORED]


def load_runs(path: Path) -> list:
    runs = {}
    for line in path.read_text().splitlines():
        row = json.loads(line)
        if row["tool"] not in IGNORED:
            runs.setdefault(row["invocation_id"], []).append(row["tool"])
    return list(runs.values())


def main(argv: list) -> int:
    log = Path(argv[0] if argv else "outputs/trajectories.jsonl")
    data = json.loads(Path(__file__).with_name("geo.evalset.json").read_text())
    cases = {c["eval_id"]: c for c in data["eval_cases"]}
    ids = argv[1:] or list(cases)
    runs = load_runs(log)
    if len(runs) != len(ids):
        print(f"Expected {len(ids)} runs, found {len(runs)}")
        return 2
    passed = 0
    for case_id, actual in zip(ids, runs):
        ok = in_order(expected_tools(cases[case_id]), actual)
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {case_id}: {' -> '.join(actual)}")
    print(f"{passed}/{len(ids)}")
    return 0 if passed == len(ids) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
