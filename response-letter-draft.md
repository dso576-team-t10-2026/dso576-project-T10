> **Live pricing update:** The R3 pricing changes were merged and deployed. Some live checks passed, but the case screenshots and PDFs below show the earlier dataset. New live case comparisons, screenshots and rebuilt PDFs are required before submission.

# Team T10 response to MVP feedback — DRAFT

**Not ready to submit.** This letter is a working record against the numbered professor feedback report. The team must resolve each outstanding point, confirm the final live app and documents, supply decisions for optional suggestions, and remove draft labels before producing `response-letter.pdf`. References below are to repository files unless a live location is stated. Local code is not evidence that a change is deployed.

## Required items

### R1. Deploy the final app and use it for the hand-in

**R1.1(a) — Current deployment checked; final hand-in comparison outstanding.** The README links to https://dso576-t10-final.streamlit.app/, deployed from team main. After the December 3 pricing update and reboot, the live default showed 176 configurations, 120 labels, Voxtral $0.08 and Gemma $0.12, agreeing with the local independent calculation. The previous private-window evidence in `reports/r1-r8-verification.md` and `reports/live-captures.json` describes the older 170/115 snapshot. Repeat the private-window comparison on the exact final submission and update the PDF evidence.

**R1.1(b) — Outstanding for the new deployment.** The nine existing case screenshots show the prior live snapshot and cannot establish current case results. Recheck each case on the current live app, capture the selections and decisive results, update case text and capture hashes, and rebuild the case PDFs and validation PDF. Read Amy’s output-length totals directly from the app.

