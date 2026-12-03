# Change requests

Our team's log of what we found and what should change, kept in the top folder of our team repo
from Module 9 to Module 13. Pull before you edit it and push soon after.

- For each finding, copy the request template below to the end of this file, give it the next
  number and fill in every field.
- Never delete a request. When it is built, set its status to `built` with the commit; when the
  team decides against it, `declined` with the reason.
- When this file gets long, ask Codex to move the built and declined requests into a dated file
  in `change-requests-archive/` (for example `change-requests-archive/2026-11-02.md`) and leave
  only the open ones here. Numbers continue; never reuse one.

Request template:

```markdown
### CR-NN: short title

- **From:** name, YYYY-MM-DD
- **Part:** the feature, number or function
- **Evidence:** what you did and saw: the input, what you expected, what the tool gave
- **Change:** what should change, in a sentence or two
- **Priority:** high, medium or low
- **Status:** open
```

A filled request (from the class lottery app):

```markdown
### CR-01: chance above 100% with two slots

- **From:** Ana, 2026-10-21
- **Part:** `odds` (the chance of selection by wage level)
- **Evidence:** one person at Level I and one at Level IV, two slots. Both must be selected,
  so each chance is 1. `odds` gave 0.4 and 1.6.
- **Change:** select each person at most once (without replacement), so no chance passes 1.
- **Priority:** high
- **Status:** implemented locally with a precise distinct-model-label count; verified unique model identity is not inferred; public deployment pending (2026-11-10).
```

## Requests

<!-- Add new requests below this comment, at the end of the file, newest last. -->

### CR-01: Show unique-model count separately from eligible configurations

- **From:** tianshuhuang, 2026-10-25
- **Part:** Compare results summary
- **Evidence:** With the default workload, the app showed 147 eligible configurations in
  `us-east-1` and 150 in `us-west-2`. Some model names appeared multiple times because they had
  different configurations or tiers, but the summary displayed only the configuration count.
- **Change:** Display both the number of eligible configurations and the number of distinct
  models so users can understand their actual model choices.
- **Priority:** medium
- **Status:** open

### CR-02: Summarize model availability differences between regions

- **From:** tianshuhuang, 2026-10-25
- **Part:** Region selection and Compare results
- **Evidence:** When switching from `us-east-1` to `us-west-2`, the configuration count changed
  from 147 to 150, but the app did not summarize which models were unique to either region.
- **Change:** When comparing selected regions, show models shared between them and models
  available only in each specific region.
- **Priority:** medium
- **Status:** open

### CR-03: Show maximum monthly requests supported by the budget

- **From:** Siyao, 2026-10-26
- **Part:** Maximum monthly USD filter and Compare results
- **Evidence:** In us-east-1 with 1,000 input and 1,000 output tokens/request, 1,000 requests/month, Nova Micro's independently verified cost is $0.175/month. Budgets $0.17, $0.175 and $0.18 returned 5, 6 and 6 configurations respectively. The filter evaluates the entered request volume, but the result table provides no maximum request capacity for the entered budget. I want to know how much usage a fixed budget can support. At $0.18 and the same tokens/request, Nova Micro supports 1,028 whole requests: 1,028 cost $0.1799, while 1,029 cost $0.180075.
- **Change:** Add maximum whole monthly requests supported by the entered budget for each displayed configuration, using its exact unrounded per-request cost and rounding down. Keep tokens/request fixed and show the assumptions. Handle zero per-request cost explicitly rather than dividing by zero; a missing budget should leave capacity unset. This is an enhancement, not a correction to the verified cost calculation.
- **Priority:** medium
- **Status:** open

### CR-04: Show a traceable monthly token and cost breakdown

- **From:** Siyao, 2026-10-26
- **Part:** Compare monthly USD and calculation details
- **Evidence:** The Compare table shows normalized input/output rates and the final monthly amount. Its publisher details expose rate identifiers and offer metadata, but do not show monthly input/output token totals and the two component charges. During my Nova Micro check, I initially confused per-token and per-million units and estimated $175,000, then corrected my expectation to $0.175 before running the independent check. The check confirmed 1,000,000 input tokens costing $0.035 plus 1,000,000 output tokens costing $0.140; the displayed total is $0.18. I found this calculation breakdown useful for understanding the number.
- **Change:** Add per-configuration calculation details showing requests/month times input/output tokens per request, both monthly token totals, rates with explicit units, separate input/output charges, and the exact total alongside the rounded displayed total. Use the same active workload and preserve exact monetary values so users can trace unit conversion and reproduce the estimate.
- **Priority:** medium
- **Status:** implemented locally: selectable exact input/output token and cost breakdown; public deployment pending (2026-11-10).

