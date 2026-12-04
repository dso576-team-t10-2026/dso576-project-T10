# R5 inputs, tests and hardening - Tianna's handoff

Checked December 3, 2026 Pacific against team checkout `be1ad98` plus the R5 changes below, Python 3.11.7. Snapshot: `72c0721c147714aefdf70f7154802318051384eb59545a5fdddead5606558694`. This is local evidence. The public app must receive the two R5 fixes and pass the browser checklist below before R5 can be called fully complete.

## R5.1 and R5.2 - inputs and empty results

The existing teammate fixes passed local Streamlit AppTest checks: invalid Sensitivity input leaves Compare visible; `500,` identifies item 2; thousands-separated `10,000, 50,000, 100,000` is rejected; request and output values of 10^30 show the stated maximum rather than a Python exception. The workload limit is 10^12 per input. All three workload fields at that maximum rendered successfully locally. Invalid workload inputs clear results rather than retaining a stale shortlist.

The $0.05 default-workload budget names the budget as the cause and offers Use minimum budget / Clear budget filter. Both buttons restored results. No region has a separate prompt; its region selector restored results. The tiny-workload minimum retains sub-cent precision rather than rounding it to zero (existing empty-recovery test).

Two additional defects were reproduced before changes: `500,,1000` did not identify its blank item, and an integer Decimal minimum of 100 was formatted as 1 by trimming significant zeroes. The parser now checks blank items first. Budget recovery removes trailing zeroes only after a decimal point. Six new regression cases protect these fixes and the real-snapshot recovery interaction. `reports/r5/regressions-before.txt` shows 2 failed / 4 passed; `regressions-after.txt` shows 6 passed. No tests were deleted or disabled.

## R5.3 - four deliberate errors caught

Run `uv run python -m scripts.verify_r5_mutations`. It copies source and tests into a temporary directory, runs a clean control, changes one expression at a time, saves the actual pytest failure, restores the expression and reruns the controls. The checkout's filter hash is checked afterward. Assertion failures count; import/collection errors do not. All four mutations were caught, and the clean and restored controls both passed. Logs are under `reports/r5/`.

- Monthly cost: replace monthly token totals with one request's totals. `test_money_budget_scenarios` fails with `At index 0 diff: Decimal('0.004') != Decimal('4')`; `1 failed in 0.11s`. Log: `mutation-monthly-cost.txt`.
- Per-request cost: incorrectly multiply per-request tokens by monthly volume. The same test fails with `At index 1 diff: Decimal('4.000') != Decimal('0.004')`; `1 failed in 0.11s`. Log: `mutation-per-request-cost.txt`.
- Cheapest-first order: add `reverse=True` to the exact-cost sort. `test_cheapest_first_with_distinct_prices` fails with `At index 0 diff: ('Expensive', Decimal('8.000')) != ('Cheap', Decimal('4'))`; `1 failed in 0.53s`. Log: `mutation-cheapest-first.txt`.
- Region filter: replace `selected = rows[rows.region_normalized.isin(regions)]` with `selected = rows`. `test_region_filter_excludes_other_regions` fails with `assert ['East', 'West'] == ['East']`; `1 failed in 0.57s`. Log: `mutation-region-filter.txt`.

The two calculation mutations use separate runs of `tests/test_filter.py::test_money_budget_scenarios`; sorting and region tests are in `tests/test_final_feedback.py`. Expected fixture amounts come from explicit rates: 1,000 input tokens at $1/million plus 1,000 output tokens at $3/million equals $0.004/request and $4 for 1,000 requests. The expensive fixture doubles both rates; the region fixture contains both East and West so dropping the filter is observable.

Final restored checkout command: `.venv/bin/python -m pytest -q` (the environment-equivalent README command is `uv run pytest -q`). Actual output: `108 passed in 88.97s (0:01:28)`. Full output: `reports/r5/full-suite.txt`. The starting checkout passed 102 checks before these six additions.

## R5.4(a) Heavy everyday use

