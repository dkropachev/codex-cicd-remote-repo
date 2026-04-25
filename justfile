prepare:
    python3 --version

fmt:
    python3 tools/check_format.py

test:
    python3 -m unittest discover -s tests

ci-job job:
    python3 tools/check_ci_state.py {{job}}