**R1.2 — Done.** `.gitattributes` fixes the Windows line-ending hash failure and preserves original CSV bytes. README instructions cover prerequisites, fresh clone, locked install, startup and tests. [Run 47230964723](https://github.com/dso576-team-t10-2026/dso576-project-T10/actions/runs/47230964723) tested the final app code/snapshot at b3244fd on real Windows and macOS fresh clones: 99 tests passed on each, snapshot activation passed, health ok and root HTTP 200. Windows explicitly used core.autocrlf=true. Full logs: `reports/r1-fresh-clone-final-ci.txt`; regression: `tests/test_windows_checkout.py`. The subsequently deployed pricing changes passed 102 local tests; a later fresh-clone workflow reported success, but its individual job details were unavailable during this check and should be confirmed before claiming a new Windows/macOS run.

### R2. Tell users which listed models they may not be able to start on

**R2.1 — Done for the checked deployment.** The warning above the Compare controls on [the live app](https://dso576-t10-final.streamlit.app/) says that a listed price does not guarantee access and that a model may be Legacy, past end of life, or unavailable to the account or selected region. It advises checking the current AWS model card and account access before choosing. The same text is in `app.py`. The warning was observed on the live app on December 3, 2026; `reports/r1-r8-verification.md` records the private-window public access check.

**R2.2(a) — Source and final case PDF updated.** Elena records the December 3, 2026 AWS model-card/lifecycle check, Legacy status and March 30, 2027 end of life. Her first-pilot recommendation is conditional on access and suitability. The lifecycle paragraph and verdict are in validation pages 4 and 7; the live case figures are pages 5–6.

**R2.2(b) — Final case PDF updated; video check outstanding.** Sophie records the dated AWS sources, speech-to-text focus and Legacy status (validation page 11). Her verdict on page 15 still postpones unconditional rollout and explains that unavailable Voxtral rows do not give her a usable choice. If the video uses this case, include the same qualification.

### R3. Admit the right rows, spell each maker one way, and say which prices are missing

**R3.1 — Implemented and locally tested; complete live check outstanding.** `src/data.py` recognizes the exact Input/Output Token Count aliases, and `src/filter.py` keeps the Count-labelled publisher family distinct. `tests/test_token_count_aliases.py`, `tests/test_final_feedback.py` and `scripts/validate_numbers.py` check the reported model-region examples. Verify the six examples on the final live app and identify where to see them.

**R3.2 — Implemented and locally tested; complete live check outstanding.** `src/filter.py` displays Mistral/Mistral AI as Mistral AI and Kimi AI/Moonshot AI as Moonshot AI while retaining raw provider fields for pairing. `tests/test_final_feedback.py` checks these labels. Verify the final live table.

**R3.3 — Local review and draft validation updated; final live evidence outstanding.** The deployed code adds 44 Titan text-rate rows, 18 region-labelled Claude rates, two mixed-label Claude rates and 162 blank-dimension standard rates. The review identifies 167 unrepresented in-scope source rate rows: 154 conditional long-context rates for four labels already represented, and 13 inputs without matching standard outputs in the source snapshot. Ten of those inputs belong to five source labels absent from the comparison; three are for Nova labels already represented. The validation describes the counts, exclusions and limits; `reports/r3-reviewed-price-rows.csv` records each decision. This count covers the reviewed inventories and does not prove that no other spelling is omitted. Verify all R3.1 and R3.2 examples on the final live app and replace affected screenshots and PDFs before submission.

### R4. Compare the app with the tools users have

**R4.1 — Outstanding.** The final validation must compare at least one applicable tool named in the data overview with the app for the same case selection, including where the tool serves the user as well or better; alternatively give an evidenced reason none applies. Add the team’s actual comparison and final PDF page here.

### R5. Harden the app and test what matters most

**R5.1(a-c) - Locally verified; final live check pending.** Part 4 of validation records the reported trailing-comma, ambiguous-thousands and 10^30 request/output checks. Invalid Sensitivity keeps Compare visible; messages name blank items, and maximum values are stated. The R5 review additionally fixed `500,,1000` to identify blank item 2. Six new regression cases are in `tests/test_r5_hardening.py`; before/after logs are in `reports/r5/`. Current source and dataset hashes are recorded in `reports/r5/hardening.json`.

**R5.2(a-b) - Locally verified; final live check pending.** AppTest exercises the $0.05 budget message and both recovery buttons, no-region prompt and recovery selector, and exact small-workload minimum. The R5 review also fixed formatting of an integer minimum such as 100, which could otherwise become 1. The existing `tests/test_empty_recovery.py` and new R5 regressions pass. Deploy the R5 changes and complete the final live checklist in `reports/r5-handoff.md` before claiming public completion.

**R5.3 - Done locally and documented in validation part 4.** `uv run python -m scripts.verify_r5_mutations` introduced four isolated errors in temporary copies. Monthly cost, per-request cost, reversed sort and ignored region selection each caused an assertion failure. The PDF reproduces actual failure excerpts, tests, expected/observed values and log filenames. Clean and restored controls passed and the checkout's filter hash was unchanged. The final normal suite reported **108 passed in 88.97s**; full output is `reports/r5/full-suite.txt`. No tests were removed or disabled. Current validation PDF: R5 mutation evidence is on PDF pages 22-23; refresh page references if later assembly changes pagination.

**R5.4(a-e) - Five-heading local report completed; browser/video release checks explicitly pending.** Validation part 4 (current PDF pages 23-25) covers heavy everyday use, unusual selections, tiny groups, data problems and consistency: what was tried, findings, changes and limits. `uv run python -m scripts.verify_r5_hardening` exercised all 36 regions, 30 repeated workloads, 30/31 scenarios, extreme inputs, recovery, pagination, pins, answer lengths and cross-view consistency. ap-east-1 now has four configurations / two labels. Local opening values are 176 configurations / 120 labels, Voxtral $0.08/month and $0.00008/request. Older case screenshots still show a previous revision and the final video was not inspected. Browser automation's host was unavailable; native Chrome could open the URL but exposed no inspectable app content or usable page screenshot. Complete the release checklist and cite the live captures and final video before marking all R5 work complete.

### R6. Check the main results from the publisher's original file

**R6.1 — Original-file check completed; final ZIP assembly check outstanding.** The original CSVs are committed in data/original. The command `uv run python scripts/verify_original_rows.py` verified file sizes, SHA-256 hashes, metadata and all 20,341 raw records; zero unmatched records. Actual output is in `reports/r1-r8-original-rows.txt`, summarized in validation page 20. The script imports no app code and establishes raw-record provenance, not classification completeness. The final ZIP owner must confirm these files and command remain included.

**R6.2(a–b) — Refresh final live comparisons.** Validation pages 19–20 record independent checks against the earlier live snapshot, including Elena’s difference, Sophie’s 33/2 counts, Marta’s prices and Amy’s savings. The deployed snapshot changes some counts, including Sophie’s 10,000-request count to 34 locally. Rerun and record each comparison on the current live app, replace the captures and update the final PDF. Historical output and screenshots are in `reports/r1-r8-local-numbers.txt` and `reports/live-captures.json`.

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
