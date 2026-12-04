> **Live pricing update, evidence incomplete:** The app now runs snapshot `72c0721c`, with 176 default configurations and 120 labels. Existing case screenshots and their recorded live comparisons show the older `fe19f087` snapshot. Recheck all case decisions on the current app, replace the screenshots, update case sources and rebuild this PDF before submission.

> **Team completion status:** R1 deployment/setup and R8 corrections are verified below. The price-coverage review is documented below; final live case verification, tool comparison, live/browser hardening checks, optional-item decisions and final video remain separate team work. R5 local verification, mutation evidence and the five-heading hardening report are included in part 4. This PDF is a working integration copy; the team must finish those sections before submission.

# Team T10 — AWS Bedrock Model Cost Comparison

Our app helps AI product managers and cloud teams compare published token prices for a defined workload before evaluating a model or deployment. It supports cost screening, budget projections and answer-length scenarios. It does not determine model quality, processing location, account access or the complete AWS bill.

**Live link:** [AWS Bedrock Model Cost Comparison](https://dso576-t10-final.streamlit.app/). **Demo:** [Team T10 five-minute video](https://www.youtube.com/watch?v=78k570ANMDo).

**Release evidence — December 3, 2026.** The detailed release record is `reports/r1-r8-verification.md`. Local checks, actual Windows/macOS fresh-clone checks and public live captures are recorded separately. The final case sources are editable Markdown; their PDF build validates the recorded screenshot hashes and live URL. The video is a separately owned deliverable and is not certified by the setup and documentation checks below.

The app uses a committed processed snapshot of the two full Bedrock offer files, not sample rows. Its source publications are October 12 and October 16, 2026. It compares supported standard, uncached token-rate pairs rather than all AWS services or all purchasing options. Snapshot lineage and exclusions are retained with the data.

## 1. Design

### Users, research and decision boundaries

A product manager needs a priced shortlist before spending time on task evaluation. A cloud engineer must distinguish the price’s region from where inference actually runs. An operations manager needs to explore demand growth against a budget. A product owner comparing detailed and concise answers needs input and output costs separated. These are realistic scenario roles illustrated by the cases, not interview findings or measured deployment histories.

Amazon Web Services’ [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) separates pricing contexts and model charges. Supporting sentence: “Pricing is dependent on the modality, provider, and model.” This supports preserving rate context and explaining that the selected token comparison does not cover every assistant charge.

The FinOps Foundation’s [How to Build a Generative AI Cost and Usage Tracker](https://www.finops.org/wg/how-to-build-a-generative-ai-cost-and-usage-tracker/) emphasizes token-based tracking and distinguishes input from generated tokens. Its guidance motivates explicit workload assumptions rather than treating every request as the same amount of work. AWS’s [model invocation logging guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html) documents input/output data and token-count evidence; none of the cases supplies observed production logs.

AWS’s [model-selection guidance](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genperf02-bp03.html) calls for tests using task-specific prompt-response pairs. Supporting sentence: “Define minimum performance and response quality thresholds for your workload.” Therefore, we do not rank models by unsupported quality claims. AWS’s [regional availability guide](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) distinguishes in-Region, geographic and global routing; a price-region label alone does not certify processing location. AWS’s [InferenceConfiguration reference](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html) defines maxTokens as a ceiling, motivating the distinction between assumed generated length and a response limit.

### Why the features serve these decisions

- **Explicit workload and budget inputs:** users can price their own assumptions. Empty selections and invalid values receive feedback; assumptions remain visible.
- **Context-preserving Compare table:** the price pair is matched by model, source, offer version, region and pricing context. Decimal arithmetic avoids money errors from early rounding. Provider, tier and serving scope remain visible.
- **Distinct model-label count:** repeated configurations no longer look like an equal number of different model names. We deliberately call these labels, not validated unique model IDs.
- **Selectable exact breakdown:** monthly input/output token totals, rates and separate charges explain the estimate and its rounding.
- **Volume Sensitivity:** the active volume is always included, exact values and changes appear in a table, and a budget line and over-budget markers reveal crossings. The budget filters the base shortlist; it is not re-applied to erase higher scenario costs or enforce an AWS spending limit.
- **Identifiable series:** labels include model, region, source, tier, scope and a short configuration ID, distinguishing otherwise similar names.
- **Optional answer-length scenarios:** one configuration, input size and request volume stay fixed while assumed generated output changes. Exact input/output charges and savings prevent confusion between reducing one component and reducing total cost.

### Alternatives and deliberate exclusions

An AWS price-table spreadsheet offers transparent manual calculation; our app automates a comparable workload over many supported configurations. Billing tools and invocation logs provide actual usage evidence, which our hypothetical scenarios do not replace. Task evaluations and AWS deployment documentation remain necessary for quality and location decisions.

Candidate pinning is implemented (CR-05), retaining exact configuration identities and allowing up to ten choices across Compare pages. Per-region availability summaries and maximum affordable request capacity remain separate requests. We added detailed labels and fixed-configuration answer scenarios without pretending to implement a general task-quality ranking. Batch, cached and provisioned pricing, automatic purchases, real-bill forecasts and a “best model” recommendation remain outside the supported comparison. Unsupported or incomplete rows are excluded with diagnostics rather than silently merged. These choices trade catalog breadth for traceable comparisons.

These features are included in the submitted repository. Case evidence must come from the same code and snapshot on the README live link; `reports/live-captures.json` records the source and hash of each final screenshot.

## 2. Cases

### Lifecycle update for Elena and Sophie (December 3, 2026)

The AWS price records identify Voxtral Mini 1.0 with usage types containing `mistral.voxtral-mini-3b-2507`. On December 3, 2026, AWS's [Voxtral Mini 3B 2507 model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-voxtral-mini-3b-2507.html) described it as a speech-to-text model and marked it Legacy, with an end-of-life date of March 30, 2027. AWS's [lifecycle guidance](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) says new customers cannot use Legacy models and existing customers may lose access after inactivity. A displayed price does not prove account access.

**Elena:** The historical recommendation to test Voxtral first is conditional on existing access and evidence that this speech-focused model meets her text-summary requirements. If her account lacks access, she cannot use it as her first pilot; she should verify access and evaluate an accessible text model instead. The $0.08 amount is only a dated token-price estimate, not a quality or access result.

**Sophie:** The historical $4.00 estimate at 50,000 requests describes Voxtral token pricing under the stated assumptions, not an available or suitable help-desk service. Her verdict to postpone unconditional rollout remains appropriate; if her account cannot invoke this Legacy model, the price alone gives her no usable model choice under the $5 assumption. She must verify account access and test a suitable alternative before approving rollout. These lifecycle notes qualify the recommendations in the final case pages below, whose screenshots and counts were captured from the earlier public live app.

The four final cases follow. They cover model evaluation, deployment location, budgeted scaling and answer format. Editable text is in `cases/elena.md`, `cases/marta.md`, `cases/sophie.md` and `cases/amy.md`; the rendered PDFs and their SHA-256 hashes are recorded in `cases/manifest.json`. Each final screenshot is captured from the live app with the relevant selections visible. Sophie’s literal dollar amounts and change-request reference are corrected under R8.

- **Elena — model pilot:** choose a model to test for customer-support summaries, then evaluate quality and access. [Case](cases/elena.pdf).
- **Marta — region deployment:** choose Frankfurt or Ireland for an already-approved extraction model, checking direct processing and account conditions. [Case](cases/marta.pdf).
- **Sophie — rollout budget:** consider expanding an internal help-desk assistant; the budget-qualified shortlist does not establish usable answers or control AWS spending. [Corrected case](cases/sophie.pdf).
- **Amy — answer format:** compare assumed generated answer lengths at a fixed configuration and request volume; savings alone do not establish usefulness. [Revised case](cases/amy.pdf).

These decisions are distinct even though their cost model and general limitations are shared. Marta supplies the difficult case where price-region evidence is insufficient; Amy also tests the boundary between hypothetical token savings and a usable product change.

<!-- INSERT_CASE_PDFS -->

## 3. Results

### Definitions and a correct result

**R3.3 price coverage on the deployed snapshot:** We reviewed 345 unused candidate source rate rows, counted as individual AWS source rate rows rather than models or complete configurations. Of these, 167 are in the app's standard, uncached text-token scope but do not reach the comparison: 154 conditional long-context input/output rates across four source model labels, and 13 input rates whose same-source, same-model, same-region standard output rate is absent from the snapshot. Ten of the 167 are input rates for five Amazon-billed source labels absent from the comparison: Claude 2.0, Claude 2.1, Claude 3 Haiku, Claude 3 Sonnet and Claude Instant (two rows each). The other 157 are prices for labels that do appear: 154 long-context rates and one unpaired input rate each for Nova Lite, Nova Micro and Nova Pro. A source label is not a count of distinct model families across publishers. The app warns that missing long-context rates can make its estimates too low. The other 178 reviewed rows are outside this comparison: 95 embedding rates, 77 Pegasus video-model output rates whose inputs are billed by video time, and six latency-optimized rates. The row-level decisions and reproducible counts are in `reports/r3-reviewed-price-rows.csv`, `reports/r3-coverage-summary.json` and `scripts/audit_r3_coverage.py`. This is a count of the reviewed inventories, not a proof that no other source spelling has been missed. Existing live case screenshots refer to an earlier snapshot and must be recaptured for the deployed pricing update.

An underlying row is one published price dimension with its units and source attributes. A displayed configuration requires exactly one eligible input and one eligible output rate under the same context. It is not a unique model or a customer. “Eligible configurations” counts complete pairs after region and base-budget filters. “Distinct model labels” counts distinct displayed model strings in that same shortlist; it does not infer canonical identities across publishers.

Input and output rates are USD per million tokens. Monthly USD equals requests times input tokens times input rate, plus requests times output tokens times output rate, divided by one million. Per-request and per-thousand-request values use the same formula at their respective volumes. Display rounding is separate from exact arithmetic. The breakdown’s two charges must add to the exact total.

Sensitivity keeps each chosen base configuration and the fixed token assumptions, adds the active request volume, and recomputes exact amounts at each volume. A change is scenario total minus active total; “Over budget” means strictly greater than the entered budget. Equality is within budget. Output scenarios hold configuration, input and requests fixed; savings are active total minus scenario total. A zero-cost baseline leaves a percentage undefined instead of dividing by zero.

### Independent method and results

Run `uv run python scripts/validate_numbers.py`. This script imports no app modules. DuckDB SQL independently groups eligible stored rates and requires one input/output row per context. For every complete configuration it reads the preserved original attributes, normalizes original 1K/1M unit prices with Decimal, and checks those against the stored normalized rates. It separately recomputes workload amounts. Snapshot file hashes are checked against the manifest.

The deployed-snapshot run found **20,341 stored price rows** and **2,336 complete configurations across regions** before a user budget. It found **176 configurations and 120 distinct model labels in us-east-1**, and **235 configurations across Ireland and Frankfurt**. The live comparisons below describe the earlier snapshot. These are counts under the supported parser/pairing rules, not a census of available models.

- **Elena baseline:** Voxtral Mini 1.0 in us-east-1, 1,000 input/output tokens per request and 1,000 requests, costs **$0.08/month**, matching the supplied live case.
- **Marta:** the selected standard Ministral configuration costs **$0.24/month** in each of the two regions at that workload. Price equality does not prove processing location.
- **Sophie:** Voxtral costs **$0.80, $4.00 and $8.00** at 10,000, 50,000 and 100,000 monthly requests, respectively. Re-applying a $5 budget independently to the deployed snapshot gives **34, 2 and 0** qualifying configurations (the earlier live snapshot gave 33, 2 and 0). The live Sensitivity retains the base shortlist instead; its projected $8 point must remain visible and marked as over budget.
- **Amy:** Gemma’s Ireland standard rates yield totals of **$0.0725, $0.0950 and $0.1400** at 250, 500 and 1,000 assumed output tokens, holding 1,000 input tokens and 1,000 requests fixed. Input remains $0.05/month. The arithmetic cross-check `check_amy_cost.py` also gives a **48.21%** saving; the final case reads the totals directly from the live answer-length table.

### Original-file check and final live comparison

Commands run on December 3, 2026: `uv run python scripts/verify_original_rows.py` and `uv run python scripts/validate_numbers.py`. The original-file command verified 7,026 foundation-model rows and 13,315 service rows against the downloaded historical CSV bytes, for 20,341 matched source records and no unmatched records. Original file hashes, sizes and download metadata are retained in `reports/r1-r8-original-rows.txt`. This checks preserved raw-field provenance, not the completeness of price classifications.

The independent output in `reports/r1-r8-local-numbers.txt` was compared with the public final app in private Safari. The input selections and live screenshots are in the case pages; `reports/live-captures.json` records the screenshot hashes and observed values. Same snapshot revision: `fe19f087a57a6d4ece73eca109d3af0941cc3d3ee4b1f46fee22635faff6cbd1`.

- Opening view / Elena, us-east-1, 1,000 input and output tokens, 1,000 requests, no budget: independent 170 configurations / 115 labels; live 170 / 115. Voxtral independent $0.08; live $0.08. Gemma independent $0.12; live $0.12. Difference $0.04 in both.
- Marta, eu-central-1 plus eu-west-1, the same workload: independent 225 configurations; live 225. Standard Ministral 3B 3.0 independent $0.24 in each region; live $0.24 in each region.
- Sophie, us-east-1, 1,000 input and output tokens, $5 budget: independent/live 33/33 configurations at 10,000 requests, Voxtral $0.80/$0.80; 2/2 configurations at 50,000 requests, $4.00/$4.00. The live Sensitivity projects $8.00 at 100,000 and marks it over budget, agreeing with the independent $8.00. The independent budget re-filter has zero configurations at that volume; Sensitivity deliberately retains the two base-case series.
- Amy, eu-west-1 standard Gemma, 1,000 input tokens and requests: independent/live totals $0.0725/$0.0725 at 250 output tokens, $0.0950/$0.0950 at 500, and $0.1400/$0.1400 at 1,000. Independent/live savings at 250: $0.0675/$0.0675, 48.21%/48.21% after display rounding.

No discrepancies were observed for these selections on the earlier snapshot. These live comparisons do not verify the current deployed snapshot, establish current account access, model quality or actual bills.

Results are saved in reports/independent-numbers.json; no discrepancies were found. These checks validate internal rate conversion, pairing and arithmetic. They do not redownload the original AWS offers, establish current rates, validate model quality or compare invoices. The older raw-file audit in reports/validation.md is historical, not new team evidence.

## 4. Tests and hardening

### Current run and evidence

`.venv/bin/python -m pytest -q` completed with **108 passing checks in 88.97 seconds** after the R5 fixes on the current local snapshot (use `uv run pytest -q` in the README environment). `reports/r5/full-suite.txt` records this run. The starting checkout passed 102 checks before six R5 regressions were added; the older `reports/r1-r8-local-tests.txt` and fresh-clone records below remain historical deployment evidence. On a fresh Windows Server 2025 checkout with Git for Windows and `core.autocrlf=true`, the same command reported **99 passed in 35.65s**; on a fresh macOS runner it reported **99 passed in 27.47s**. Both runners activated the committed snapshot and started the server with **health ok and root HTTP 200**. Full console output is in `reports/r1-fresh-clone-final-ci.txt`, and the run is linked from `reports/r1-r8-verification.md`. Local/server tests and browser/live checks are distinct evidence.

### What the tests protect

The starting suite contributes 41 checks covering source normalization, bad units/prices, duplicate accounting, incomplete/ambiguous rate pairs, source/scope boundaries, exact budget boundaries, pagination, input validation, revision/hash checks, caching and UI empty/error states. Synthetic fixtures make the expected values explicit; real-snapshot AppTest checks complement them.

The team adds **11 decision-view checks** in tests/test_team_decisions.py:

- The active request volume remains in scenarios even when omitted from the input list; exact base/delta amounts and over-budget flags agree, including equality at the budget.
- Exact input and output charges sum to the total; different tier contexts have distinct series labels.
- Fixed-configuration Gemma answer scenarios reproduce independently specified input, output, total and savings values.
- Duplicate lengths collapse, longer outputs can have negative savings, and zero baselines never divide by zero.
- Six invalid-length cases cover empty lists, negative/fractional/non-finite/blank inputs and excessive scenario lists.
- Real-snapshot UI checks exercise label counts, numeric results, budget shapes/markers, active-volume inclusion, optional answer-length results and invalid-input cleanup.

Two additional downloader-outcome checks exercise a simulated network failure and a changed upstream checksum without network access. They were present locally before this completion work and are now included as team evidence, not claimed as newly authored in this session. The existing UI test expectation was updated to account for the added numeric table.

These additions prioritize decision errors that plausible-looking prices can hide: a missing base case, a silently dropped over-budget scenario, a misleading percentage and stale results after invalid input. Tests do not guarantee quality, latency, account quotas, processing location or future AWS price freshness. A changed runtime/deployment requires its own public check; local success must not be presented as a completed live deployment.


### R1 setup regression and R8 document checks

`tests/test_windows_checkout.py` first failed on `provenance.json` after an actual Git checkout with Windows-default line-ending conversion. Pinning snapshot JSON files to LF in `.gitattributes` made the regression pass without weakening SHA-256 validation. `.github/workflows/setup-check.yml` performs real Windows/macOS fresh-clone checks. No test was removed for this fix.

R3.1 regression tests preserve exact Token Count publisher pairs and existing configuration identities. R5.2 tests exercise budget/no-region messages and their recovery controls. Candidate-pinning tests protect user-selected configurations across pages and eligible workload changes. These are reconciled teammate contributions, not newly claimed author decisions.

For R8, `cases/sophie.md` uses CR-12, matching the budget-line/marker entry in `change-requests.md`. CR-10 remains the unrelated withdrawn processing-location request. Literal dollar signs are rendered as text rather than math delimiters. The PDF builder checks that the monetary amounts survive text extraction; rendered pages are also inspected for readability. The final build requires matching hashes for the live screenshot assets.


### R5 verification scope and provenance

Checked December 3, 2026 Pacific, Python 3.11.7, team checkout be1ad98 plus the R5 changes. Snapshot revision: `72c0721c147714aefdf70f7154802318051384eb59545a5fdddead5606558694`. Source hashes, all interaction events and timing measurements are saved in `reports/r5/hardening.json`; mutation records and actual failure output are in `reports/r5/`. The complete editable handoff is `reports/r5-handoff.md`. These local checks do not certify the public deployment or final video.

### R5.1 and R5.2 - inputs and empty results

The existing teammate fixes passed local Streamlit AppTest checks: invalid Sensitivity input leaves Compare visible; `500,` identifies item 2; thousands-separated `10,000, 50,000, 100,000` is rejected; request and output values of 10^30 show the stated maximum rather than a Python exception. The workload limit is 10^12 per input. All three workload fields at that maximum rendered successfully locally. Invalid workload inputs clear results rather than retaining a stale shortlist.

The $0.05 default-workload budget names the budget as the cause and offers Use minimum budget / Clear budget filter. Both buttons restored results. No region has a separate prompt; its region selector restored results. The tiny-workload minimum retains sub-cent precision rather than rounding it to zero (existing empty-recovery test).

Two additional defects were reproduced before changes: `500,,1000` did not identify its blank item, and an integer Decimal minimum of 100 was formatted as 1 by trimming significant zeroes. The parser now checks blank items first. Budget recovery removes trailing zeroes only after a decimal point. Six new regression cases protect these fixes and the real-snapshot recovery interaction. `reports/r5/regressions-before.txt` shows 2 failed / 4 passed; `regressions-after.txt` shows 6 passed. No tests were deleted or disabled.

### R5.3 - four deliberate errors caught

Run `uv run python -m scripts.verify_r5_mutations`. It copies source and tests into a temporary directory, runs a clean control, changes one expression at a time, saves the actual pytest failure, restores the expression and reruns the controls. The checkout's filter hash is checked afterward. Assertion failures count; import/collection errors do not. All four mutations were caught, and the clean and restored controls both passed. Logs are under `reports/r5/`.

- Monthly cost: replace monthly token totals with one request's totals. `test_money_budget_scenarios` fails with `At index 0 diff: Decimal('0.004') != Decimal('4')`; `1 failed in 0.11s`. Log: `mutation-monthly-cost.txt`.
- Per-request cost: incorrectly multiply per-request tokens by monthly volume. The same test fails with `At index 1 diff: Decimal('4.000') != Decimal('0.004')`; `1 failed in 0.11s`. Log: `mutation-per-request-cost.txt`.
- Cheapest-first order: add `reverse=True` to the exact-cost sort. `test_cheapest_first_with_distinct_prices` fails with `At index 0 diff: ('Expensive', Decimal('8.000')) != ('Cheap', Decimal('4'))`; `1 failed in 0.53s`. Log: `mutation-cheapest-first.txt`.
- Region filter: replace `selected = rows[rows.region_normalized.isin(regions)]` with `selected = rows`. `test_region_filter_excludes_other_regions` fails with `assert ['East', 'West'] == ['East']`; `1 failed in 0.57s`. Log: `mutation-region-filter.txt`.

The two calculation mutations use separate runs of `tests/test_filter.py::test_money_budget_scenarios`; sorting and region tests are in `tests/test_final_feedback.py`. Expected fixture amounts come from explicit rates: 1,000 input tokens at $1/million plus 1,000 output tokens at $3/million equals $0.004/request and $4 for 1,000 requests. The expensive fixture doubles both rates; the region fixture contains both East and West so dropping the filter is observable.

Final restored checkout command: `.venv/bin/python -m pytest -q` (the environment-equivalent README command is `uv run pytest -q`). Actual output: `108 passed in 88.97s (0:01:28)`. Full output: `reports/r5/full-suite.txt`. The starting checkout passed 102 checks before these six additions.

### R5.4(a) Heavy everyday use

Tried: `uv run python -m scripts.verify_r5_hardening` loads the committed snapshot, selects all 36 regions, evaluates 30 successive workloads with 30 requested scenarios, checks sorted costs and pagination, then drives the real app through valid/invalid inputs, recovery buttons, page two, pinning a configuration outside the cheapest ten, clearing pins, and enabling/disabling answer-length scenarios. Existing candidate-pinning tests also cover retaining eligible pins and removing ineligible ones after filters change. Both view functions execute on Streamlit reruns, including when their tab is not foregrounded.

Found: all-region selection loads 12,354 eligible source-rate rows and yields 2,336 paired configurations, with at most 50 Compare rows per page and ten default chart candidates. Thirty entered scenarios plus the automatically included active volume produce at most 310 default chart points. The 31st entered scenario receives an error and leaves Compare visible. Thirty all-region core evaluations had median 6.18 seconds and maximum 7.26 seconds on this machine; the full interaction exercise took 257.69 seconds. These are local timings under concurrent verification load, not live latency or a concurrency benchmark. No AppTest exception or lost restoration was observed; the final opening table equaled the initial one exactly.

Changed/limits: retained the existing 30-scenario, ten-pin and 50-row bounds and loader guard, and fixed the blank-item and minimum-budget defects described above. No new performance optimization is claimed. Native tab clicks, every expander's visual layout, overlapping elements and multiple concurrent users were not verified by AppTest. Browser access failed in this session; these checks remain explicit release work, not an inherent data limit.

### R5.4(b) Unusual selections

Tried: no region; all regions; ap-east-1; $0.05, zero, exact minimum and cleared budgets; `500,`, `500,,1000`, thousands separators, 30/31 scenarios; negative input, NaN budget; 10^30 requests and output tokens; all three workload fields at 10^12; invalid answer-length lists followed by corrected lists. The existing full-suite checks also cover fractions, non-finite values, unknown region IDs, excessive pins and exact unrounded budget boundaries.

Found: targeted errors explain what to change; no-region and budget-empty states differ; recovery requires the user's click and then restores results. Invalid Sensitivity removes its chart rather than showing mislabeled stale scenarios while Compare stays available. The two additional defects above were fixed with regressions. No uncaught application exception was observed. The stated numeric maximum is an implementation guard, not an inherent restriction of the AWS data.

### R5.4(c) Tiny groups

Tried: selected ap-east-1 in the current snapshot through both the filter and the app. Found four priced configurations, two distinct labels: Kimi K3 and xai.grok-4.6. This differs from the professor's older two-row example because the reconciled snapshot recognizes additional rates. The result count matched across the filter and app.

Changed/limits: no minimum sample-size suppression was added. These are exact publisher list-rate configurations and deterministic hypothetical costs, not sampled success rates, population averages or estimated quality ranks. Cheapest-first means lowest supported list-token cost under the entered assumptions only. Small catalog coverage cannot establish a region's full deployable choices, a model's quality or account access. The existing model-access, omitted-price and billing warnings are retained; raw source/tier contexts stay distinct. A tiny shortlist must not be interpreted as a statistically reliable recommendation.

### R5.4(d) Data problems

Tried: ran the full suite, including duplicate-row accounting, blank/NaN/negative/infinite prices, literal NA preservation, non-token units, aliases for Mistral/Mistral AI and Kimi AI/Moonshot AI, missing input/output partners, ambiguous pairs, mismatched scopes/sources, mixed offer versions, missing/corrupt snapshots, and simulated download failure/checksum changes. These tests use temporary fixtures for damaged data; the committed snapshot is unchanged. The live-snapshot parser/pairing regressions also ran.

Found: duplicate fixtures are counted once; invalid prices are quarantined; zero-rate cost arithmetic remains valid; incomplete/ambiguous/context-mismatched pairs are excluded; hash/schema/quality failures stop activation with a preparation message. Provider display aliases do not merge raw pricing identities. Snapshot accounting is 7,026 + 13,315 = 20,341 source records, with 12,354 comparison-eligible and 7,987 retained noncomparable, zero quarantined and zero exact duplicates removed. Reason counts may overlap and are not an additive total. Eligible rate rows are not paired configurations.

Changed/limits: retained teammate normalization, pairing, fail-closed checks and warnings; no extra data transformation was needed for these checks. The data overview's relevant traps include metadata before CSV headers, literal NA strings, units/pricing contexts, and list files not proving actual charges or availability. Existing preparation preserves raw strings and metadata; tests exercise 1K/1M conversion and context separation. EC2/RDS-specific licensing and reservation traps do not apply to this Bedrock-only tool. R3 documents 167 reviewed in-scope unrepresented rates; this work does not certify exhaustive coverage. Conditional long-context pricing, real billing, quality, account access, incomplete publisher coverage and later price changes remain data/scope limits requiring outside evidence. Original-file verification belongs to R6.

### R5.4(e) Consistency

Tried: compared the current opening Compare table, exact breakdown and active Sensitivity rows with explicit Decimal arithmetic from the selected input/output rates. Repeated input/filter changes and restored the opening selection. Inspected README, validation sources and existing case-evidence status.

Found: at 1,000 input and output tokens and 1,000 requests, the local opening view has 176 configurations / 120 labels; Voxtral is $0.08/month and $0.00008/request. The independent expression, Compare, breakdown and active Sensitivity agree. Restoring the initial inputs reproduces the full opening table. README states how to use the app without fixing an outdated opening count. Existing validation case screenshots and old live comparisons still show the earlier 170/115 snapshot; this mismatch is explicitly flagged at the start of validation and in `reports/r3-live-release.md`. The final video was not available for inspection here, so no agreement with it is claimed.

Changed/limits: updated validation part 4 and the R5 response entries with current local evidence and test counts. The case owner must recapture/update case evidence under R1/R6, and the video owner must compare the final recording under R7. Those are unresolved release checks, not inherent data limits. Do not relabel the older screenshot comparisons as current or submit this working PDF as final until they are refreshed.

### Final live checklist for the release owner

Deploy the R5 changes to app.py and src/filter.py, then open the README address in a fresh private window. Save screenshots with URL, dataset revision, selections and outcomes. These steps are still pending; the browser connector reported its host unavailable, and native Chrome exposed no inspectable page content or usable page screenshot.

- Step 1: Default us-east-1 workload: confirm 176 configurations, 120 labels, Voxtral $0.08/month. Visit both Compare and Sensitivity; expand details and cost breakdown.
- Step 2: Enter `500,` and `500,,1000`: Compare stays visible, error names blank item 2. Enter `10,000, 50,000, 100,000`: error rejects thousands separators; no misleading chart.
- Step 3: Enter 10^30 in Requests/month and then Output tokens/request: field-specific maximum message, no traceback. Restore each field.
- Step 4: Enter budget 0.05: budget-specific empty state with exact minimum 0.08. Test Use minimum budget and Clear budget filter separately. Clear all regions and recover through Choose a region.
- Step 5: Select all regions, 30 scenarios, page two and a pin outside the cheapest ten; change workload, clear pins, toggle output scenarios and switch tabs/expanders repeatedly. Check response time and layout at normal window width. Try 31 scenarios and recover.
- Step 6: Select ap-east-1: four configurations / two labels on this snapshot. Verify Compare, exact breakdown and Sensitivity agree. Restore default inputs and compare the opening view again.
- Step 7: Refresh the R1/R6 case evidence and verify the final R7 video's discussed numbers against the same revision. Update the R5 response letter with actual live evidence paths and final validation PDF pages.

Commands to reproduce the local evidence from the repository root: `uv run pytest -q`; `uv run python -m scripts.verify_r5_mutations`; `uv run python -m scripts.verify_r5_hardening`. Mutation logs record failures deliberately; the normal suite must pass. Scripts save records under reports/r5 and do not contact AWS or change the committed snapshot.
