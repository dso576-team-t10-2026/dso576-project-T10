# R3.1: exact Token Count price aliases

The parser rejected the publisher dimensions `Input Token Count` and `Output Token Count`, retaining valid prices outside the comparison. The fix recognizes these two exact aliases. It does not broaden recognition to Count labels with cache, modality or pricing-context qualifiers.

Count-labelled input/output pairs are grouped separately from other label families. In `ap-south-1` and `ap-south-2`, Haiku has both a Count pair and a Standard pair with identical rates and different publisher identifiers. Both remain visible, with separate configuration IDs; no input row from one family is paired with an output row from the other. Conflicting rows within a family remain ambiguous and are excluded.

## Recovered configurations

All below are marketplace configurations from the preserved October 2026 offer snapshot. For 1,000 requests/month, 1,000 input tokens/request and 1,000 output tokens/request, each direction totals one million tokens. Therefore the monthly USD equals the sum of the two USD-per-million rates.

| Model | Region | Input USD/1M | Output USD/1M | Exact monthly USD |
|---|---|---:|---:|---:|
| Claude Haiku 4.5 | ap-south-1 | 1.10 | 5.50 | 6.60 |
| Claude Haiku 4.5 | ap-south-2 | 1.10 | 5.50 | 6.60 |
| Claude Haiku 4.5 | ap-southeast-6 | 1.10 | 5.50 | 6.60 |
| Claude Sonnet 4.5 | ap-southeast-6 | 3.30 | 16.50 | 19.80 |
| Claude Sonnet 4.6 | ap-southeast-6 | 3.30 | 16.50 | 19.80 |
| Claude Opus 4.6 | ap-southeast-6 | 5.50 | 27.50 | 33.00 |

## Checks performed

- Before the fix, `python -m pytest tests/test_token_count_aliases.py -q --tb=short` reported 12 failures and 6 passes: all six original label-pair checks and all six exact source-pair inclusion checks failed.
- The alias-only attempt left two integration checks failing because of the Haiku label-family collision. After the decision to keep publisher families separate, a further regression reproduced the collision before the pairing change: 3 failures and 17 passes.
- After the alias and pairing fixes, the targeted run passed all 20 tests. The tests include all six exact publisher pairs, their expected Decimal rates and monthly costs, separate equal-price families, conflicting rates, and excluded cache/modality/context variants.
- `python -m pytest -q` passed all 83 tests.
- `python scripts/validate_numbers.py` passed independent SQL grouping and original-unit arithmetic. Its output is in `reports/independent-numbers.json`; it imports no app calculation code.
- A comparison against the pre-fix commit found 2,048 configurations before and 2,054 after. Every existing configuration ID, original input/output source pair and exact rate was preserved; six configurations were added.
- Browser check on the local app: `ap-southeast-6` showed 19 configurations and Haiku's recovered Count pair displayed an exact $6.6000000000 monthly total ($6.60 formatted) for the workload above. In `ap-south-1`, the Count and Standard Haiku pairs were both selectable and could be pinned together; Sensitivity kept two series with separate IDs and showed $3.30, $6.60 and $13.20 for each at 500, 1,000 and 2,000 requests/month.
- Reprocessing changed only `token_direction`, `record_status` and `flag_reason` on 29 stored price rows. Original prices, publisher fields and source provenance were unchanged. Seventeen additional output-only Count rows became recognized but did not form complete text-price pairs.

## Reproduce and inspect

From the repository root:

```text
uv run python -m scripts.reprocess_snapshot
uv run pytest tests/test_token_count_aliases.py -q
uv run pytest -q
uv run python scripts/validate_numbers.py
uv run streamlit run app.py
```

In Compare select `ap-southeast-6`, use the workload above and leave the budget blank. The recovered Haiku, Sonnet and Opus entries appear in the table. In `ap-south-1` or `ap-south-2`, Haiku's Count and Standard pairs remain separate. The input/output price-dimension columns and publisher-details expander identify their different labels and source identifiers.

This records checks of the local revision and preserved snapshot. Public deployment, current AWS availability, other feedback items, case screenshots, the video and the team validation PDF have not been certified by this change.
