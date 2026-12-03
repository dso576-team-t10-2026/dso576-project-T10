# Amy: should the document assistant give shorter answers?

**Decision.** Test a concise answer format before imposing a shorter response limit. For the fixed Gemma 3 4B configuration and illustrative workload below, reducing assumed generated output from 1,000 to 250 tokens/request reduces estimated monthly token cost from $0.1400 to $0.0725: $0.0675 saved, or 48.21%. This small absolute saving does not establish whether shorter answers remain useful or whether a lower response limit produces that average usage.

## 1. The person and decision

Amy is a fictional product manager preparing an internal document assistant. She must choose whether to keep detailed answers or test a concise format. Model, region, input size and request volume stay fixed. Short answers may omit information employees need; long answers increase output-token charges.

Use the app's Amazon-billed standard Gemma 3 4B configuration in Ireland (`eu-west-1`). This is a fixed pricing example, not model approval or evidence of an existing production deployment. Assume 1,000 input tokens/request, 1,000 requests/month and no budget. The generated output scenarios are 1,000, 500 and 250 tokens/request.

## 2. Situation and alternatives

AWS's [InferenceConfiguration reference](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html) defines `maxTokens` as an upper limit; it is not a measurement of average generated tokens. Amy can use permitted [model invocation logs](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html) and evaluate representative answers to establish usage and usefulness. No logs or answer evaluations were supplied.

A spreadsheet using [Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) can compute the same scenario. The app helps compare the fixed configuration and exact component costs together, without replacing token measurement or answer review. Prices depend on model and pricing context.

## 3. Final live app evidence

Open the README's live address, select Ireland (`eu-west-1`) and enter the fixed assumptions above. The selected standard Gemma configuration uses $0.05 input and $0.09 output per million tokens. The baseline costs $0.14/month; other tier contexts are separate configurations, not additional independent models.

![Figure 1. Amy's final live baseline inputs and the selected Gemma pricing context.](../screenshots/final/amy-baseline.png)

In Sensitivity, expand Compare answer lengths, enable output-token scenarios, choose that same Gemma configuration, and enter `250, 500, 1000`. Hold input size and monthly requests at 1,000. Read every result from the live table:

- 1,000 output tokens/request: input $0.0500, output $0.0900, total $0.1400; baseline.
- 500 output tokens/request: input $0.0500, output $0.0450, total $0.0950; saving $0.0450 or 32.14%.
- 250 output tokens/request: input $0.0500, output $0.0225, total $0.0725; saving $0.0675 or 48.21%.

![Figure 2. Final live fixed-configuration answer-length comparison with exact totals and savings.](../screenshots/final/amy-output-scenarios.png)

## 4. Reading the result

The monthly formula is requests multiplied by the sum of input tokens times input rate and output tokens times output rate, divided by one million. Input cost remains $0.05/month, so reducing output by 75% does not reduce total cost by 75%. The total saving is 48.21% for this particular token mix. `check_amy_cost.py` cross-checks these arithmetic values; validation part 3 describes the independent-data check separately.

Each compared scenario uses the same exact price configuration, not different models or regions. These are exact list-price calculations for one dated snapshot, not a sample of answer-quality outcomes. Standard, uncached scope excludes batch, provisioned, cached and unsupported pricing contexts. It also excludes quality, latency, discounts, credits, taxes and the rest of the assistant's bill.

Generated length is assumed. Changed prompts, retries, follow-up questions and a different input/output mix can change the saving. A lower `maxTokens` ceiling is not proof of lower average usage or useful concise answers. Current account/model availability must be checked before using this configuration.

## 5. Next action and request

Evaluate representative concise answers before changing the default format or imposing a strict token ceiling. At this workload, $0.0675/month alone is insufficient reason to sacrifice useful information. Use the app for scenario pricing, then measure actual tokens and review whether employees can still complete their tasks.

CR-11 requests fixed-configuration output-token scenarios with exact input/output charges, totals and savings. The reconciled app implements this view, preserving request-volume analysis. This replaces the earlier case's screenshot-rate-only calculation: the final case's scenario values must be read directly from the deployed app.
