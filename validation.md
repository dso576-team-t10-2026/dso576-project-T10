> **Working draft — not ready for submission.** The case PDFs and historical figures below predate the current draft. Recheck the live app, replace all case screenshots, refresh counts and figures, and complete the price coverage review before making the final PDF.

# Team T10 — AWS Bedrock Model Cost Comparison

Our app helps AI product managers and cloud teams compare published token prices for a defined workload before evaluating a model or deployment. It supports cost screening, budget projections and answer-length scenarios. It does not determine model quality, processing location, account access or the complete AWS bill.

**Live link:** [AWS Bedrock Model Cost Comparison](https://t10-live-app-mv3yigjtbnysyuefumang9.streamlit.app/). **Demo:** [Team T10 five-minute video](https://www.youtube.com/watch?v=78k570ANMDo).

**Evidence status — November 10, 2026.** The cases reproduce supplied live-app captures. Team enhancements are verified locally and included in this repository; their public deployment has not been verified. The supplied video’s public metadata reports playback OK and a 300-second duration; its full narration and readability have not been reviewed. These limits must be resolved before claiming a fully verified live release.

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

We considered candidate pinning, per-region model-availability summaries and maximum affordable request capacity. Those remain open in the request log. We added detailed labels and fixed-configuration answer scenarios without pretending to implement a general task-quality ranking. Batch, cached and provisioned pricing, automatic purchases, real-bill forecasts and a “best model” recommendation remain outside the supported comparison. Unsupported or incomplete rows are excluded with diagnostics rather than silently merged. These choices trade catalog breadth for traceable comparisons.

The enhancements in this section are local repository changes. Existing case PDFs retain their original observations and request status as of capture; the following sections identify later local verification separately.

## 2. Cases

### Lifecycle update for Elena and Sophie (December 3, 2026)

The AWS price records identify Voxtral Mini 1.0 with usage types containing `mistral.voxtral-mini-3b-2507`. On December 3, 2026, AWS's [Voxtral Mini 3B 2507 model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-voxtral-mini-3b-2507.html) described it as a speech-to-text model and marked it Legacy, with an end-of-life date of March 30, 2027. AWS's [lifecycle guidance](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) says new customers cannot use Legacy models and existing customers may lose access after inactivity. A displayed price does not prove account access.

**Elena:** The historical recommendation to test Voxtral first is conditional on existing access and evidence that this speech-focused model meets her text-summary requirements. If her account lacks access, she cannot use it as her first pilot; she should verify access and evaluate an accessible text model instead. The $0.08 amount is only a dated token-price estimate, not a quality or access result.

**Sophie:** The historical $4.00 estimate at 50,000 requests describes Voxtral token pricing under the stated assumptions, not an available or suitable help-desk service. Her verdict to postpone unconditional rollout remains appropriate; if her account cannot invoke this Legacy model, the price alone gives her no usable model choice under the $5 assumption. She must verify account access and test a suitable alternative before approving rollout. These lifecycle notes supersede any unconditional recommendation in the historical case pages below; screenshots and counts must still be refreshed from the final live app.

The four original case PDFs follow in full. They cover model evaluation, deployment location, budgeted scaling and answer format. The PDF build inserts their original pages with links and images retained; the corresponding files and SHA-256 hashes are in cases/manifest.json. Sophie’s supplied pages are unchanged, including their existing formatting, as requested.

- **Elena — model pilot:** choose a model to test for customer-support summaries, then evaluate quality and access. [Original case](cases/elena.pdf).
- **Marta — region deployment:** choose Frankfurt or Ireland for an already-approved extraction model, checking direct processing and account conditions. [Original case](cases/marta.pdf).
- **Sophie — rollout budget:** consider expanding an internal help-desk assistant; the budget-qualified shortlist does not establish usable answers or control AWS spending. [Original case, unchanged](cases/sophie.pdf).
- **Amy — answer format:** compare assumed generated answer lengths at a fixed configuration and request volume; savings alone do not establish usefulness. [Revised case](cases/amy.pdf).

These decisions are distinct even though their cost model and general limitations are shared. Marta supplies the difficult case where price-region evidence is insufficient; Amy also tests the boundary between hypothetical token savings and a usable product change.

<!-- INSERT_CASE_PDFS -->

## 3. Numbers

### Definitions and a correct result

**Draft coverage review, not final:** The prepared October 2026 offers contain some text-token prices the comparison still does not use. A reproducible candidate inventory (`uv run python -m scripts.inventory_remaining_prices`) found 399 source rate rows under its broad filters that were not used in displayed configurations. Among these are 150 standard, uncached long-context source rate rows: 106 for Claude Haiku 5.5 (53 input and 53 output) and 44 for OpenAI GPT-6 Astra (22 input and 22 output). Both model labels also appear in the comparison at other prices. The app excludes all 150 long-context rows and does not select a long-context rate based on request length. These counts are source rate rows, not distinct models or purchasable configurations. The 399 also include unpaired records, rows without model labels, and possibly non-text offerings, so they are not a certified count of valid omitted prices. The inventory identifies 10 named labels absent from all comparisons and 83 candidate rows with blank model labels; some of the 10 may describe offerings outside the app's input/output text scope. The full record-level review is `reports/remaining-price-candidates.csv`. This review is incomplete: each remaining candidate must be checked against its original record, and all valid omissions fixed or counted before final submission. The current app warns that omitted long-context rates can make estimates too low.

An underlying row is one published price dimension with its units and source attributes. A displayed configuration requires exactly one eligible input and one eligible output rate under the same context. It is not a unique model or a customer. “Eligible configurations” counts complete pairs after region and base-budget filters. “Distinct model labels” counts distinct displayed model strings in that same shortlist; it does not infer canonical identities across publishers.

Input and output rates are USD per million tokens. Monthly USD equals requests times input tokens times input rate, plus requests times output tokens times output rate, divided by one million. Per-request and per-thousand-request values use the same formula at their respective volumes. Display rounding is separate from exact arithmetic. The breakdown’s two charges must add to the exact total.

Sensitivity keeps each chosen base configuration and the fixed token assumptions, adds the active request volume, and recomputes exact amounts at each volume. A change is scenario total minus active total; “Over budget” means strictly greater than the entered budget. Equality is within budget. Output scenarios hold configuration, input and requests fixed; savings are active total minus scenario total. A zero-cost baseline leaves a percentage undefined instead of dividing by zero.

### Independent method and results

Run `uv run python scripts/validate_numbers.py`. This script imports no app modules. DuckDB SQL independently groups eligible stored rates and requires one input/output row per context. For every complete configuration it reads the preserved original attributes, normalizes original 1K/1M unit prices with Decimal, and checks those against the stored normalized rates. It separately recomputes workload amounts. Snapshot file hashes are checked against the manifest.

The current run found **20,341 stored price rows** and **2,223 complete configurations across regions** before a user budget. It found **170 configurations and 115 distinct model labels in us-east-1**, and **225 configurations across Ireland and Frankfurt**. These are counts under the supported parser/pairing rules, not a census of available models.

- **Elena baseline:** Voxtral Mini 1.0 in us-east-1, 1,000 input/output tokens per request and 1,000 requests, costs **$0.08/month**, matching the supplied live case.
- **Marta:** the selected standard Ministral configuration costs **$0.24/month** in each of the two regions at that workload. Price equality does not prove processing location.
- **Sophie:** Voxtral costs **$0.80, $4.00 and $8.00** at 10,000, 50,000 and 100,000 monthly requests, respectively. Re-applying a $5 budget independently gives **33, 2 and 0** qualifying configurations. The live Sensitivity retains the base shortlist instead; its projected $8 point must remain visible and marked as over budget.
- **Amy:** Gemma’s Ireland standard rates yield totals of **$0.0725, $0.0950 and $0.1400** at 250, 500 and 1,000 assumed output tokens, holding 1,000 input tokens and 1,000 requests fixed. Input remains $0.05/month. The independent screenshot-based `check_amy_cost.py` also gives a **48.21%** saving for the shortest versus longest stated scenario.

Results are saved in reports/independent-numbers.json; no discrepancies were found. These checks validate internal rate conversion, pairing and arithmetic. They do not redownload the original AWS offers, establish current rates, validate model quality or compare invoices. The older raw-file audit in reports/validation.md is historical, not new team evidence.

## 4. Tests

### Current run and evidence

On December 3, 2026, the combined draft passed **99 tests** on this Mac using the existing Python 3.11 environment (`python -m pytest -q -p no:cacheprovider`). Repeat the README command on the final revision; `reports/test-results.txt` records an earlier run. A temporary server smoke check returned **health ok and HTTP 200** and stopped its server afterward. This verifies local startup and HTTP delivery, not public Streamlit deployment or browser responsiveness.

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