### CR-05: Let the user pin candidates for sensitivity analysis

- **From:** hsinyuanyu, 2026-10-26
- **Part:** Compare shortlist and Sensitivity chart
- **Evidence:** With the default `us-east-1` workload, Compare returned 147 eligible configurations. Sensitivity said it uses the lowest-cost 10 and provided no control to select rows. I expected to stress-test candidates chosen for product evaluation, including a candidate that may not rank in the cheapest ten; the app only plotted its automatic low-cost subset.
- **Change:** Add a user-controlled selection or pin action to Compare and use those selected configurations in Sensitivity. Keep the full Compare results available and state any chart limit.
- **Priority:** medium
- **Status:** implemented locally for Module 13 O5: Compare supports up to ten pinned configurations from the full filtered shortlist; volume Sensitivity uses those selections. Pins survive pagination and eligible workload changes, ineligible pins are removed with a message, and clearing pins restores the default. Regression tests are in `tests/test_candidate_pinning.py`. Personal review, publication and public deployment verification are pending.

### CR-06: Allow workload-specific sensitivity volumes

- **From:** hsinyuanyu, 2026-10-26
- **Part:** Sensitivity scenario inputs
- **Evidence:** This request was drafted before the professor build was available. Live testing showed that the `Sensitivity requests/month` field accepts custom whole-number volumes: I entered `500, 1000, 2000, 5000`, pressed Enter, and the chart updated through 5,000 requests/month.
- **Change:** No change needed; the requested custom-volume behavior is already present.
- **Priority:** low
- **Status:** declined — live UI test confirmed the feature already exists.

### CR-07: Make Sensitivity candidates identifiable and auditable

- **From:** hsinyuanyu, 2026-10-26
- **Part:** Sensitivity chart candidate details
- **Evidence:** In the default `us-east-1` shortlist, Gemma 3 4B appears as two configurations with the same displayed `$0.12/month` cost but different tier context (`standard` and `standard (explicit on-demand context)`). Sensitivity showed two Gemma 3 4B lines whose labels ended in hashes `59fcf6` and `c4847f`; the line labels and hover details did not identify the tier/context difference. A PM cannot tell which priced configuration a scenario represents from the chart alone, even though the comparison table contains the distinguishing context.
- **Change:** Make each Sensitivity series open or reveal a details view containing the model, region, tier, inference/pricing context, input/output rates, source offer, and matching Compare row. Keep the short configuration ID for traceability. This would let the PM verify a scenario's price basis and distinguish configurations that otherwise look like duplicate model choices.
- **Priority:** medium
- **Status:** partially implemented locally — series labels and hover context now include tier, source and scope; a dedicated cross-view detail action remains open. Public deployment pending (2026-11-10).

### CR-08: Include the active workload in Sensitivity automatically

- **From:** Canxi Li, 2026-10-27
- **Part:** Sensitivity chart and scenario inputs
- **Evidence:** I entered `us-east-1`, 1,000 input and 10,000 output tokens/request, and 100,000 Requests/month. With the unchanged Sensitivity field `500, 1000, 2000`, the chart stopped at 2,000 and omitted the workload used for the Compare shortlist. After I manually entered `1000, 10000, 100000`, that current workload appeared on the chart.
- **Change:** Always add the active Requests/month value to the plotted scenarios and mark it as the base case, while retaining user-entered scenario values. Keep the chart and Compare shortlist tied to the same workload even when the scenario field is left at its default.
- **Priority:** medium
- **Status:** implemented locally: active request volume included and marked; public deployment pending (2026-11-10).

### CR-09: Show numeric Sensitivity results beside the chart

