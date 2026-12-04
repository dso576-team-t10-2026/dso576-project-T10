# R6 Independent verification

R6 - Validation

Team T10 - contribution for integration into the team validation report. Checked December 3, 2026 Pacific. This document covers R6; it does not replace the other required validation sections.

Result: All 20,341 preserved source records matched the original CSVs. Independent price conversion, selected-case arithmetic and the observed live results agree. Three historical count statements need correction.

Live app: https://dso576-t10-final.streamlit.app/

Team checkout: 66fdf10db3122e08648a489749c7abea40334010. The observed live dataset matches the checked snapshot; this is not proof that every deployed source file equals that commit.

Snapshot SHA-256: 72c0721c147714aefdf70f7154802318051384eb59545a5fdddead5606558694

R6.1 - Original-data provenance

The existing verify_original_rows.py imports no app modules. It checks snapshot hashes; each original CSV size and hash; all five metadata lines; original row numbers and every raw field; duplicate accounting; and absence of unmatched stored records. Both commands below completed successfully in this session.

| Original file | Bytes / rows | Result |
| --- | --- | --- |
| bedrock_foundation_models.csv | 3,254,027 bytes
7,026 rows | 7,026 matched; 0 exact duplicates |
| bedrock_service_all.csv | 6,127,209 bytes
13,315 rows | 13,315 matched; 0 exact duplicates |
| Total | 20,341 records | PASS; no unmatched stored records |

Foundation SHA-256: d8aa334d1d474a596fb960d301ac963654cb1cc43fbae6ae179cb81b740c4ff7

Service SHA-256: cd9e82b13ae7e9ec19f9597eb9fcb05303df7e38b25b1c98364b5ec2a4d07616

These are the repository's preserved historical AWS files, with publication dates October 12 and 16, 2026. No fresh AWS price download was performed. Hash equality establishes provenance, not current prices or exhaustive price coverage.

R6.2 - Independent calculation method

validate_numbers.py uses DuckDB SQL rather than the app filter to pair one input and one output row per source/version/model/provider/region/pricing context. It converts original 1K/1M prices with Decimal and checks stored normalized rates for all 2,336 complete configurations. Selection uses snapshot classifications; this is not an independent proof of classification completeness.

A new standard-library-only check_case_csv.py additionally reads the original service CSV directly, without importing the app or reading its processed rate fields. It selects exactly one standard USD OnDemand input/output pair for each case configuration, records raw row numbers, SKUs and rate codes, and computes all stated scenario amounts.

R6.2(a) - Opening view and case comparisons

Amounts are USD/month unless marked otherwise. Common workload: 1,000 input and 1,000 output tokens/request. Counts are pricing configurations, not verified distinct deployable models. Every live value below was read from the deployed app in Chrome during this session.

| Selection / measure | Independent | Observed live | Finding |
| --- | --- | --- | --- |
| Opening / Elena: us-east-1; 1,000 requests; no budget | 176 configurations; 120 labels | 176 configurations; 120 labels | Match |
| Elena: Voxtral / Gemma / difference | $0.08 / $0.12 / $0.04 | $0.08 / $0.12 / $0.04 (difference from displayed costs) | Match |
| Opening: Voxtral cost per request | $0.00008 | $0.0000800000 | Match |
| Marta: eu-central-1 + eu-west-1; 1,000 requests; no budget | 235 configurations | 235 configurations | Match |
| Marta: standard Ministral 3B 3.0 in each region | $0.24 / $0.24 | $0.24 / $0.24 | Match |
| Sophie: us-east-1; 10,000 requests; $5 budget | 34 configurations; Voxtral $0.80 | 34 configurations; Voxtral $0.80 | Match |
| Sophie: 50,000 requests; $5 budget | 2 configurations; Voxtral $4.00 | 2 configurations; Voxtral $4.00 | Match |
| Sophie: re-filter at 100,000 requests; $5 budget | 0 configurations; minimum cost $8 | 0 configurations; minimum cost $8 | Match |
| Sophie: 100,000 projection from 50,000 base case | $8.00; above $5 | $8.0000000000; Over budget=true | Match |
| Amy: eu-west-1 standard Gemma; 1,000 requests; outputs 250 / 500 / 1,000 | $0.0725 / $0.0950 / $0.1400 | $0.0725000000 / $0.0950000000 / $0.1400000000 | Match |
| Amy: saving at 250 output tokens | $0.0675; 48.2142857...% | $0.0675000000; 48.21% | Match after rounding |

Sophie's Sensitivity view keeps the eligible base-case configurations and projects their costs beyond the budget; it does not reapply the budget at every plotted volume. The two projected $8 points and the zero-row re-filter are therefore consistent.

