# R6 - Validation

This package is an R6 contribution, not the complete team submission.

## Results

- Original records: 20,341 / 20,341 matched, no unmatched records.
- Independent SQL, original CSV arithmetic, opening view and all four cases agree with the observed live dataset 72c0721c.
- Correct historical counts: opening/Elena 176 configurations and 120 labels; Marta 235 configurations; Sophie at 10,000 requests and a $5 budget 34 configurations.
- Selected prices and Amy savings match the cases. This contribution adds R6 evidence without overwriting the team's integrated report.

## Files and integration

1. Merge the four pages in R6 - Validation.pdf into the team's validation.pdf part 3, using R6 - Validation.md as the editable source. This PDF contains only R6.
2. Evidence is saved in reports/R6 - Validation/evidence/. check_case_csv.py is the additional direct-original-CSV checker. The two existing repository checkers are also included in evidence/repository-scripts/ as exact reference copies.
3. Update old case counts and replace affected case figures/PDFs. The screenshots included here are viewport captures; the complete relevant observed UI text is in *-ax.txt. The package does not claim every screenshot shows the entire result table.
4. Use the R6 response-letter paragraphs on page 4, then assign final page references after the team PDF is assembled.
5. Confirm the final ZIP contains the two original CSVs, processed snapshot, reproducible scripts and evidence. Recheck after subsequent data or deployment changes.

## Reproduce from the team repo root

```text
uv run python scripts/verify_original_rows.py
uv run python scripts/validate_numbers.py
uv run python "reports/R6 - Validation/evidence/check_case_csv.py" data/original/bedrock_service_all.csv
```

Actual run commands and environment are on PDF page 3. Exact stdout is included. The first two commands were run against unchanged scripts at commit 66fdf10db3122e08648a489749c7abea40334010. The isolated checking environment used Python 3.14.7, DuckDB 2.0.1 and pandas 3.1.2; it was not the app's locked runtime.

The professor's complete original feedback was not provided. The checklist basis is the shared R6 assignment and the repository's R6.1 and R6.2(a-b) entries. Final screenshot/case integration, final ZIP verification and other R/O items remain with the team.

## Contents

- [R6 - Validation.pdf](R6%20-%20Validation.pdf): four-page R6 report.
- [R6 - Validation.md](R6%20-%20Validation.md): editable report source.
- [Evidence](evidence/): raw check outputs, independent checker, captured live UI records and viewport screenshots.

The team's existing root validation.pdf and case PDFs remain unchanged. Final integration and final ZIP checks are still required.
