# Team T10 response to MVP feedback — DRAFT

**Not ready to submit.** This letter is a working record against the numbered professor feedback report. The team must resolve each outstanding point, confirm the final live app and documents, supply decisions for optional suggestions, and remove draft labels before producing `response-letter.pdf`. References below are to repository files unless a live location is stated. Local code is not evidence that a change is deployed.

## Required items

### R1. Deploy the final app and use it for the hand-in

**R1.1(a) — Done.** The README now links to https://dso576-t10-final.streamlit.app/, deployed from the organization repository main/app.py on Python 3.12. It opened without signing in in private Safari. The default inputs, Compare/Sensitivity screens, 170 configurations, 115 labels, Voxtral $0.08 and Gemma $0.12 agree with the submitted code/snapshot. See `reports/r1-r8-verification.md`, `reports/live-captures.json` and validation pages 5 and 19–20.

**R1.1(b) — Done.** All nine screenshots were replaced with captures from the final live app, with relevant inputs visible and decisive values read directly from the app. This includes Amy's live 500/250-output totals $0.0950/$0.0725. Validation cases: Elena pages 4–7, Marta 8–10, Sophie 11–15 and Amy 16–18. `reports/live-captures.json` records observed results, timestamps and hashes; the PDF build verifies them. All final pages were rendered and visually inspected.

