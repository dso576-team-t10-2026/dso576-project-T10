# Sophie: should the internal IT help-desk assistant expand?

**Bottom line.** At 50,000 requests/month, the defined workload costs $4.00/month for Voxtral Mini 1.0, below Sophie's $5 token-charge budget, with $1.00 headroom. Postpone unconditional rollout approval: a priced row is not proof of help-desk answer quality, latency, current model access or actual usage. At 100,000 requests, the same assumptions cost $8.00/month, above her budget.

## 1. The person and the decision

Sophie is a fictional AI operations manager at a small SaaS startup. In this scenario, her team pilots an internal IT help-desk assistant in `us-east-1`. She must decide whether to expand next month from a 10,000-request planning case to 50,000 requests/month under a $5 token-charge budget. Each request assumes 1,000 input and 1,000 output tokens. These are assumptions, not measured pilot usage; no usage log was supplied. A poor decision could authorize spending beyond the budget or an assistant that gives unusable answers.

## 2. Her situation and alternatives

Sophie needs observed request/token counts, representative answer and latency checks, account-access confirmation and spend monitoring. A spreadsheet using AWS's Bedrock rates can estimate the same workload. AWS Budgets provides spending alerts; it does not make this app's filter an enforced account spending limit. The app adds a quick shortlist across published pricing configurations and volume scenarios, without replacing logs, evaluation or billing controls.

The original case cites [AWS invocation logging](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html), [FinOps token-based cost tracking](https://www.finops.org/wg/how-to-build-a-generative-ai-cost-and-usage-tracker/), [Bedrock pricing](https://aws.amazon.com/bedrock/pricing/), [AWS budget alerts](https://docs.aws.amazon.com/cost-management/latest/userguide/bcm-lite-use-budget.html), [model evaluation](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html), [model access](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html) and [Bedrock quotas](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html). On December 3, 2026, AWS's [Voxtral Mini 3B 2507 model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-voxtral-mini-3b-2507.html) described the model as speech-to-text focused and marked it Legacy, with end of life on March 30, 2027. The price-file usage type identifies the priced model as `mistral.voxtral-mini-3b-2507`. AWS's [lifecycle guidance](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) says new customers cannot use Legacy models; existing customers may lose access after inactivity.

## 3. The app in use

Use the live address in the root README. Select `us-east-1`, 1,000 input tokens/request, 1,000 output tokens/request, a maximum monthly budget of $5, and Sensitivity volumes `10000, 25000, 50000, 100000` (no thousands separators).

At 10,000 requests/month, the merged local snapshot has 33 eligible configurations; verify this count on the final live app. Voxtral Mini 1.0 costs $0.80/month and Gemma 3 4B costs $1.20/month. At 50,000 requests/month, only two configurations remain, both Voxtral Mini 1.0 at $4.00/month. They have different tier contexts, and represent one model label, not two different models.

![Figure 1. Live pilot inputs and results: 10,000 monthly requests and a $5 budget.](../screenshots/final/sophie-pilot.png)

![Figure 2. Live rollout inputs and results: 50,000 monthly requests, two configurations, one model label, $4.00/month.](../screenshots/final/sophie-rollout.png)

Sensitivity retains the base-case configurations at each scenario volume instead of applying the budget again to erase over-budget results. Voxtral reaches $8.00 at 100,000 requests. The $5 reference line and over-budget indicators identify the crossing; the numeric scenario table exposes the exact amounts.

![Figure 3. Live Sensitivity scenarios with the $5 reference line and the $8.00 over-budget result.](../screenshots/final/sophie-sensitivity.png)

## 4. Reading the result for her decision

**What does it measure?** Standard, uncached token charges at the snapshot's published rates for each paired pricing configuration. The $5 filter applies to the base-case estimate. It does not predict actual traffic or the full AWS bill, including other services, discounts, credits and taxes. A result below $5 establishes neither help-desk answer quality nor latency.

**Arithmetic cross-check.** Voxtral's displayed input and output rates are each $0.04 per million tokens. With 1,000 tokens of each per request, `(1000 * 0.04 + 1000 * 0.04) / 1000000 = 0.00008` USD/request. Therefore 10,000, 50,000 and 100,000 requests cost $0.80, $4.00 and $8.00. The $5 threshold is `5 / 0.00008 = 62500` requests, at these fixed assumptions. At 50,000 requests, $1.00 headroom buys 12,500 further requests at that rate. This arithmetic checks the displayed rates, not the completeness or current validity of AWS's catalog; the original-data audit belongs in validation part 3.

**Who is included?** Each row is a pricing configuration with a complete input/output pair, not a unique model or a customer. The app limits the comparison to supported standard, uncached, non-batch, non-provisioned contexts. The local count drops from 33 configurations at 10,000 requests to two at 50,000; verify both on the final live app. Both remaining rows are Voxtral Mini 1.0. Listing a price does not establish account access, current lifecycle status, capacity or quotas.

**What else matters?** Actual request/token volumes, answer usefulness, latency, model lifecycle, account access, quotas, and the dated snapshot can change the choice. A production decision needs those checks outside the price file. No new usage or answer-quality experiment was conducted for this case.

**What could mislead her?** Two eligible rows are not two affordable models. The $8.00 Sensitivity point at 100,000 requests exceeds the budget even though the $4.00 base case is below it. Neither the budget filter nor the reference line enforces an AWS account spending limit.

## 5. Verdict and change request

The verdict to **postpone unconditional approval stands**, and Voxtral's Legacy status makes the access check urgent. If Sophie is a new customer or her account cannot invoke the model, the two $4 rows provide no usable candidate under the stated assumptions. She should check access and evaluate an available alternative rather than approve Voxtral on price alone. Before a bounded rollout, verify observed usage, help-desk answer quality and latency, quotas and current prices, and arrange billing alerts.

**CR-12: mark the budget threshold in volume Sensitivity.** Show the entered budget as a reference line and mark points above it while keeping projected costs visible. This is distinct from CR-01 (model-label counts), CR-03 (maximum affordable requests) and CR-09 (numeric scenario results). The earlier case's CR-10 label was incorrect: CR-10 in the shared log is an unrelated withdrawn processing-location request. CR-12 is the matching entry in `change-requests.md`; the budget line and markers already exist in the reconciled app.
