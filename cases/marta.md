# Marta: where should her approved model run?

**Recommendation.** Take Frankfurt forward for a direct-endpoint deployment check. At the stated workload, Frankfurt and Ireland each cost $0.24/month for the selected Ministral 3B 3.0 pricing configuration. Frankfurt is where Marta's existing claims pipeline runs in this scenario. The price-region field alone does not establish processing location: confirm current direct in-Region support, account access and quotas before rollout.

## 1. The person and decision

Marta is a fictional cloud platform engineer at a European insurance software company. Her team has approved Mistral Ministral 3B 3.0 for extracting fields from claim text. She must choose Frankfurt or Ireland; company policy requires inference to stay in the chosen AWS Region. Reading a routing price as proof of execution location could violate that policy.

## 2. Situation and alternatives

Marta can consult the [Ministral 3B model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-ministral-3b.html), calculate costs from [Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) and check her deployment account. The [cross-Region inference guide](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) explains why a source/price region and a processing region need not be the same. The original case found direct in-Region support for `mistral.ministral-3-3b-instruct` in both regions; this price comparison is not an actual endpoint invocation or a new account-availability check.

## 3. Final live app evidence

Open the README's live address. Select `eu-central-1` and `eu-west-1`, 1,000 input tokens/request, 1,000 output tokens/request, 1,000 requests/month and no budget. These are scenario assumptions. The app returns 225 eligible configurations across both regions.

![Figure 1. Marta's live region and workload selections and the 225-configuration result.](../screenshots/final/marta-settings.png)

The selected Amazon-billed standard Ministral rows have $0.12 input and $0.12 output per million tokens in both regions, with serving scope `unspecified`. Ireland also has a separate explicit on-demand context at the same rates.

![Figure 2. The live Ministral configurations, region labels, exact rates and monthly totals.](../screenshots/final/marta-results.png)

## 4. Reading the result

One million input tokens plus one million output tokens yield $0.12 + $0.12 = $0.24/month in each region. The comparison concerns standard, uncached token list prices, excluding discounts, credits, taxes, other workload charges and unsupported/incomplete pricing pairs. One row is a paired pricing configuration, not a distinct model or a set of customer outcomes.

The two regions tie on exact listed prices for this configuration at this dated snapshot. No sample-size inference is needed to compare these two prices, but neither record measures processing location or endpoint capacity. The eligible count spans many other model and pricing contexts and is not evidence of 225 suitable choices for Marta.

**What could mislead her?** `Unspecified` does not mean processing stays in the displayed Region. AWS routing documentation and the exact endpoint configuration must establish that separately. A matching list price does not prove access, capacity or an actual invoice.

## 5. Next action

Price does not separate the options. Marta should test the direct Frankfurt endpoint alongside her Frankfurt claims pipeline, provided current documentation and her account verify in-Region processing and sufficient quotas. If that fails, she must re-evaluate the deployment choice instead of relying on the price label. The app saves manual rate calculation; AWS's deployment documentation serves the location decision better.

The original case requested a warning separating price region from verified processing scope. Keep the prices visible while making an unknown processing location explicit. This interpretation remains a condition on the deployment decision, not a location guarantee supplied by the cost app.
