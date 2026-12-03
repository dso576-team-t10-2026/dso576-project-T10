# R1 and R8 verification record - December 3, 2026

## Scope and source of changes

This work addresses R1.1(a), R1.1(b), R1.2 and R8.1(a-d) in the professor's T10 MVP feedback report. Other required feedback items and the new team video remain their respective owners' work; this record does not certify them.

The initial main revision was `9e6f467`. The reconciliation branch includes the existing R3.1 Token Count fixes from `7543c92` and R5.2 empty-result guidance from `8ebbda7`; they merged without conflict. Neither author's changes were silently replaced. All 87 pre-existing checks passed after reconciliation.

## R1.2 - Windows snapshot hash failure

Before the fix, `tests/test_windows_checkout.py` made a real Git checkout with `core.autocrlf=true`. The test failed because the checkout changed `provenance.json` bytes:

- Expected SHA-256: `faf0dbcf638d5f954e2ad1d51f57599b2da1e087cec8e25a4f0f936c8ef2e79a`.
- Actual SHA-256 after default Windows line-ending conversion: `a66c7079cb0a2056dc02ecd4befc04b698cedcba6152ee02eafd90fc5e992c5e`.
- Assertion: `provenance.json: Windows-default Git checkout changed the committed snapshot bytes`.

The fix keeps `/data/snapshot/*.json` as `text eol=lf` in `.gitattributes` and treats Parquet as binary. The regression then passed. Integrity checks remain enabled; no expected manifest hash was changed to conceal a failure.

The README now includes Git/uv prerequisites, fresh-clone commands, independent project-environment instructions, startup and test commands, and the snapshot rule. It applies to Windows PowerShell and macOS Terminal.

## Fresh-clone checks on actual Windows and macOS

GitHub Actions run [47227501248](https://github.com/dso576-team-t10-2026/dso576-project-T10/actions/runs/47227501248) tested commit `545e527` on December 3, 2026. `.github/workflows/setup-check.yml` clones the repository afresh, explicitly enables Git for Windows' default `core.autocrlf=true`, and uses Python 3.12 with the locked environment. The full console output is `reports/r1-fresh-clone-ci.txt`.

- macOS: snapshot activation passed; `uv run pytest -q` reported `88 passed in 21.69s`; server health was `ok`, root HTTP status `200`.
- Windows Server 2025 / Git for Windows: snapshot activation passed; `uv run pytest -q` reported `88 passed in 19.87s`; server health was `ok`, root HTTP status `200`.

The server check starts and stops the app; real-snapshot Streamlit AppTests also run as part of the suite. CI is evidence of startup and tested views, not a claim that a human used every browser control on a Windows desktop.

## Local checks after case-source and display changes

`reports/r1-r8-local-tests.txt` records the full local suite: `88 passed in 15.06s`. `reports/r1-r8-local-numbers.txt` records the independent SQL/preserved-unit check: PASS. Its scope is the prepared snapshot, not AWS's original-file audit required by R6. A local temporary server also returned health `ok` and root HTTP `200`; the first sandboxed server attempt could not bind a socket, and a permitted local run succeeded.

The app's Compare table now puts model, region and monthly USD first, so the decision's cost is visible without scrolling across all metadata columns. No price formula or filtering rule was changed by this display adjustment.

## R8.1 - editable case sources and rendering

- R8.1(a): the README's unfinished deployment reminder was removed; no claim of a completed live check is substituted before it happens.
- R8.1(b): the existing CR-10 is the withdrawn processing-location request. Sophie's missing budget-line/marker request is now explicitly recorded as CR-12, and `cases/sophie.md` cites CR-12. The record identifies this as a reconciliation of her submitted case rather than inventing an earlier log entry or an author's decision.
- R8.1(c): the new source removes the outdated sign-in/submission warning. Public access still needs a successful unauthenticated live check before this point is declared complete.
- R8.1(d): the source writes dollar signs as ordinary text. The ReportLab renderer does not treat `$...$` as math. A text proof was rendered and visually inspected; `$0.80`, `$4.00`, `$8.00`, `$5`, `$1.00` and CR-12 were confirmed in extracted text. The final screenshot-bearing PDFs require their own rendering check.

`cases/elena.md`, `cases/marta.md`, `cases/sophie.md` and `cases/amy.md` make the case text editable. `scripts/build_cases.py` refuses a final build unless every required screenshot exists and its recorded hash, Safari provenance and live URL match `reports/live-captures.json`. The original case PDFs remain unchanged until that final build runs. This prevents a local proof from being mistaken for completed live evidence.

## R1.1 - live deployment and screenshots

The original README address was inspected in Safari. Its Source button points to `hsinyuanyu/T10-Live-app`, which serves the earlier build with one count tile. The team repository alone did not update that deployment.

Current status: the tested replacement deployment is being prepared from the team repository. Streamlit sign-in succeeded using the user's supplied one-time code; deployment is awaiting approval of Streamlit's requested GitHub connection. No successful new live deployment or live screenshot capture is claimed yet.

The release check must record the actual live URL, source branch/revision, dataset revision, private-window default comparison, every case's live selections/results, and screenshot hashes before R1.1 and R8.1(c) are marked complete.

## GitHub ownership and access

At the user's request, the repository was transferred to `dso576-team-t10-2026/dso576-project-T10`. The organization is on the free plan. API verification returned owner type Organization, public visibility and admin access for `mumaniu3`, `tianshuh-rgb`, `sli11341-lab`, `hsinyuanyu` and `Tianna-Lee`. No team messages were sent.
