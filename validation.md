> **Proposed pricing branch, not the final live release:** App data on this branch changes default and case counts. The existing live screenshots and PDF were captured from team main at dataset revision `fe19f087`, not this branch. Recheck the live deployment, replace affected screenshots, update the cases and rebuild this PDF before using the proposed branch for final submission.

> **Team completion status:** R1 deployment/setup and R8 corrections are verified below. The local price-coverage review is documented below; final deployment verification, tool comparison, mutation demonstrations, full hardening report, optional-item decisions and final video remain separate team work. This PDF is the updated R1/R8 integration copy; the team must finish those sections before submission.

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

**Sophie:** The historical $4.00 estimate at 50,000 requests describes Voxtral token pricing under the stated assumptions, not an available or suitable help-desk service. Her verdict to postpone unconditional rollout remains appropriate; if her account cannot invoke this Legacy model, the price alone gives her no usable model choice under the $5 assumption. She must verify account access and test a suitable alternative before approving rollout. These lifecycle notes qualify the recommendations in the final case pages below, whose screenshots and counts were refreshed from the public live app.

The four final cases follow. They cover model evaluation, deployment location, budgeted scaling and answer format. Editable text is in `cases/elena.md`, `cases/marta.md`, `cases/sophie.md` and `cases/amy.md`; the rendered PDFs and their SHA-256 hashes are recorded in `cases/manifest.json`. Each final screenshot is captured from the live app with the relevant selections visible. Sophie’s literal dollar amounts and change-request reference are corrected under R8.

- **Elena — model pilot:** choose a model to test for customer-support summaries, then evaluate quality and access. [Case](cases/elena.pdf).
- **Marta — region deployment:** choose Frankfurt or Ireland for an already-approved extraction model, checking direct processing and account conditions. [Case](cases/marta.pdf).
- **Sophie — rollout budget:** consider expanding an internal help-desk assistant; the budget-qualified shortlist does not establish usable answers or control AWS spending. [Corrected case](cases/sophie.pdf).
- **Amy — answer format:** compare assumed generated answer lengths at a fixed configuration and request volume; savings alone do not establish usefulness. [Revised case](cases/amy.pdf).

These decisions are distinct even though their cost model and general limitations are shared. Marta supplies the difficult case where price-region evidence is insufficient; Amy also tests the boundary between hypothetical token savings and a usable product change.

<!-- INSERT_CASE_PDFS -->

## 3. Results

### Definitions and a correct result

**R3.3 price coverage on the proposed snapshot:** We reviewed 345 unused candidate source rate rows, counted as individual AWS source rate rows rather than models or complete configurations. Of these, 167 are in the app's standard, uncached text-token scope but do not reach the comparison: 154 conditional long-context input/output rates across four source model labels, and 13 input rates whose same-source, same-model, same-region standard output rate is absent from the snapshot. Ten of the 167 are input rates for five Amazon-billed source labels absent from the comparison: Claude 2.0, Claude 2.1, Claude 3 Haiku, Claude 3 Sonnet and Claude Instant (two rows each). The other 157 are prices for labels that do appear: 154 long-context rates and one unpaired input rate each for Nova Lite, Nova Micro and Nova Pro. A source label is not a count of distinct model families across publishers. The app warns that missing long-context rates can make its estimates too low. The other 178 reviewed rows are outside this comparison: 95 embedding rates, 77 Pegasus video-model output rates whose inputs are billed by video time, and six latency-optimized rates. The row-level decisions and reproducible counts are in `reports/r3-reviewed-price-rows.csv`, `reports/r3-coverage-summary.json` and `scripts/audit_r3_coverage.py`. This is a count of the reviewed inventories, not a proof that no other source spelling has been missed. Existing live case screenshots refer to an earlier snapshot and must be recaptured if the proposed pricing branch is deployed.

An underlying row is one published price dimension with its units and source attributes. A displayed configuration requires exactly one eligible input and one eligible output rate under the same context. It is not a unique model or a customer. “Eligible configurations” counts complete pairs after region and base-budget filters. “Distinct model labels” counts distinct displayed model strings in that same shortlist; it does not infer canonical identities across publishers.

Input and output rates are USD per million tokens. Monthly USD equals requests times input tokens times input rate, plus requests times output tokens times output rate, divided by one million. Per-request and per-thousand-request values use the same formula at their respective volumes. Display rounding is separate from exact arithmetic. The breakdown’s two charges must add to the exact total.

Sensitivity keeps each chosen base configuration and the fixed token assumptions, adds the active request volume, and recomputes exact amounts at each volume. A change is scenario total minus active total; “Over budget” means strictly greater than the entered budget. Equality is within budget. Output scenarios hold configuration, input and requests fixed; savings are active total minus scenario total. A zero-cost baseline leaves a percentage undefined instead of dividing by zero.

### Independent method and results