- **From:** Canxi Li, 2026-10-27
- **Part:** Sensitivity monthly USD values
- **Evidence:** For Llama 3.2 1B in `us-east-1` at 50,000 requests/month, 1,000 input and 10,000 output tokens/request, the app calculated $55.00. My separate check of the original AWS input and output rates returned $5.00 plus $50.00, also $55.00. The Sensitivity view plots scenario amounts as lines but provides no table of exact values or differences from the active workload, making comparisons across overlapping lines depend on hovering each point.
- **Change:** Add a scenario results table for the plotted configurations, with the request volume, exact estimated monthly USD, and change in USD from the active workload. Keep the chart for trends and the table for reading and comparing actual amounts.
- **Priority:** medium
- **Status:** implemented locally: exact scenario amounts, deltas and budget flags shown; public deployment pending (2026-11-10).

### CR-10: Warn when processing location is unverified in the Bedrock cost comparison

- **From:** Tianna (Amy case), 2026-11-09
- **Part:** AWS Bedrock Model Cost Comparison — Compare table, Serving scope
- **Evidence:** In the live app, selecting `eu-west-1` and `eu-central-1`, with 1,000 input tokens and 1,000 output tokens per request, 1,000 requests/month and no budget, returned 214 eligible configurations. The visible rows show “unspecified” serving scope. Amy’s company requires documents to stay within the EU, and she requires confirmation of processing location before choosing. Evidence is saved in `screenshots/amy-settings.png` and `screenshots/amy-results.png`.
- **Change:** Show a warning beside configurations whose serving scope is “unspecified”: “Processing location unverified. Check the model’s AWS inference configuration before relying on it for a data-location requirement.” Link to AWS’s [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html). Keep these configurations visible for cost comparisons. Do not label an unknown processing location as verified.
- **Priority:** medium
- **Status:** withdrawn — Tianna’s original region case overlaps Marta’s case. The revised answer-length case uses CR-11. The evidence above remains historical.

### CR-11: Compare output-token scenarios while holding the configuration fixed

- **From:** Tianna (Amy answer-length case), 2026-11-09
- **Part:** AWS Bedrock Model Cost Comparison — Sensitivity
- **Evidence:** The live screenshot shows Gemma 3 4B in `eu-west-1`, standard tier, with input $0.05 and output $0.09 per million tokens, at 1,000 tokens in/out per request and 1,000 requests/month. `check_amy_cost.py` calculates $0.1400/month at 1,000 output tokens, $0.0950 at 500, and $0.0725 at 250. These are calculated scenarios, not screenshots of altered live inputs. `src/filter.py`, `evaluate()`, generates Sensitivity series by varying requests while holding both token counts fixed; `src/views.py` states that limitation.
- **Change:** Add an optional output-tokens/request scenario mode. Hold the selected configuration, input tokens/request and requests/month fixed, show the exact input charge, output charge, total and savings for each scenario, and identify the configuration and assumptions. Label output tokens as assumed generated usage, not a guaranteed response length or a model setting. Preserve the existing request-volume mode and default behavior. This extends CR-04’s calculation breakdown to multiple answer-length scenarios; it does not duplicate CR-09’s table of request-volume scenarios.
- **Priority:** medium
- **Status:** implemented locally: optional fixed-configuration output-token scenarios; tests and independent arithmetic included; public deployment pending (2026-11-10).

### CR-12: Mark the budget threshold in volume Sensitivity

- **From:** Sophie's submitted rollout-budget case; reconciled with the shared log on 2026-12-03 for R8.1(b). The submitted case called this CR-10, but that number already identifies the unrelated, withdrawn processing-location request above.
- **Part:** Sensitivity budget reference line and over-budget markers.
- **Evidence:** The original Sophie case describes a $5 monthly budget and Voxtral costs of $4.00 at 50,000 requests and $8.00 at 100,000 requests. Its requested chart crossing indicator is distinct from CR-03's affordable request capacity and CR-09's numeric table.
- **Change:** Keep projected costs visible at all entered volumes, show the entered budget as a reference line, and mark scenario points whose exact cost exceeds it. Explain that the chart is a projection, not an AWS spending limit.
- **Priority:** medium
- **Status:** implemented in `src/views.py:sensitivity` and `src/filter.py:volume_scenarios` by the team decision-view work in commit `71818d6`; recorded under its correct shared-log number for R8. Public release verification is recorded separately in `reports/r1-r8-verification.md`.
