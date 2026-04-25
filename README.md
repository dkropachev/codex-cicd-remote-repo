# Codex Repo CI Remote Fixture

Public fixture for GitHub Actions and PR-check behavior.

## Branches

- `main`: green.
- `scenario/related-ci-fail`: code-related test job fails.
- `scenario/unrelated-ci-fail`: only unrelated infrastructure job fails.
- `scenario/whole-suite-fail`: all meaningful CI jobs fail.

## Local Checks

```bash
just prepare
just fmt
just test
```

Green PR branch for repo-ci watch-pr validation.