Run `uv run python scripts/validate_numbers.py`. This script imports no app modules. DuckDB SQL independently groups eligible stored rates and requires one input/output row per context. For every complete configuration it reads the preserved original attributes, normalizes original 1K/1M unit prices with Decimal, and checks those against the stored normalized rates. It separately recomputes workload amounts. Snapshot file hashes are checked against the manifest.

The proposed-snapshot run found **20,341 stored price rows** and **2,336 complete configurations across regions** before a user budget. It found **176 configurations and 120 distinct model labels in us-east-1**, and **235 configurations across Ireland and Frankfurt**. The live comparisons below describe the earlier snapshot. These are counts under the supported parser/pairing rules, not a census of available models.

- **Elena baseline:** Voxtral Mini 1.0 in us-east-1, 1,000 input/output tokens per request and 1,000 requests, costs **$0.08/month**, matching the supplied live case.
- **Marta:** the selected standard Ministral configuration costs **$0.24/month** in each of the two regions at that workload. Price equality does not prove processing location.
- **Sophie:** Voxtral costs **$0.80, $4.00 and $8.00** at 10,000, 50,000 and 100,000 monthly requests, respectively. Re-applying a $5 budget independently to the proposed snapshot gives **34, 2 and 0** qualifying configurations (the earlier live snapshot gave 33, 2 and 0). The live Sensitivity retains the base shortlist instead; its projected $8 point must remain visible and marked as over budget.
- **Amy:** Gemma’s Ireland standard rates yield totals of **$0.0725, $0.0950 and $0.1400** at 250, 500 and 1,000 assumed output tokens, holding 1,000 input tokens and 1,000 requests fixed. Input remains $0.05/month. The arithmetic cross-check `check_amy_cost.py` also gives a **48.21%** saving; the final case reads the totals directly from the live answer-length table.

### Original-file check and final live comparison

Commands run on December 3, 2026: `uv run python scripts/verify_original_rows.py` and `uv run python scripts/validate_numbers.py`. The original-file command verified 7,026 foundation-model rows and 13,315 service rows against the downloaded historical CSV bytes, for 20,341 matched source records and no unmatched records. Original file hashes, sizes and download metadata are retained in `reports/r1-r8-original-rows.txt`. This checks preserved raw-field provenance, not the completeness of price classifications.

The independent output in `reports/r1-r8-local-numbers.txt` was compared with the public final app in private Safari. The input selections and live screenshots are in the case pages; `reports/live-captures.json` records the screenshot hashes and observed values. Same snapshot revision: `fe19f087a57a6d4ece73eca109d3af0941cc3d3ee4b1f46fee22635faff6cbd1`.

- Opening view / Elena, us-east-1, 1,000 input and output tokens, 1,000 requests, no budget: independent 170 configurations / 115 labels; live 170 / 115. Voxtral independent $0.08; live $0.08. Gemma independent $0.12; live $0.12. Difference $0.04 in both.
- Marta, eu-central-1 plus eu-west-1, the same workload: independent 225 configurations; live 225. Standard Ministral 3B 3.0 independent $0.24 in each region; live $0.24 in each region.
- Sophie, us-east-1, 1,000 input and output tokens, $5 budget: independent/live 33/33 configurations at 10,000 requests, Voxtral $0.80/$0.80; 2/2 configurations at 50,000 requests, $4.00/$4.00. The live Sensitivity projects $8.00 at 100,000 and marks it over budget, agreeing with the independent $8.00. The independent budget re-filter has zero configurations at that volume; Sensitivity deliberately retains the two base-case series.
- Amy, eu-west-1 standard Gemma, 1,000 input tokens and requests: independent/live totals $0.0725/$0.0725 at 250 output tokens, $0.0950/$0.0950 at 500, and $0.1400/$0.1400 at 1,000. Independent/live savings at 250: $0.0675/$0.0675, 48.21%/48.21% after display rounding.

No discrepancies were observed for these selections on the earlier snapshot. These live comparisons do not verify the proposed pricing branch, establish current account access, model quality or actual bills.

Results are saved in reports/independent-numbers.json; no discrepancies were found. These checks validate internal rate conversion, pairing and arithmetic. They do not redownload the original AWS offers, establish current rates, validate model quality or compare invoices. The older raw-file audit in reports/validation.md is historical, not new team evidence.

## 4. Tests and hardening

### Current run and evidence

`uv run pytest -q` completed with **102 passing checks** on the proposed snapshot. An earlier reconciled run had 99 passing checks. `reports/r1-r8-local-tests.txt` records the latest full run. On a fresh Windows Server 2025 checkout with Git for Windows and `core.autocrlf=true`, the same command reported **99 passed in 35.65s**; on a fresh macOS runner it reported **99 passed in 27.47s**. Both runners activated the committed snapshot and started the server with **health ok and root HTTP 200**. Full console output is in `reports/r1-fresh-clone-final-ci.txt`, and the run is linked from `reports/r1-r8-verification.md`. Local/server tests and browser/live checks are distinct evidence.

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
