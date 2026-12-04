# Elena: which Bedrock model should she evaluate first?

**Decision.** Use the price shortlist to select candidates for a controlled customer-support summary evaluation. At the stated workload, Voxtral Mini 1.0 costs $0.08/month and Gemma 3 4B costs $0.12/month: a $0.04 difference. That small price gap does not establish which model produces useful summaries or which one Elena's account can invoke. Verify lifecycle/access and task quality before selecting a model for use.

## 1. The person and the decision

Elena is a fictional AI product manager at a small online retailer. She is choosing which model to evaluate for written customer-support summaries in `us-east-1`. Her pilot assumes 1,000 requests/month with 1,000 input and 1,000 output tokens/request. These are scenario assumptions, not measured usage. A cost-only choice could send her toward an unsuitable or inaccessible model; the immediate decision is an evaluation shortlist, not a production purchase.

## 2. Situation and alternatives

Elena needs written input/output compatibility, useful and accurate summaries, acceptable latency, account access and manageable costs. She can calculate the workload from [AWS's Bedrock price table](https://aws.amazon.com/bedrock/pricing/), consult her cloud engineer and run a representative task evaluation. The app makes it quicker to compare a defined workload across supported pricing contexts; it does not replace the evaluation or AWS access documentation.

The AWS price record's usage type identifies Voxtral as `mistral.voxtral-mini-3b-2507`. On December 3, 2026, AWS's [model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-voxtral-mini-3b-2507.html) identified this speech-to-text focused model as **Legacy**, with end of life on March 30, 2027. AWS's [lifecycle guidance](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) says new customers cannot use Legacy models and existing customers may lose access after inactivity. Its speech-to-text focus is not evidence of quality on Elena's support summaries. The [Gemma 3 4B IT card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-google-gemma-3-4b-it.html) describes a possible alternative, but its identity and access still require confirmation. No answer-quality, latency or account-invocation experiment was supplied.

## 3. Final live app evidence

Use the README's live link. Select `us-east-1`, 1,000 input tokens/request, 1,000 output tokens/request, 1,000 requests/month and no budget. The default volume scenarios are 500, 1,000 and 2,000 requests/month.

![Figure 1. Elena's live inputs, counts, and cheapest rows at the stated workload.](../screenshots/final/elena-compare.png)

The merged local snapshot returns 170 eligible configurations and 115 distinct model labels; these counts must be verified on the final live deployment. Voxtral's two configurations each cost $0.08/month at input/output rates of $0.04/$0.04 per million tokens. Gemma 3 4B's two pricing contexts each cost $0.12/month at $0.04/$0.08 per million. Rows with repeated names preserve separate pricing contexts; they are not evidence of additional distinct models.

![Figure 2. Final live Sensitivity with identifiable series and the active-volume marker.](../screenshots/final/elena-sensitivity.png)

The final app adds tier/source/scope context to series labels and supports pinning up to ten candidates from the full filtered shortlist. This implements CR-05 and part of CR-07; the default remains the lowest-cost ten configurations. At 2,000 monthly requests, the same Voxtral assumptions cost $0.16/month.

## 4. Reading the result

**Measure and arithmetic.** These are standard, uncached token-list-price estimates, not observed bills. One million input tokens at $0.04 plus one million output tokens at $0.04 gives Voxtral's $0.08/month. Gemma's input/output rates give $0.12/month; the difference is $0.04. The result measures a price consequence of assumed usage, not summary usefulness or latency.

**Units and coverage.** One row pairs a supported input and output price under one source/version/model/provider/region/pricing context. The count is not a census of unique available models. Incomplete, ambiguous and unsupported rate patterns are excluded. The snapshot's source publication dates are October 12 and 16, 2026; the catalog is dated. A literal distinct-label count is not a verified canonical-model count. The independent check's scope and omissions are described in validation part 3.

**Decision limits.** There are two Voxtral configurations at the same price and two Gemma contexts at the same price; the repeated contexts do not strengthen a quality claim. These are exact listed prices at one dated snapshot, not a statistical sample of model performance. Actual token counts, discounts, credits, taxes, other services, lifecycle/access, summary factuality and latency remain separate checks.

## 5. Next action and requests

The original recommendation to test Voxtral first **does not stand unconditionally**: if Elena is a new customer or her account lacks access, she cannot use that Legacy model for the pilot. First check account access; if unavailable, evaluate an accessible text-compatible alternative. Even if access remains, compare at least one alternative on representative conversations and check latency, usage and quality before choosing. A $0.04 scenario saving alone is insufficient to settle the decision.

CR-05 requests user-selected Sensitivity candidates and is implemented through pinning. CR-07 requests identifiable pricing contexts; series labels include tier/source/scope and retain short configuration IDs. A dedicated cross-view detail action is a separate remaining enhancement. CR-06 (custom volume inputs) was declined because the input already existed. The shared `change-requests.md` preserves the evidence and current implementation details.
