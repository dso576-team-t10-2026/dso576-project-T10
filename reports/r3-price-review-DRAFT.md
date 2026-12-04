# R3.3 price coverage review — working draft

This is a partial review of dataset revision `fe19f087a57a6d4ece73eca109d3af0941cc3d3ee4b1f46fee22635faff6cbd1`, currently documented in the team's live screenshots and validation PDF. It is not an exhaustive count of all valid omissions. Do not use it as a completed R3.3 response.

Run `uv run python scripts/verify_original_rows.py`, `uv run python -m scripts.inventory_remaining_prices`, then `uv run python -m scripts.summarize_price_review`. The first verifies the preserved raw fields against the original publisher files. The inventory identifies unrepresented candidate price rows under documented filters; the summary classifies identifiable subsets and writes `reports/price-review-groups.csv` for record-level review. A source rate row is one price dimension, not one model or configuration.

Of the 399 candidate rate rows:

| Review group | Source rate rows | Current interpretation |
|---|---:|---|
| Long-context text rates | 150 | 106 for Claude Haiku 5.5 and 44 for OpenAI GPT-6 Astra; both labels also have other prices in the app. These prices are not applied by the current comparison. |
| Titan text rates with blank Model field | 44 | Exact publisher usage types identify TitanTextG1-Express (24 rows), TitanTextG1-Lite (18), and TitanText-Premier (2). Input and output rows form 22 region/model pairs by usage identifier. These identifiers are not currently shown as models in the app; verify model and pricing context before treating them as final decisions. |
| Titan embedding inputs | 39 | Input-only embedding price rows; the current app compares paired text-generation input and output rates. |
| Cohere embedding inputs | 50 | Input-only embedding offerings; not complete text-generation input/output pairs in these records. |
| TwelveLabs Pegasus output rates | 77 | The corresponding source inputs are priced in video seconds, outside the app's paired text-token workload. |
| Region-labelled text rates | 18 | Nine input/output pairs for three already-listed Claude model labels across three regions; price labels include the region and the current parser excludes them. |
| Latency-optimized rates | 6 | Three input/output pairs; decide whether this pricing context belongs in the stated scope and explain it. |
| Unpaired Amazon input rates | 13 | No standard on-demand output token rate was found under the same source model and region. One Nova Lite example has batch output only; one Nova Pro example has flex/priority outputs only. These input prices are not displayed; check publisher records for alternative aliases before concluding that no standard output exists. |
| Mixed-label Claude rates | 2 | One Claude 3.5 Sonnet pair in us-gov-west-1 uses `InputTokenCount` and `Million Response Tokens`; source prices are $3.60 and $18.00 per million. Verify model identity and context before pairing. |

These are disjoint review buckets for the candidate set, not a final valid-omission total. The candidate groups do not resolve whether every record is valid, in scope, or pairable. The candidate filters also do not guarantee that other label patterns, price units, or missing descriptors have been found. The professor's R3.3 requires a complete count of valid standard uncached prices that the app does not read, distinguishing models absent altogether from prices for models that do appear. The app's on-screen warning describes omitted long-context pricing; a complete report or code fix is still required.

A separate local change recovers the 44 Titan text rows in 22 configurations. It is held on branch `integration/r1-r3` at commit `77fa778`, not deployed or merged into the team branch, because applying it changes the default counts and would make the team's nine final live screenshots and rebuilt PDFs inaccurate. If adopted, compare the new app with the code, recapture affected evidence, rebuild the case and validation PDFs, and update the response letter. Coordinate that refresh before treating R1 as complete for the changed app.
