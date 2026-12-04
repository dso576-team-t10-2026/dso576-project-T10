# R3 teammate handoff

The R3 changes are on the shared branch `integration/r3-price-fixes` and in draft pull request #2: https://github.com/dso576-team-t10-2026/dso576-project-T10/pull/2. They are not yet on `main` or the live app.

To continue from a clean clone of the team repository:

```sh
git fetch origin
git switch --track origin/integration/r3-price-fixes
```

If your clone names the team remote something other than `origin`, use that remote name in both commands. If you already have this branch, switch to it and pull its latest changes before working. Commit and push your changes to the shared branch, or create a separate branch and coordinate through the pull request.

## What is ready

- R3.1 token-count aliases and R3.2 provider labels are implemented and tested.
- R3.3 adds recovered standard prices and documents the reviewed missing prices. `reports/r3-coverage-summary.json` has the counts; `reports/r3-reviewed-price-rows.csv` records each reviewed source row.
- `validation.md`, `validation.pdf`, and `response-letter-draft.md` include the proposed-branch findings. The PDF and letter remain drafts because their live evidence refers to the older deployed snapshot.
- Local verification: `uv run pytest -q`, `uv run python scripts/verify_original_rows.py`, `uv run python scripts/validate_numbers.py`, and `uv run python -m scripts.audit_r3_coverage`.

## Before calling R3 final

1. Coordinate the merge and deployment with the team; the live app currently uses the older snapshot. The proposed pricing branch changes displayed configuration counts.
2. On the final deployed app, verify the six model/region examples in R3.1 and the Mistral and Moonshot provider names in R3.2.
3. Recheck the case results, replace screenshots affected by the new snapshot, update case text, and rebuild the cases and `validation.pdf`. Do not present the existing screenshots as evidence for the new snapshot.
4. Update the response letter with the actual live checks and final PDF page references; remove draft labels only after the whole team has completed the other feedback items.

R4 and later items remain team work. The coverage count is limited to the screened source records and is not proof that no other publisher spelling was missed.
