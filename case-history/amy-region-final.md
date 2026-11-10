# Amy: confirm processing location before choosing a Bedrock region

**To Amy — Decision memo**

Require confirmation that a configuration keeps document processing within the EU before choosing it. Then use the team app to compare token costs among configurations that meet your company requirement. Its cost ranking and “unspecified” serving-scope label do not establish processing location.

## 1. The person and the decision

Amy is a European product manager deciding which AWS region to use for an internal document assistant built with Amazon Bedrock. Her company requires its documents to stay within the EU. A choice that sends documents outside that boundary would fail this requirement, regardless of price.

## 2. Real situation and alternatives

Amy is comparing Ireland (`eu-west-1`) and Frankfurt (`eu-central-1`). Amazon Web Services’ [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html) directory identifies their locations as Ireland and Germany. Its guidance says: “For example, select a Region that has the AWS services and features that you need.”

The processing configuration also matters. AWS’s [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) distinguishes processing in one region, within a defined geography, and worldwide. Its supporting sentence is: “In-Region: Your requests never leave the AWS Region you specify.” Geographic inference stays within its defined geography; global inference allows worldwide routing. Amy must confirm which option applies to her chosen deployment. The company requirement here is an assumption of this case, not a general claim about European law.

Her alternatives are those AWS documents for region and processing information, and the official [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) page for manually looking up rates and calculating costs. AWS states: “Pricing is dependent on the modality, provider, and model.” The app makes workload cost comparisons convenient; the official documentation supplies information needed to investigate processing boundaries. All three sources are published by Amazon Web Services and are free to open.

## 3. The app in use

**Live app:** [AWS Bedrock Model Cost Comparison](https://t10-live-app-mv3yigjtbnysyuefumang9.streamlit.app/).

**Exploratory settings:** Ireland and Frankfurt; 1,000 input tokens and 1,000 output tokens per request; 1,000 requests/month; no budget limit; Compare page 1. Sensitivity volumes remain 500, 1,000 and 2,000 requests/month. These are illustrative test assumptions, not a measured workload for Amy.

![Live-app region and workload settings; original screenshot cropped for readability](screenshots/amy-settings-detail.png)

The live app returns **214 eligible configurations**. The first displayed configuration is Mistral Voxtral Mini 1.0 in Frankfurt. Its USD/1,000 requests is **$0.096**, while monthly USD rounds to **$0.10**. The visible rows show **“unspecified”** serving scope. The table is sorted by exact monthly cost, then configuration ID.

![First live-app rows showing model, region and unspecified serving scope; crop of the original screenshot](screenshots/amy-scope-detail.png)

![Corresponding prices for the same first rows; crop of the original screenshot](screenshots/amy-cost-detail.png)

These crops retain the original screenshot content. The complete evidence is preserved in `screenshots/amy-settings.png` and `screenshots/amy-results.png`. The captures show the settings and the first visible rows, not an audit of the entire result set.

## 4. Reading the result for Amy’s decision

**What the number measures.** The estimate helps Amy compare token costs after she confirms which configurations meet her requirement. In `src/filter.py`, `cost()` combines input and output token totals with their prices, and `evaluate()` multiplies tokens per request by monthly requests. This estimates costs for the entered workload; it does not verify processing location or establish the actual workload of her assistant. The app’s warning also excludes discounts, credits, taxes, quality and latency. This is not a complete operating-cost estimate.

**Which rows belong.** Each underlying price row is a published token rate. Each displayed row pairs input and output rates for a configuration with matching model, region, source, offer version and pricing context. The 214 counts configurations, not distinct models or EU-approved options. `PAIR_KEY` and `configurations()` in `src/filter.py` show the pairing. The comparison excludes incompatible pricing contexts and ambiguous or incomplete rate pairs; it keeps eligible standard, uncached input/output pricing in the selected regions. `normalize()` in `src/data.py` also prevents incompatible source rates from becoming comparison-eligible. This comparison covers Bedrock, not other cloud providers.

**What outside the data matters.** Amy’s company requirement is decisive. She requires confirmation of processing location before choosing. AWS’s documented inference boundaries provide evidence to investigate, but the actual settings for these displayed configurations have not been verified.

**The misleading reading.** Amy could mistake a low-cost row in an EU region for confirmation that documents stay in the EU. “Unspecified” leaves that question unanswered. It does not prove that documents leave the EU either. A low price cannot make an outside-EU configuration acceptable under her company requirement.

## 5. Verdict and requested change

The app helps Amy compare token costs alongside AWS’s official documentation and confirmation of her deployment settings. It is insufficient on its own for approving a region under her company requirement. Compared with manually looking up and calculating prices, its benefit is the shared-workload comparison. Amy should confirm acceptable processing locations first, then use the app to compare costs; she should not treat its ranking as confirmation of processing location or model suitability.

**CR-10 — AWS Bedrock Model Cost Comparison: warn when processing location is unverified.** Beside configurations whose serving scope is “unspecified,” show:

> Processing location unverified. Check the model’s AWS inference configuration before relying on it for a data-location requirement.

Link the warning to AWS’s [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html). Keep these configurations visible for cost comparisons and do not label unknown locations as verified. The screenshot’s “unspecified” rows are the evidence for this request.

The warning would also help other users with data-location requirements. Keeping rows visible preserves comparisons for users who can accept or independently verify them; the request does not change prices or rankings. CR-10 is recorded in `change-requests.md` and remains open. It has not been implemented.