Tried: `uv run python -m scripts.verify_r5_hardening` loads the committed snapshot, selects all 36 regions, evaluates 30 successive workloads with 30 requested scenarios, checks sorted costs and pagination, then drives the real app through valid/invalid inputs, recovery buttons, page two, pinning a configuration outside the cheapest ten, clearing pins, and enabling/disabling answer-length scenarios. Existing candidate-pinning tests also cover retaining eligible pins and removing ineligible ones after filters change. Both view functions execute on Streamlit reruns, including when their tab is not foregrounded.

Found: all-region selection loads 12,354 eligible source-rate rows and yields 2,336 paired configurations, with at most 50 Compare rows per page and ten default chart candidates. Thirty entered scenarios plus the automatically included active volume produce at most 310 default chart points. The 31st entered scenario receives an error and leaves Compare visible. Thirty all-region core evaluations had median 6.18 seconds and maximum 7.26 seconds on this machine; the full interaction exercise took 257.69 seconds. These are local timings under concurrent verification load, not live latency or a concurrency benchmark. No AppTest exception or lost restoration was observed; the final opening table equaled the initial one exactly.

Changed/limits: retained the existing 30-scenario, ten-pin and 50-row bounds and loader guard, and fixed the blank-item and minimum-budget defects described above. No new performance optimization is claimed. Native tab clicks, every expander's visual layout, overlapping elements and multiple concurrent users were not verified by AppTest. Browser access failed in this session; these checks remain explicit release work, not an inherent data limit.

## R5.4(b) Unusual selections

Tried: no region; all regions; ap-east-1; $0.05, zero, exact minimum and cleared budgets; `500,`, `500,,1000`, thousands separators, 30/31 scenarios; negative input, NaN budget; 10^30 requests and output tokens; all three workload fields at 10^12; invalid answer-length lists followed by corrected lists. The existing full-suite checks also cover fractions, non-finite values, unknown region IDs, excessive pins and exact unrounded budget boundaries.

Found: targeted errors explain what to change; no-region and budget-empty states differ; recovery requires the user's click and then restores results. Invalid Sensitivity removes its chart rather than showing mislabeled stale scenarios while Compare stays available. The two additional defects above were fixed with regressions. No uncaught application exception was observed. The stated numeric maximum is an implementation guard, not an inherent restriction of the AWS data.

## R5.4(c) Tiny groups

Tried: selected ap-east-1 in the current snapshot through both the filter and the app. Found four priced configurations, two distinct labels: Kimi K3 and xai.grok-4.6. This differs from the professor's older two-row example because the reconciled snapshot recognizes additional rates. The result count matched across the filter and app.

Changed/limits: no minimum sample-size suppression was added. These are exact publisher list-rate configurations and deterministic hypothetical costs, not sampled success rates, population averages or estimated quality ranks. Cheapest-first means lowest supported list-token cost under the entered assumptions only. Small catalog coverage cannot establish a region's full deployable choices, a model's quality or account access. The existing model-access, omitted-price and billing warnings are retained; raw source/tier contexts stay distinct. A tiny shortlist must not be interpreted as a statistically reliable recommendation.

## R5.4(d) Data problems

Tried: ran the full suite, including duplicate-row accounting, blank/NaN/negative/infinite prices, literal NA preservation, non-token units, aliases for Mistral/Mistral AI and Kimi AI/Moonshot AI, missing input/output partners, ambiguous pairs, mismatched scopes/sources, mixed offer versions, missing/corrupt snapshots, and simulated download failure/checksum changes. These tests use temporary fixtures for damaged data; the committed snapshot is unchanged. The live-snapshot parser/pairing regressions also ran.

Found: duplicate fixtures are counted once; invalid prices are quarantined; zero-rate cost arithmetic remains valid; incomplete/ambiguous/context-mismatched pairs are excluded; hash/schema/quality failures stop activation with a preparation message. Provider display aliases do not merge raw pricing identities. Snapshot accounting is 7,026 + 13,315 = 20,341 source records, with 12,354 comparison-eligible and 7,987 retained noncomparable, zero quarantined and zero exact duplicates removed. Reason counts may overlap and are not an additive total. Eligible rate rows are not paired configurations.