R6.2(b) - Arithmetic, commands and evidence

Formula: monthly USD = requests x (input tokens x input USD/1M + output tokens x output USD/1M) / 1,000,000. The direct CSV check instead divides raw 1K rates by 1,000, giving the same result.

| Configuration | Original raw USD / 1K | Independent calculation |
| --- | --- | --- |
| Voxtral, us-east-1 | Input 0.00004; output 0.00004 | 1,000 requests: $0.04 + $0.04 = $0.08. Per request $0.00008. At 10k / 50k / 100k: $0.80 / $4 / $8. |
| Gemma, us-east-1 | Input 0.00004; output 0.00008 | $0.04 + $0.08 = $0.12. Difference from Voxtral: $0.04. |
| Ministral, both EU regions | Input 0.00012; output 0.00012 | $0.12 + $0.12 = $0.24 in each region. |
| Gemma, eu-west-1 | Input 0.00005; output 0.00009 | Fixed input $0.05. Output at 250 / 500 / 1,000: $0.0225 / $0.045 / $0.09. Saving: (0.14 - 0.0725) / 0.14 x 100 = 48.21%. |

Commands actually executed from this workspace (all exit code 0):

work/r6-env/bin/python work/team-repo/scripts/verify_original_rows.py

work/r6-env/bin/python work/team-repo/scripts/validate_numbers.py

work/r6-env/bin/python outputs/r6-evidence/check_case_csv.py work/team-repo/data/original/bedrock_service_all.csv

Check environment: Python 3.14.7, DuckDB 2.0.1, pandas 3.1.2. This isolated data-check environment differs from the app's locked runtime; no full app test-suite or fresh Windows check is claimed by R6.

Reproduce in the team repository after placing the evidence under reports/R6 - Validation/evidence/:

uv run python scripts/verify_original_rows.py

uv run python scripts/validate_numbers.py

uv run python "reports/R6 - Validation/evidence/check_case_csv.py" data/original/bedrock_service_all.csv

Exact stdout: original-data-check.txt, calculation-check.txt, direct-csv-check.txt. Full relevant live UI text: opening-ax.txt, marta-ax.txt, sophie-pilot-ax.txt, sophie-rollout-ax.txt, sophie-sensitivity-ax.txt, sophie-100k-ax.txt, amy-ax.txt. The original raw row numbers, SKUs and rate codes are in direct-csv-check.txt. Screenshot files supplement these records; each is a viewport capture, not a full-page or complete-table export.

Corrections and integration handoff

The older live captures used revision fe19f087. This run checks revision 72c0721c. Treat the differences below as documentation drift between snapshots, not as arithmetic failures.

| Document statement | Historical value | Current verified value |
| --- | --- | --- |
| Elena / opening view | 170 configurations / 115 labels | 176 configurations / 120 labels |
| Marta two-region view | 225 configurations | 235 configurations |
| Sophie at 10,000 requests and $5 | 33 configurations | 34 configurations |

The selected case prices and Amy savings remain numerically unchanged. Their decision conditions about quality, account access, lifecycle and processing location are outside this arithmetic verification.

For the validation assembler: integrate these R6 pages into part 3 of the team validation.pdf and replace its superseded live-comparison paragraph. Update counts in cases/elena.md, cases/marta.md and cases/sophie.md, refresh corresponding case figures/PDFs, and update page references in the response letter after the complete team PDF is rebuilt. Existing case PDFs were not rebuilt or relabeled by this R6 contribution.

R6 response-letter text for integration:

R6.1 - Re-ran the original-file audit on December 3, 2026 Pacific: both original CSV hashes, sizes, metadata and all 20,341 source records matched; no unmatched records. The separate standard-library checker reads the original service CSV and records exact source row numbers, SKUs and rate codes for all case arithmetic. Commands and stdout accompany the R6 evidence package.

R6.2(a-b) - Re-ran independent SQL/unit calculations and compared the opening view and all four cases with the live app at dataset revision 72c0721c. The side-by-side table records matching counts and amounts, including 176/120 opening counts, Marta 235, Sophie 34/2/0 at the three budget-filtered volumes, her $8 over-budget projection, and Amy's three costs and 48.21% rounded saving. Historical case counts need the corrections listed above. Integrate the R6 pages into the final validation and update its page references.

Remaining team steps: final ZIP inclusion of original CSVs, scripts, evidence and rebuilt PDFs; final code/deployment reconciliation; other R items and optional O responses. This package does not certify those steps. If source data, classification/pairing logic or the deployment changes after this check, rerun the affected comparisons.

Checklist basis: the user's R6 assignment and the repository's R6.1 / R6.2(a-b) response entries. The professor's complete original feedback report was not supplied, so additional requirements outside those materials have not been certified.
