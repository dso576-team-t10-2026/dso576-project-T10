# R1 and R8 verification record — December 3, 2026

## Scope and reconciliation

R1.1(a), R1.1(b), R1.2 and R8.1(a–d) are completed for this integration copy. The wider team submission still needs its other required checks, optional decisions and final video; this record does not certify those items.

Starting main was `9e6f467`. Existing R3.1 work (`7543c92`) and R5.2 work (`8ebbda7`) were reconciled first, retaining all 87 pre-existing checks. The Windows fix was committed in `545e527` and editable case sources/display work in `f804b35`. Subsequent team integration `b3244fd` added broader price/input/lifecycle fixes and original-data verification; `77ddaec` updated the lifecycle cases and drafted the response letter. Those teammate changes were preserved. The final evidence/documents in this commit use the same app code and snapshot as `b3244fd`; the later changes are documentation only.

## R1.1(a) — public deployment and comparison

Final URL: [https://dso576-t10-final.streamlit.app/](https://dso576-t10-final.streamlit.app/).

Streamlit Community Cloud was configured for `dso576-team-t10-2026/dso576-project-T10`, branch `main`, entry point `app.py`, Python 3.12. The new app replaced the README's earlier deployment, which pointed to a different repository. The public final app opened without authentication in a private Safari window. The README now links directly to this tested deployment.

The default selection was us-east-1, 1,000 input tokens/request, 1,000 output tokens/request, 1,000 requests/month, no budget, sensitivity volumes 500/1,000/2,000. The submitted snapshot and final live screen agree: 170 configurations, 115 distinct model labels, Voxtral Mini 1.0 $0.08/month and Gemma 3 4B $0.12/month, a $0.04 difference. The live table has separate configuration/context rows, two count tiles, the same inputs and Compare/Sensitivity views as the submitted app. This checks these observable screens/results; it is not a claim that screenshot appearance proves every deployed source byte.

Dataset revision: `fe19f087a57a6d4ece73eca109d3af0941cc3d3ee4b1f46fee22635faff6cbd1`. The independent script returns 20,341 stored rows and 2,223 complete configurations across regions. Its detailed output is in `reports/r1-r8-local-numbers.txt`.

## R1.1(b) — final live cases

All nine final case screenshots were captured in private Safari from the URL above. `reports/live-captures.json` records the URL, browser/private-window flag, UTC capture timestamp, observed values and SHA-256 of every PNG. `scripts/build_cases.py` verifies the assets against that record before a final PDF build.

- Elena: 170 configurations/115 labels; Voxtral $0.08, Gemma $0.12; volume sensitivity includes the active 1,000 requests and $0.16 at 2,000 for Voxtral. Screenshots: `elena-compare.png`, `elena-sensitivity.png`. Final validation pages 4–7; figures pages 5–6.
- Marta: eu-central-1 and eu-west-1, 1,000 input/output tokens and requests, no budget: 225 configurations; standard Ministral 3B 3.0 rates $0.12/$0.12 per million and $0.24/month in each region. Screenshots: `marta-settings.png`, `marta-results.png`. Final validation pages 8–10; figures pages 9–10.
- Sophie: us-east-1, 1,000 input/output tokens, $5 budget: 33 configurations at 10,000 requests, Voxtral $0.80 and Gemma $1.20; two configurations/one model label at 50,000, Voxtral $4.00. Sensitivity shows $8.00 at 100,000 with the $5 budget line and over-budget marker. Screenshots: `sophie-pilot.png`, `sophie-rollout.png`, `sophie-sensitivity.png`. Final validation pages 11–15; figures pages 12–14.
- Amy: fixed standard Gemma 3 4B in eu-west-1 (configuration suffix `cfa5b3`), 1,000 input tokens and requests: live rates $0.05/$0.09 per million. The live answer-length table shows totals $0.1400/$0.0950/$0.0725 for 1,000/500/250 outputs; 250 saves $0.0675 or 48.21%. These were read from the final live table after its rerun completed, rather than substituted from a separate calculation. Screenshots: `amy-baseline.png`, `amy-output-scenarios.png`. Final validation pages 16–18; figures pages 17–18.

The Compare table places model, region and costs before metadata so the decisive prices remain visible. No formula changed in that display adjustment. Relevant workload controls or the fixed-configuration controls/assumptions are visible in each capture. Original-resolution PNGs remain in `screenshots/final/` for zoomed inspection. Independent/live values are compared in validation part 3 (pages 19–20).

## R1.2 — Windows/macOS fresh setup

Before the fix, a real Git checkout with `core.autocrlf=true` changed `provenance.json` bytes and failed the new regression:

- Expected SHA-256 `faf0dbcf638d5f954e2ad1d51f57599b2da1e087cec8e25a4f0f936c8ef2e79a`.
- Actual SHA-256 `a66c7079cb0a2056dc02ecd4befc04b698cedcba6152ee02eafd90fc5e992c5e`.

`.gitattributes` now preserves snapshot JSON as LF, Parquet as binary and original CSV bytes without text conversion. `tests/test_windows_checkout.py` passes; integrity checking remains enabled. No expected hash was changed to hide the failure. README instructions include Git/uv prerequisites, fresh-clone commands, locked installation, startup and test commands for Windows PowerShell and macOS Terminal.

Actual integrated-code check: [GitHub Actions run 47230964723](https://github.com/dso576-team-t10-2026/dso576-project-T10/actions/runs/47230964723), commit `b3244fd`, December 3, 2026. `.github/workflows/setup-check.yml` clones afresh on each OS, uses Python 3.12 and explicitly enables Git for Windows' default `core.autocrlf=true`.

- Windows Server 2025: snapshot activation passed; **99 passed in 35.65s**; server health **ok**, root HTTP **200**.
- macOS: snapshot activation passed; **99 passed in 27.47s**; server health **ok**, root HTTP **200**.

Complete console output: `reports/r1-fresh-clone-final-ci.txt`. The earlier 88-test run in `reports/r1-fresh-clone-ci.txt` is historical evidence of the initial fix. These are real OS startup/test checks, not claims of a human browsing every control on Windows.

Local integrated suite: **99 passed in 43.17s**, recorded in `reports/r1-r8-local-tests.txt`. The independent number check passed. `reports/r1-r8-original-rows.txt` records all 20,341 original records matching preserved raw fields; this does not certify catalog classification completeness. A local smoke server returned health ok/root HTTP 200 (`reports/r1-r8-local-startup.txt`).

## R8.1 — corrections

- **(a)** Removed the unfinished README deployment reminder and replaced its obsolete URL with the verified final live URL.
- **(b)** Sophie's budget-line/marker request now cites **CR-12**, matching `change-requests.md`. CR-10 remains the unrelated withdrawn processing-location request. CR-12 explicitly records reconciliation of her submitted case, rather than inventing an earlier log entry. See validation page 15 / Sophie case page 5.
- **(c)** Removed the outdated submission/sign-in warning from Sophie. Public access was actually checked in private Safari; the correction is supported by the successful deployment check.
- **(d)** Dollar signs render as ordinary text. The final PDF build checks extracted `$0.80`, `$4.00`, `$8.00`, `$5`, `$1.00` and CR-12. All 22 validation pages, including all Sophie pages and all nine figures, were rendered and visually inspected. The amounts and adjacent prose are readable without accidental math formatting. The final PDF contains nine screenshot images and 37 links; case PDF hashes and page ranges are in `cases/manifest.json` and `reports/pdf-check.json`.

Editable case sources and their regenerated PDFs are committed together. Teammate lifecycle qualifications for Elena and Sophie are retained. The corresponding R1/R8 entries in `response-letter-draft.md` are updated with evidence; other entries remain for their owners.

## GitHub access

At the user's request the public repository was transferred to the free organization `dso576-team-t10-2026`. API verification returned admin access for `mumaniu3`, `tianshuh-rgb`, `sli11341-lab`, `hsinyuanyu` and `Tianna-Lee`. No team messages were sent.
