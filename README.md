# Team T10 — AWS Bedrock Model Cost Comparison

AI product managers and cloud teams use this app to shortlist model–region pricing configurations, compare assumed workloads and investigate budget or answer-length choices. A low token price is a starting point for evaluation: it does not establish model quality, processing location, account access or the actual AWS bill.

- **[Open the live app](https://dso576-t10-final.streamlit.app/)**
- **[Watch the five-minute demo](https://www.youtube.com/watch?v=78k570ANMDo)**
- **[Read the team validation](validation.pdf)** — Design, Cases, Results, Tests and hardening.

## Use the app

Select regions, assumed input/output tokens per request, monthly requests and an optional monthly budget. Compare shows priced configurations, a distinct-model-label count and an exact cost breakdown. Sensitivity includes the active request volume, numeric results and budget markers. Its optional answer-length comparison fixes one configuration and varies assumed output tokens/request. A token ceiling is not the same as average generated usage.

In Compare, use **Pin configurations for Sensitivity** to choose up to ten configurations from the full filtered shortlist, including rows on other pages or outside the cheapest ten. Sensitivity then charts exactly those configurations using the current workload. Pins remain selected across Compare pages and workload changes while they remain eligible. A message explains when changed filters remove a pin. Clear all pins to restore the default cheapest-ten chart. Different pricing contexts remain separate configurations.

The team extends the professor's starting build with distinct-label counts, exact cost breakdowns, active-volume markers, budget lines and markers, numeric Sensitivity results, answer-length scenarios and candidate pinning.

The parser also recognizes the exact publisher labels **Input Token Count** and **Output Token Count** (feedback R3.1). Count-labelled pairs remain separate from other publisher label families even when their prices match. Compare shows both price dimensions; publisher details retain the exact input/output rate codes and source row IDs. The six recovered model/region configurations and before/after checks are recorded in [the R3.1 verification](reports/r3-1-token-count-aliases.md).

## Data and limits

The app reads the committed processed snapshot in `data/snapshot/`. Its manifest records the source versions, publication dates and hashes for the full `AmazonBedrock` and `AmazonBedrockFoundationModels` offer files used to prepare it; `is_sample` is false. Normal startup does not download data or require the large original CSV files.

This is a filtered pricing comparison, not all AWS products or all Bedrock purchase options. It pairs eligible standard, uncached input/output token rates, preserves source/tier/serving context and excludes incompatible, incomplete or ambiguous pairs. Batch, provisioned and caching alternatives are outside the comparison. Non-Bedrock course datasets are not used. The exclusions change the number of available configurations and can omit valid purchasing options; the app does not claim exhaustive model availability. Exact rules are in `src/data.py`, `src/filter.py`, the snapshot quality report and the app diagnostics.

A distinct label is not a verified unique model ID. Serving scope may be unspecified and must be independently checked when processing location matters. Quality, latency, discounts, credits, taxes and other workload charges are not included. Prices are a dated snapshot, not a live AWS quote.

## Run on a laptop

These instructions apply to **Windows PowerShell and macOS Terminal**. Install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/) first, then open a new terminal so both commands are available. Python 3.11 or newer is required; uv can download a compatible Python automatically. Python 3.12 is used by the fresh-clone CI check.

For a fresh copy, run each command separately:

```text
git clone https://github.com/dso576-team-t10-2026/dso576-project-T10.git
cd dso576-project-T10
```

From that repository folder, run:

```text
uv sync --locked
uv run streamlit run app.py
```

Open the Local URL printed in the terminal (normally http://localhost:8501). Keep the terminal running while using the app; press Ctrl+C to stop it. Only the repository files and its own environment are needed. No AWS account, credentials, raw-data download or course environment is needed.

The committed snapshot is checked against its SHA-256 hashes. `.gitattributes` keeps its JSON files in LF form even with Git for Windows' default `core.autocrlf=true`; keep that file in the clone and do not edit the snapshot's files by hand. Changing line-ending settings globally is unnecessary.

## Reproduce validation

Run each command separately from this repository folder:

```text
uv run pytest -q
uv run python scripts/verify_original_rows.py
uv run python scripts/validate_numbers.py
uv run python check_amy_cost.py
uv run python scripts/smoke_server.py
```

The original-row check compares every preserved source record with the unchanged historical AWS CSV files in `data/original/`, including file hashes and metadata. The number check independently groups snapshot rows and recalculates prices using the verified original fields. These checks do not establish that all valid prices are included or predict an actual invoice. The server check starts a temporary local server and stops it before exiting.

To rebuild the PDF and package the current working tree:

```text
uv sync --locked --group docs
uv run --group docs python -m scripts.build_cases
uv run --group docs python scripts/build_validation.py
uv run python scripts/package_submission.py
```

To reapply the current parser to the snapshot's preserved original publisher rows, without downloading new prices:

```text
uv run python -m scripts.reprocess_snapshot
```

This validates the existing snapshot hashes, preserves the original source provenance, and updates the derived snapshot and transform revision. A fresh price download remains a separate operation.

The package tool includes the reviewed working-tree files, including uncommitted deliverables, and excludes environments, caches, raw downloads and the ZIP itself. A repository archive from GitHub includes only pushed commits; commit and push all intended files before relying on that route. Do not put credentials in the repository.

## Team evidence

- `validation.md` and `validation.pdf`: team design, cases, results, and tests.
- `cases/`: Elena, Marta, Sophie and Amy case material, with hashes recorded in `cases/manifest.json`.
- `reports/independent-numbers.json`: current independent count and price checks.
- `reports/test-results.txt`: current full-suite result and scope.
- `reports/validation.md`: historical starting-build report, retained as history rather than presented as current team evidence.
- `change-requests.md`: request status, including improvements built in this revision and remaining work.

The final live app must run the submitted code and data without signing in. Keep it running and unchanged until the team receives its grade by email, December 16 at the latest.
