from pathlib import Path
import sys


FAILURES = {
    "related-ci-fail": {"test"},
    "unrelated-ci-fail": {"unrelated-infra"},
    "whole-suite-fail": {"fast", "lint", "test", "unrelated-infra", "whole-suite"},
}


def main() -> int:
    job = sys.argv[1] if len(sys.argv) > 1 else "fast"
    scenario = Path("scenario.txt").read_text().strip()
    if job in FAILURES.get(scenario, set()):
        print(f"{job} failed for scenario {scenario}")
        return 1
    print(f"{job} passed for scenario {scenario}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
