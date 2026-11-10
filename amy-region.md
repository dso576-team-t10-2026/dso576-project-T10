# Case: Amy chooses a region for an internal document assistant

> **Individual. Hand in one PDF file**, not this Markdown file: one case for **your team's
> app**, one specific person using it for one real decision, with screenshots of your team's
> **live app**. Upload the PDF to **Brightspace → Hand In Work** before Quiz 11. Your team also
> puts it in Section 2 (*Cases*) of its MVP `validation.pdf`, graded by MVP criteria 6 and 7 in
> `mvp.md` (in your section's repo). Full instructions: Module 11 handout, 11.7 and *What to hand in*. The four
> questions are in 11.1, and how to make the PDF is in 11.4.
>
> **Where to write.** Copy this file into your team's private repo, in any folder your team
> chooses, and rename it for your person, such as `ana-orders.md`. Save screenshots in a folder
> `screenshots/` next to it. Push as you go, so teammates can see your case.
>
> **In class, for Mei,** use `mei-case.md` in your section's repo instead: it is set up for
> copying in your `/class` answers.
>
> **Claim your person first.** Agree as a team who takes which person and decision, or fill in
> part 1, push this file and tell your teammates: the earlier claim keeps it. A case for the same
> person and decision as a teammate's earlier claim does not count. Together, the team's cases
> should cover your main kinds of users and at least one difficult case.
>
> Five parts: **1** the person and the decision; **2** their real situation and their
> alternatives, from at least two sources; **3** the app in use, with live-app screenshots; **4**
> reading the result for their decision; **5** the verdict: prove the app is as good as it gets
> for this person, or break it with a change request. Codex can find sources, take screenshots
> and make the PDF. What the result means for this person, and the verdict, are yours.

<!--
  How to fill it in:
  - All five parts are required. Replace every placeholder that says "Write" or "Paste",
    including the title. Keep the headings. The boxed lines,
    which start with >, may stay in the PDF; these comments do not show in it.
  - Show what you did and what you saw, not only a conclusion: the selections, the numbers on
    the screen, the source and what it says, the check you ran and its result.
  - Make the PDF as in handout 11.4, with the Markdown Preview Enhanced extension installed in
    VS Code: right-click in the file, "Markdown Preview Enhanced: Open Preview to the Side",
    then right-click in the preview, "Export -> Chrome (Puppeteer) -> PDF". Name it for your
    person, such as case-ana-orders.pdf. Open it and check that every screenshot is readable.
    If the export fails, ask Codex to fix it.
-->

## 1. The person and the decision

> **Enough:** a specific person and one decision your app is for, so that a reader who has never
> seen your project can picture it.

<!-- Who they are, with a name you make up and their job or situation; the decision; when it comes up;
     and what they lose if they decide badly. "A store manager" is too general; "Ana, who
     manages a grocery store and decides each Thursday how much fresh produce to order for the
     next week" is a person. A difficult case is welcome: a user the app serves badly, or one at
     the edge of what it is for. Two to four sentences. -->

Amy is a European product manager deciding which AWS region to use for an internal document assistant built with Amazon Bedrock. Her company requires its documents to stay within the EU.

## 2. Their real situation and alternatives

> **Enough:** how this kind of person makes this decision today, what they are trying to
> achieve and what matters to them, and the alternatives they have to your app, from at least
> two sources you read.

<!-- Sources you can open free online: an official rule or government page, job postings, a news
     or trade article, the alternatives' own websites, or a forum where people in that role
     discuss the decision. Say which source each claim comes from.
     Say what matters to this decision that your app's data do not contain, such as a rule, a
     cost, the person's own circumstances or a recent change. Then name their alternatives: other tools or
     websites, other public data, people they can ask, or how they decide now. Part 5 compares
     your app with these. One or two paragraphs. -->

Amy needs to compare possible regions for a Bedrock document assistant while meeting her company’s requirement that documents remain within the EU. This requirement is part of Amy’s case, not a claim about a rule applying to every European business. AWS’s [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html) directory identifies Frankfurt (`eu-central-1`) as Germany and `eu-west-1` as Ireland. Its [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) documentation distinguishes in-Region processing, geographic processing within a defined area, and global processing. The configuration’s processing boundary therefore matters alongside its listed region.

Amy’s alternatives are to consult those AWS documents for locations, model availability and inference options, and to calculate costs from the official [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/) page. These are freely accessible sources. The team app brings token rates and workload calculations into a comparison table; it does not replace confirmation of the actual model and inference configuration. Amy would require that confirmation before choosing, and then use the cost comparison to compare configurations that meet her requirement.

**Sources:**

- **Amazon Web Services — [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html).** Its region table identifies `eu-central-1` as Frankfurt, Germany, and `eu-west-1` as Ireland. Supporting sentence: “For example, select a Region that has the AWS services and features that you need.” This is a source for checking region locations and service availability.
- **Amazon Web Services — [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html).** The “Inference options at a glance” table distinguishes processing within one region, within a defined geography, and worldwide. Supporting sentence: “In-Region: Your requests never leave the AWS Region you specify.” The geographic option describes processing within the chosen geography, while the global option permits worldwide routing. This documentation is an alternative source of processing-location information; it does not establish the deployment settings of a row marked “unspecified” in our app.

- **Amazon Web Services — [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/).** Supporting sentence: “Pricing is dependent on the modality, provider, and model.” This is an alternative source for looking up published prices and calculating a workload estimate. The page also lists pricing for Bedrock features beyond model inference.

## 3. The app in use

> **Enough:** your team's live link, what the person selects, at least one screenshot **of the
> live app** with the selections visible, and what they see, in your own words.

<!-- Take every screenshot from the live app at its public link, not from the app running on
     your laptop. (Mei's case in class is the exception: its screenshots are of the H-1B
     explorer on your laptop.) One block per screen,
     in the order the person would use them. Insert each screenshot with
     ![what it shows](screenshots/file-name.png). If a selection does not show in the
     screenshot, write it in the line above the image. If a table is cut off, enlarge the window
     or take a second screenshot of the rest. -->

**Live link:** https://t10-live-app-mv3yigjtbnysyuefumang9.streamlit.app/

**What they select:** For an exploratory test: Ireland (`eu-west-1`) and Frankfurt (`eu-central-1`); 1,000 input tokens and 1,000 output tokens per request; 1,000 requests per month; no budget limit; sensitivity scenarios of 500, 1,000 and 2,000 requests per month; Compare page 1. These are test assumptions, not an established workload for Amy.

<!-- Replace this image line with your own screenshot, one line per screenshot. -->
![Exploratory test settings for Ireland and Frankfurt](screenshots/amy-settings.png)

![Live Compare results for the exploratory test](screenshots/amy-results.png)

**What they see:** The live app shows 214 eligible configurations. The first listed configuration is Mistral Voxtral Mini 1.0 in `eu-central-1`, with USD/1,000 requests of $0.096 and displayed monthly USD of $0.10. Its serving scope is “unspecified.” The visible rows also show “unspecified” serving scope. The table caption says it is sorted by exact monthly cost, then configuration ID.

## 4. Reading the result for their decision

> **Enough:** an answer to each question below, each backed by evidence: a number from the
> data, a rule, a source, or a check you ran.

<!-- Handout 11.1 gives the questions. Questions 1-3 are answered here; question 4 (better off
     than with the alternatives, and what not to use the app for) is part 5. The fourth prompt
     below asks how the person could misread the result, which part 5 then rules out. Handout 11.5 lists nine kinds of number that answer a
     different question: 1 one row per what, 2 which rows belong, 3 the real thing or a stand-in,
     4 a total or a rate, 5 which dates belong, 6 share of whom, 7 same mix, 8 were the groups
     alike before, 9 could it be luck. If a number the person relies on is one of these, name
     the kind, show the evidence, such as the line of code or a count from the data, and say
     what the right number is. For a rate from a small group (kind 9), say how many rows
     stand behind it. Then check whether it holds: compare it with the overall rate, or split
     the data by year. Or say that there are too few rows to tell. Codex can find the code
     behind a number and compute another
     version in a file you run; paste its code and output in the box. -->

**Does the number measure what this person cares about?** The cost comparison would help Amy after she confirms which configurations meet her company’s EU requirement. It estimates token costs for the entered workload. In `src/filter.py`, `cost()` combines input and output token totals with their respective prices, and `evaluate()` multiplies tokens per request by monthly requests. This calculation does not verify processing location. The test workload has not yet been established as Amy’s actual expected usage.

**Who is in the rows, and who is not?** Each underlying price row is a published token rate; each displayed comparison row pairs an input rate and an output rate for a configuration with matching model, region, source, offer version, and pricing context. It is not a person, a customer, or a distinct model alone. The displayed 214 is a configuration count, not a count of EU-approved choices. Evidence: `src/filter.py`, `PAIR_KEY`, `configurations()` and `evaluate()`. The comparison keeps eligible standard, uncached input/output rates in the selected regions, with supported tier and feature labels. It excludes ambiguous or incomplete pairs and other pricing modes. Preparation in `src/data.py`, `normalize()`, also excludes incompatible rates, including non-USD, ranged, and commitment pricing, from comparison eligibility. The app does not compare other cloud providers, and its warning excludes discounts, credits, taxes, quality and latency.

**What outside the data matters to this decision?** Amy’s company requires its documents to stay within the EU. She would require confirmation of the processing location before choosing a configuration. This is a company requirement in this case, not a claim that every European company has the same requirement. AWS’s [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) explains the different processing boundaries. The visible live-app rows in the screenshot have “unspecified” serving scope; their actual processing locations have not been verified.

**What could they wrongly conclude from it?** Amy could treat a low-cost result in an EU region as sufficient confirmation that her documents will remain within the EU. But the displayed cost calculation does not establish the processing boundary, and the visible serving-scope values are “unspecified.” That is missing confirmation, not proof that these configurations process documents outside the EU. Amy would require confirmation before choosing; price alone would not make a configuration outside the EU acceptable to her.

**Evidence checked:** The student’s live-app screenshots, the AWS sources linked above, and the local app’s `src/filter.py` and `src/data.py` were inspected. No complete configuration audit, workload measurement or live processing-location test was performed.

## 5. The verdict: prove or break

> **Enough:** whether this person is better off with the app than with the alternatives in
> part 2, the app's place among them, and what they must not use it for. Then **either**
> compelling evidence that, for this person, the app is as good as it gets with the data
> available, **or** a change request that makes it better for this case without being made
> only for this case or making other users' answers worse.

<!-- Saying plainly that the app should not be used for some decision is a finding, and counts in
     your favor. So is showing that it holds up: say what you checked and why nothing better is
     possible with the data. A change request can be a new number or view, a label, a warning,
     or removing something misleading; say whom else it affects, such as your teammates' cases
     and the app's other users, and why it does not hurt them. Paste it as it appears in
     change-requests.md, or delete the box if you prove the app. -->

Amy would require confirmation of processing location before choosing. Once she confirms which configurations meet her company’s EU requirement, the app’s cost comparison would help her compare them.

Compared with manually looking up AWS prices and calculating each estimate, the app provides a shared workload comparison. Amy should use it alongside AWS’s processing-location documentation and confirmation of her deployment settings. She must not use the cost ranking alone to approve a region or infer compliance with her company requirement. The exploratory token and request settings are not yet a measured forecast for her assistant.

Amy’s case breaks the app as a self-sufficient basis for her region decision, while retaining its value for comparing token costs. The requested warning below would also help other users with data-location requirements. Keeping the configurations visible preserves cost comparisons for users who can accept those configurations or who have independently verified them. The request changes the explanation, not the price calculation or ranking. It remains open; no warning has been implemented.

```markdown
### CR-10: Warn when processing location is unverified in the Bedrock cost comparison

- **From:** Tianna (Amy case), 2026-11-09
- **Part:** AWS Bedrock Model Cost Comparison — Compare table, Serving scope
- **Evidence:** In the live app, selecting `eu-west-1` and `eu-central-1`, with 1,000 input tokens and 1,000 output tokens per request, 1,000 requests/month and no budget, returned 214 eligible configurations. The visible rows show “unspecified” serving scope. Amy’s company requires documents to stay within the EU, and she requires confirmation of processing location before choosing. Evidence is saved in `screenshots/amy-settings.png` and `screenshots/amy-results.png`.
- **Change:** Show a warning beside configurations whose serving scope is “unspecified”: “Processing location unverified. Check the model’s AWS inference configuration before relying on it for a data-location requirement.” Link to AWS’s [Regional availability by models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html). Keep these configurations visible for cost comparisons. Do not label an unknown processing location as verified.
- **Priority:** medium
- **Status:** open
```
