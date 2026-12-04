# Team T10 response to MVP feedback — DRAFT

**Not ready to submit.** This letter is a working record against the numbered professor feedback report. The team must resolve each outstanding point, confirm the final live app and documents, supply decisions for optional suggestions, and remove draft labels before producing `response-letter.pdf`. References below are to repository files unless a live location is stated. Local code is not evidence that a change is deployed.

## Required items

### R1. Deploy the final app and use it for the hand-in

**R1.1(a) — Outstanding.** The current README address did not open an app in our December 3 check. After deployment, open the final README address without signing in, compare its default screen, code/data revision and all opening results with the submitted app, and record the results here. Do not claim the link works until it has been checked.

**R1.1(b) — Outstanding.** The editable case sources are in `cases/`. Their final screenshot paths are specified, but the final live captures have not been supplied. After deployment, take each screenshot on the final live app with selections visible and read every decision number from that app. Rebuild the cases and `validation.pdf`; record the final pages here.

**R1.2 — Partly verified.** `.gitattributes` preserves the snapshot JSON files with LF line endings and Parquet bytes; original CSVs are protected from text conversion. `tests/test_windows_checkout.py` checks snapshot hashes after a Windows-style Git checkout. GitHub Actions run [47230964723](https://github.com/dso576-team-t10-2026/dso576-project-T10/actions/runs/47230964723) passed on actual Windows and macOS runners for merged commit `b3244fd`: each fresh checkout validated the snapshot, installed the locked environment, ran the README test command, and started the app for an HTTP health check. Repeat the checks if the final code changes, and include the final run here.

### R2. Tell users which listed models they may not be able to start on

**R2.1 — Code updated; live check outstanding.** `app.py` warns that a listed model may be Legacy, past end of life, or unavailable to the account or selected region. Verify the warning beside the list on the deployed app and identify the final screenshot or location.

**R2.2(a) — Source updated; final PDF and live case outstanding.** `cases/elena.md` records the AWS model card and lifecycle guidance checked December 3, 2026: Voxtral Mini 3B 2507 is Legacy, with an end-of-life date of March 30, 2027. The source makes Elena's first-pilot recommendation conditional on account access and suitability. Build the final screenshot-bearing case and identify its PDF page.

**R2.2(b) — Source updated; final PDF and video check outstanding.** `cases/sophie.md` records that the model is speech-to-text focused and Legacy, the date checked and AWS sources. Sophie still postpones unconditional rollout; if her account cannot invoke Voxtral, the price rows do not give her a usable choice. Build and identify the final case page; if the video uses this case, include the same qualification in the video.

### R3. Admit the right rows, spell each maker one way, and say which prices are missing

**R3.1 — Code and tests updated; live check outstanding.** `src/data.py` recognizes the exact Input/Output Token Count aliases, and `src/filter.py` keeps the Count-labelled publisher family distinct. `tests/test_token_count_aliases.py`, `tests/test_final_feedback.py` and `scripts/validate_numbers.py` check the reported model-region examples. Verify the six examples on the final live app and identify where to see them.

**R3.2 — Code and test updated; live check outstanding.** `src/filter.py` displays Mistral/Mistral AI as Mistral AI and Kimi AI/Moonshot AI as Moonshot AI while retaining raw provider fields for pairing. `tests/test_final_feedback.py` checks these labels. Verify the final live table.

**R3.3 — Partly addressed; coverage review outstanding.** The draft admits Claude Sonnet 4.6 Regional CRIS prices in 18 regions, the identified Nova text pairs and other exact label variants. `scripts/inventory_remaining_prices.py` and `reports/remaining-price-candidates.csv` list 399 unrepresented candidate source rate rows; this is not an exhaustive or certified count of valid omissions. Of these, 150 are long-context rate rows: 106 for Claude Haiku 5.5 and 44 for OpenAI GPT-6 Astra, both also present at other prices. The remaining candidates include unpaired, blank-model and potentially out-of-scope records. Review and classify them, fix valid omissions or report the exact remaining in-scope prices and model counts in the final validation, and verify the final live app. The local app warns that omitted long-context rates can make an estimate too low.

### R4. Compare the app with the tools users have

**R4.1 — Outstanding.** The final validation must compare at least one applicable tool named in the data overview with the app for the same case selection, including where the tool serves the user as well or better; alternatively give an evidenced reason none applies. Add the team’s actual comparison and final PDF page here.

### R5. Harden the app and test what matters most

**R5.1(a–c) — Code and local tests updated; final live check outstanding.** `app.py` and `src/filter.py` keep Compare visible for invalid sensitivity lists, identify blank items, reject ambiguous separators and state numeric limits. `tests/test_final_feedback.py` exercises reported examples. Check each part on the final live app and identify evidence here.

**R5.2(a–b) — Code and local tests updated; final live check outstanding.** `app.py` identifies a budget that excludes all configurations and offers recovery controls; it also prompts for a region when none is selected. `tests/test_empty_recovery.py` checks the interactions. Try both on the final live app and record where shown.

**R5.3 — Outstanding.** Tests now cover calculation values, distinct-price ordering and the region filter, but the final validation must show that a deliberate error in each of monthly cost, per-request cost, cheapest-first ordering and region filtering makes a test fail. Record the actual failure output after each controlled mutation, restore the code and rerun the full suite; identify the final PDF pages.

**R5.4(a–e) — Outstanding.** Complete the final validation hardening report for heavy everyday use, unusual selections, tiny groups, data problems and consistency. For each say what was tried, found and fixed, or explain an evidenced inherent limit. Do not claim a check that was not performed.

### R6. Check the main results from the publisher's original file

**R6.1 — Local check completed; final hand-in verification outstanding.** The historical AWS CSVs are in `data/original/`. `uv run python scripts/verify_original_rows.py` checks original file sizes and SHA-256 hashes, metadata and the preserved raw fields of all 20,341 snapshot records against those files. The script imports no app code. Its check establishes raw-record provenance, not correctness or completeness of the app's classifications. Confirm the unchanged original files and command are in the final ZIP and include the actual output in `validation.pdf`.

**R6.2(a–b) — Local calculations available; live comparisons outstanding.** `scripts/validate_numbers.py` prints the opening prices, Elena's $0.08 and $0.12 prices and $0.04 difference, Sophie's counts, Marta's prices, and Amy's $0.0675 and 48.21% saving. It imports no app code but uses the snapshot's classification and pairing fields; it does not prove catalog coverage. Compare each result with the same final live selection and show both values in the final PDF. Update the check if the final cases change.

### R7. Record the video on the final live app

**R7.1(a–c) — Outstanding.** Record the new final demo. Show the README link in the browser address bar, enter the decision inputs on screen, and keep each discussed price readable while it is spoken. Include the actual video file in the ZIP as required, and record where each part is shown.

### R8. Correct these statements

**R8.1(a) — Source changed; final check outstanding.** The current README no longer tells the team to deploy as an unfinished task. Confirm its final link and wording after deployment.

**R8.1(b) — Editable source changed; final PDF outstanding.** `cases/sophie.md` identifies the budget-line request as CR-12, matching `change-requests.md`. Rebuild and inspect the final PDF page.

**R8.1(c) — Editable source changed; final PDF outstanding.** `cases/sophie.md` removes the historical submission-check note. This does not establish public access; check it after deployment and rebuild the case.

**R8.1(d) — Editable source changed; final PDF outstanding.** `cases/sophie.md` uses literal dollar amounts, and `scripts/build_cases.py` checks their extracted text. Build the screenshot-bearing PDF, render and visually inspect all affected pages before claiming completion.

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