Changed/limits: retained teammate normalization, pairing, fail-closed checks and warnings; no extra data transformation was needed for these checks. The data overview's relevant traps include metadata before CSV headers, literal NA strings, units/pricing contexts, and list files not proving actual charges or availability. Existing preparation preserves raw strings and metadata; tests exercise 1K/1M conversion and context separation. EC2/RDS-specific licensing and reservation traps do not apply to this Bedrock-only tool. R3 documents 167 reviewed in-scope unrepresented rates; this work does not certify exhaustive coverage. Conditional long-context pricing, real billing, quality, account access, incomplete publisher coverage and later price changes remain data/scope limits requiring outside evidence. Original-file verification belongs to R6.

## R5.4(e) Consistency

Tried: compared the current opening Compare table, exact breakdown and active Sensitivity rows with explicit Decimal arithmetic from the selected input/output rates. Repeated input/filter changes and restored the opening selection. Inspected README, validation sources and existing case-evidence status.

Found: at 1,000 input and output tokens and 1,000 requests, the local opening view has 176 configurations / 120 labels; Voxtral is $0.08/month and $0.00008/request. The independent expression, Compare, breakdown and active Sensitivity agree. Restoring the initial inputs reproduces the full opening table. README states how to use the app without fixing an outdated opening count. Existing validation case screenshots and old live comparisons still show the earlier 170/115 snapshot; this mismatch is explicitly flagged at the start of validation and in `reports/r3-live-release.md`. The final video was not available for inspection here, so no agreement with it is claimed.

Changed/limits: updated validation part 4 and the R5 response entries with current local evidence and test counts. The case owner must recapture/update case evidence under R1/R6, and the video owner must compare the final recording under R7. Those are unresolved release checks, not inherent data limits. Do not relabel the older screenshot comparisons as current or submit this working PDF as final until they are refreshed.

## Final live checklist for the release owner

Deploy the R5 changes to app.py and src/filter.py, then open the README address in a fresh private window. Save screenshots with URL, dataset revision, selections and outcomes. These steps are still pending; the browser connector reported its host unavailable, and native Chrome exposed no inspectable page content or usable page screenshot.

- Step 1: Default us-east-1 workload: confirm 176 configurations, 120 labels, Voxtral $0.08/month. Visit both Compare and Sensitivity; expand details and cost breakdown.
- Step 2: Enter `500,` and `500,,1000`: Compare stays visible, error names blank item 2. Enter `10,000, 50,000, 100,000`: error rejects thousands separators; no misleading chart.
- Step 3: Enter 10^30 in Requests/month and then Output tokens/request: field-specific maximum message, no traceback. Restore each field.
- Step 4: Enter budget 0.05: budget-specific empty state with exact minimum 0.08. Test Use minimum budget and Clear budget filter separately. Clear all regions and recover through Choose a region.
- Step 5: Select all regions, 30 scenarios, page two and a pin outside the cheapest ten; change workload, clear pins, toggle output scenarios and switch tabs/expanders repeatedly. Check response time and layout at normal window width. Try 31 scenarios and recover.
- Step 6: Select ap-east-1: four configurations / two labels on this snapshot. Verify Compare, exact breakdown and Sensitivity agree. Restore default inputs and compare the opening view again.
- Step 7: Refresh the R1/R6 case evidence and verify the final R7 video's discussed numbers against the same revision. Update the R5 response letter with actual live evidence paths and final validation PDF pages.

Commands to reproduce the local evidence from the repository root: `uv run pytest -q`; `uv run python -m scripts.verify_r5_mutations`; `uv run python -m scripts.verify_r5_hardening`. Mutation logs record failures deliberately; the normal suite must pass. Scripts save records under reports/r5 and do not contact AWS or change the committed snapshot.