**R1.2 — Done.** `.gitattributes` fixes the Windows line-ending hash failure and preserves original CSV bytes. README instructions cover prerequisites, fresh clone, locked install, startup and tests. [Run 47230964723](https://github.com/dso576-team-t10-2026/dso576-project-T10/actions/runs/47230964723) tested the final app code/snapshot at b3244fd on real Windows and macOS fresh clones: 99 tests passed on each, snapshot activation passed, health ok and root HTTP 200. Windows explicitly used core.autocrlf=true. Full logs: `reports/r1-fresh-clone-final-ci.txt`; regression: `tests/test_windows_checkout.py`. Later release changes concern documents/captures only.

### R2. Tell users which listed models they may not be able to start on

**R2.1 — Done for the checked deployment.** The warning above the Compare controls on [the live app](https://dso576-t10-final.streamlit.app/) says that a listed price does not guarantee access and that a model may be Legacy, past end of life, or unavailable to the account or selected region. It advises checking the current AWS model card and account access before choosing. The same text is in `app.py`. The warning was observed on the live app on December 3, 2026; `reports/r1-r8-verification.md` records the private-window public access check.

**R2.2(a) — Source and final case PDF updated.** Elena records the December 3, 2026 AWS model-card/lifecycle check, Legacy status and March 30, 2027 end of life. Her first-pilot recommendation is conditional on access and suitability. The lifecycle paragraph and verdict are in validation pages 4 and 7; the live case figures are pages 5–6.

**R2.2(b) — Final case PDF updated; video check outstanding.** Sophie records the dated AWS sources, speech-to-text focus and Legacy status (validation page 11). Her verdict on page 15 still postpones unconditional rollout and explains that unavailable Voxtral rows do not give her a usable choice. If the video uses this case, include the same qualification.

### R3. Admit the right rows, spell each maker one way, and say which prices are missing

**R3.1 — Code and tests updated; live check outstanding.** `src/data.py` recognizes the exact Input/Output Token Count aliases, and `src/filter.py` keeps the Count-labelled publisher family distinct. `tests/test_token_count_aliases.py`, `tests/test_final_feedback.py` and `scripts/validate_numbers.py` check the reported model-region examples. Verify the six examples on the final live app and identify where to see them.

**R3.2 — Code and test updated; live check outstanding.** `src/filter.py` displays Mistral/Mistral AI as Mistral AI and Kimi AI/Moonshot AI as Moonshot AI while retaining raw provider fields for pairing. `tests/test_final_feedback.py` checks these labels. Verify the final live table.

**R3.3 — Partly addressed; coverage review outstanding.** The draft admits Claude Sonnet 4.6 Regional CRIS prices in 18 regions, the identified Nova text pairs and other exact label variants. `scripts/inventory_remaining_prices.py` and `reports/remaining-price-candidates.csv` list 399 unrepresented candidate source rate rows; this is not an exhaustive or certified count of valid omissions. Of these, 150 are long-context rate rows: 106 for Claude Haiku 5.5 and 44 for OpenAI GPT-6 Astra, both also present at other prices. A partial review identifies another 44 text-price rows for three Titan identifiers with blank model fields; those are currently absent from the app. The candidate list also contains 89 embedding input rows, 77 video-model output rows, 18 region-labelled Claude rate rows, 6 latency-optimized rows, 13 unmatched Amazon input rows, and 2 mixed-label Claude rows requiring review. `reports/r3-price-review-DRAFT.md` and `reports/price-review-groups.csv` explain the groups; these are not a final valid-omission count. Review and classify them, fix valid omissions or report the exact remaining in-scope prices and model counts in the final validation, and verify the final live app. The local app warns that omitted long-context rates can make an estimate too low.

### R4. Compare the app with the tools users have

**R4.1 — Outstanding.** The final validation must compare at least one applicable tool named in the data overview with the app for the same case selection, including where the tool serves the user as well or better; alternatively give an evidenced reason none applies. Add the team’s actual comparison and final PDF page here.

### R5. Harden the app and test what matters most

**R5.1(a–c) — Code and local tests updated; final live check outstanding.** `app.py` and `src/filter.py` keep Compare visible for invalid sensitivity lists, identify blank items, reject ambiguous separators and state numeric limits. `tests/test_final_feedback.py` exercises reported examples. Check each part on the final live app and identify evidence here.

**R5.2(a–b) — Code and local tests updated; final live check outstanding.** `app.py` identifies a budget that excludes all configurations and offers recovery controls; it also prompts for a region when none is selected. `tests/test_empty_recovery.py` checks the interactions. Try both on the final live app and record where shown.

**R5.3 — Outstanding.** Tests now cover calculation values, distinct-price ordering and the region filter, but the final validation must show that a deliberate error in each of monthly cost, per-request cost, cheapest-first ordering and region filtering makes a test fail. Record the actual failure output after each controlled mutation, restore the code and rerun the full suite; identify the final PDF pages.

**R5.4(a–e) — Outstanding.** Complete the final validation hardening report for heavy everyday use, unusual selections, tiny groups, data problems and consistency. For each say what was tried, found and fixed, or explain an evidenced inherent limit. Do not claim a check that was not performed.

### R6. Check the main results from the publisher's original file

**R6.1 — Original-file check completed; final ZIP assembly check outstanding.** The original CSVs are committed in data/original. The command `uv run python scripts/verify_original_rows.py` verified file sizes, SHA-256 hashes, metadata and all 20,341 raw records; zero unmatched records. Actual output is in `reports/r1-r8-original-rows.txt`, summarized in validation page 20. The script imports no app code and establishes raw-record provenance, not classification completeness. The final ZIP owner must confirm these files and command remain included.

**R6.2(a–b) — Final live comparisons recorded.** The independent commands and side-by-side results for the opening view and every case are in validation pages 19–20. They agree with private-Safari observations, including Elena's $0.04 difference, Sophie's 33/2 counts and $0.80/$4/$8 projections, Marta's two $0.24 prices, and Amy's $0.0675/48.21% saving. Raw independent output: `reports/r1-r8-local-numbers.txt`; live figures and hashes: `reports/live-captures.json`. These checks do not certify the outstanding catalog-coverage review.

### R7. Record the video on the final live app

**R7.1(a–c) — Outstanding.** Record the new final demo. Show the README link in the browser address bar, enter the decision inputs on screen, and keep each discussed price readable while it is spoken. Include the actual video file in the ZIP as required, and record where each part is shown.

### R8. Correct these statements

**R8.1(a) — Done.** README has the tested final live URL and no unfinished deployment reminder. Private-Safari access succeeded; see `reports/r1-r8-verification.md`.

**R8.1(b) — Done.** Sophie now cites CR-12 for the budget line and markers, matching `change-requests.md`. CR-10 remains the separate withdrawn request. See validation page 15 / Sophie page 5.

**R8.1(c) — Done.** The outdated submission/sign-in note was removed from Sophie after the final public app opened without authentication in private Safari. See validation pages 11–15 and the deployment evidence record.

**R8.1(d) — Done.** The rebuilt Sophie PDF preserves literal dollar amounts and adjacent prose. The builder checks extracted monetary text; all five final Sophie pages were rendered and visually inspected. See validation pages 11–15, `cases/sophie.pdf` and `cases/manifest.json`.

## Optional items — team decisions required

Each item below must receive the team's actual decision and reason; the placeholders are not a finished response.

**O1. Pricing modes.** TEAM DECISION AND REASON NEEDED: whether to add Flex, Priority or Batch pricing or retain standard-only comparisons.

**O2. Model purpose and context limits.** TEAM DECISION AND REASON NEEDED: purpose labels, reasoning-token charges and context-window information.

**O3. Find models and compare regions.** Candidate pinning is implemented in `src/views.py`; TEAM DECISION AND REASON NEEDED for the remaining proposed filters, regional view and chart changes.

**O4. Price-list context.** TEAM DECISION AND REASON NEEDED for the individual display and routing suggestions, including sub-cent amounts and unrounded budget comparisons. Independently fix any misleading result the final rubric requires.

**O5. Budget and Sensitivity.** Candidate pinning is implemented; TEAM DECISION AND REASON NEEDED for capacity, headroom and workload-mix suggestions.

**O6. Case workloads.** TEAM DECISION AND REASON NEEDED on additional workload mixes, sources and conversation-history assumptions.

**O7. Names and display.** TEAM DECISION AND REASON NEEDED for region labels, numeric display, chart presentation, zero-use interpretation and performance suggestions.

**O8. Extra checks and tidying.** TEAM DECISION AND REASON NEEDED on snapshot freshness, source-date display, inherited tests and the other listed suggestions.
