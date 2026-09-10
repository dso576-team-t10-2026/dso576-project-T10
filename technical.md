# Technical Documentation

## Repository purpose

This repository contains documentation, sample files, and a Python script for working with AWS Price List Bulk API offer files. The data covers AWS services including EC2, RDS, S3, Lambda, SageMaker, and Bedrock.

## Repository contents

- `download_data.py` downloads the full offer files into the local `data/` directory.
- `sample/` contains small CSV samples for inspecting the available tables without downloading the full dataset.
- `data_overview_aws-price-list.md` documents the source, file structure, fields, and known limitations.
- `README.md` provides setup and usage instructions.
- `.gitignore` excludes downloaded data and local Python artifacts from Git.

## Data acquisition

The download script retrieves public AWS offer files over HTTPS. No AWS account, access key, or API credentials are required. Run it from the repository root with:

```bash
uv run python download_data.py
```

The full download is large, so it should remain local. The `data/` directory must not be committed or pushed.

## File formats and structure

The downloaded files are primarily CSV files, with JSON index files used to identify available offers and versions. Each CSV row represents a price for one product, purchase term, rate, region, and effective date. Files differ by AWS service and may contain service-specific columns.

Important shared fields include `SKU`, `OfferTermCode`, `TermType`, `EffectiveDate`, `PricePerUnit`, `Unit`, `Currency`, `Location`, `Region Code`, `usageType`, and `serviceName`. The same product can have multiple rows because operating system, region, purchase model, reservation term, and payment option can change the price.

## Recommended analysis workflow

1. Inspect the corresponding file in `sample/` before loading a full file.
2. Read CSV columns as strings initially; parse numeric and date fields explicitly.
3. Filter by service, region, term type, unit, and operating system before comparing prices.
4. Treat `PricePerUnit` as a rate whose meaning depends on `Unit`; do not add values with different units.
5. Preserve the source filename and effective date when combining files or comparing versions.
6. Check missing values and column differences across services and historical versions.

## Technical limitations

These are published list prices, not customer-specific billed prices. Negotiated discounts, credits, taxes, and some AWS pricing products are not represented. Historical files can have different columns, and older EC2 snapshots may not contain `Region Code`; the region may need to be inferred from the filename or `Location`. Comparisons should therefore document the selected file version, region, term, unit, and assumptions.

## Version-control requirements

Before committing, run:

```bash
git status
git diff --cached --name-only
```

Stage only documentation and source files needed for the project. Confirm that files under `data/` are ignored and absent from the staged-file list. Commit the technical documentation with a descriptive message and push it to the team repository.
