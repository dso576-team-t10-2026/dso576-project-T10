# 02 — Download and Clean Raw Data

## Purpose

This component prepares reproducible, analysis-ready AWS **public list-price** data for the two project decisions:

- an EC2 list-price comparison for a FinOps analyst; and
- an Amazon Bedrock model and region token-cost comparison for an AI product manager.

It does not estimate a customer's actual AWS bill. The source files exclude negotiated discounts, credits, taxes, and some pricing products. All downstream results must retain that list-price limitation.

## Scope and responsibilities

### In scope

Acquire, preserve, profile, and standardize only these four current AWS Price List Bulk API CSV files:

| Raw input | Purpose |
| --- | --- |
| `ec2_us-east-1.csv` | EC2 prices for US East (N. Virginia) |
| `ec2_eu-west-1.csv` | EC2 prices for EU (Ireland) |
| `bedrock_foundation_models.csv` | Bedrock Marketplace foundation-model prices |
| `bedrock_service_all.csv` | Amazon-billed Bedrock service prices |

The component must keep raw downloads local under `data/`; they must not be committed or pushed. Sample files may be used to develop and test transformations, but final counts, prices, and Reserved Instance calculations must use the full raw files.

### Out of scope

- Recommending an EC2 configuration or Bedrock model.
- Determining workload requirements, acceptable regions, utilization, commitment horizon, quality threshold, latency target, or traffic/token profile.
- Obtaining performance, quality, latency, Savings Plans, Spot, private-discount, or actual-usage data.
- Downloading or analyzing RDS, SageMaker, S3, Lambda, additional EC2 regions, or EC2 archive files.
- Committing raw data or silently changing the project's analytical baseline.

## Acquisition and source-version record

### Download procedure

1. From the repository root, run `uv run python download_data.py`. The script has no option that downloads exactly these four files: its normal mode downloads all 11 listed files (the four in-scope CSVs, four other service CSVs, and three JSON indexes) into `data/`.
2. Treat only the four files named in this specification as inputs to this component; the seven additional files downloaded by the script are neither cleaned nor used here.
3. Do **not** use `--small`: it downloads nine files but omits both required EC2 CSVs. `--check` downloads nothing and only checks remote file sizes.
4. The script skips a file whose expected size is already present and reports observed size and checksum status. If scripted download fails, use the documented browser route to download only the four in-scope files, preserve their specified filenames, and put them in `data/`.
5. Do not download the all-region EC2 endpoint; it is intentionally out of scope and very large.

`current` AWS URLs are mutable. A size or checksum difference from the values embedded in `download_data.py` indicates that AWS may have republished the offer; it is not by itself a failure.

### Required provenance record

For each of the four raw files, create a run-level provenance record before transformation. It must include:

| Field | Source / rule |
| --- | --- |
| `source_file` | Local filename |
| `source_url` | URL used by the downloader/browser route |
| `downloaded_at` | UTC timestamp of acquisition |
| `format_version` | CSV metadata row 1 |
| `publication_date` | CSV metadata row 3 |
| `offer_version` | CSV metadata row 4 |
| `offer_code` | CSV metadata row 5 |
| `file_size_bytes` | Local file size |
| `sha256` | SHA-256 of the received local file |
| `raw_row_count` | Count after the five metadata rows |
| `transformation_version` | Git commit or other immutable identifier for the cleaning code |

The exact filename and storage format for this provenance record are unresolved. It must be committed if it contains only metadata, never the raw price files.

## Common ingestion rules

Each price-list CSV has five metadata rows, a header on row 6, and data beginning on row 7. Read metadata separately, then load data with the equivalent of:

```python
pd.read_csv(path, skiprows=5, dtype=str, keep_default_na=False, low_memory=False)
```

Rules:

- Preserve raw text fields before any derived parsing.
- Preserve the literal string `NA`; it means “does not apply” in these files and must not become a null.
- Trim accidental leading/trailing whitespace only in derived standardized fields; retain the raw value for traceability.
- Convert a value to null only when it is genuinely blank or fails a documented parse. Record parse failures rather than silently dropping rows.
- Preserve `PricePerUnit` as its raw string and create a separate decimal-valued field for valid numeric prices. Do not use binary floating point for currency calculations.
- Keep raw source filename and source version on every cleaned record, or join them unambiguously through the provenance record.
- Do not infer missing model, region, unit, or configuration values from a similarly named row.

## EC2 preparation

### Inputs

`ec2_us-east-1.csv` and `ec2_eu-west-1.csv`, each loaded under the common ingestion rules.

### Standardized EC2 record

Create an analysis-ready EC2 pricing relation that retains the raw columns needed for auditability and at least these standardized fields:

| Field | Rule |
| --- | --- |
| `source_file`, `offer_version`, `publication_date` | Provenance fields |
| `region_code`, `location` | Preserve source values; validate each file's expected region rather than overwriting it |
| `product_family`, `instance_type`, `vcpu`, `memory`, `physical_processor` | Preserve as source text; numeric extraction from vCPU/memory is optional and must retain the original field |
| `operating_system`, `tenancy`, `capacity_status`, `preinstalled_software` | Preserve for comparability filters |
| `term_type`, `lease_contract_length`, `purchase_option`, `offering_class` | Standardize known spelling variants below while retaining raw values |
| `unit`, `price_per_unit_raw`, `price_per_unit_decimal`, `begin_range`, `end_range` | Retain price and usage-tier context |
| `rate_code` / source row identifier | Retain the publisher identifier used to trace a row and diagnose duplicates |

### Comparability and cleaning rules

1. Retain all valid EC2 price rows in the prepared relation; do not make a recommendation-specific filter permanent in the raw-cleaned output.
2. Mark, rather than discard, the documented baseline for plain comparable on-demand compute: `Product Family == "Compute Instance"`, `TermType == "OnDemand"`, `Operating System == "Linux"`, `Tenancy == "Shared"`, `CapacityStatus == "Used"`, and `Pre Installed S/W == "NA"`. The next component can use this flag when its stakeholder assumptions match the baseline.
3. Normalize only documented spelling variants in derived fields:
   - `LeaseContractLength`: map `1yr` and `1 yr` to `1yr`; map `3yr` and `3 yr` to `3yr`.
   - `PurchaseOption`: map `AllUpfront` to `All Upfront`, `PartialUpfront` to `Partial Upfront`, and `NoUpfront` to `No Upfront`.
   - Preserve the original values in corresponding `_raw` fields.
4. Do not merge different operating systems, tenancy, capacity status, preinstalled software, billing units, or usage ranges into one comparable price.
5. Do not treat a Reserved row as a complete effective rate by itself. Reserved pricing can contain distinct upfront and hourly components. Supply records/keys sufficient for the next component to pair the relevant components; the precise matching key and amortization horizon must be confirmed before producing effective Reserved rates.
6. Treat `Inf` in `EndingRange` as an open-ended tier marker, not a number.
7. Do not combine the two regions into an unlabeled price field. Region must remain explicit.

### Duplicates and missing values

- Do not drop repeated-looking EC2 rows until the rate identifier and all price-defining dimensions have been checked. Multiple rows may represent distinct purchase terms, price components, tiers, or usage dimensions.
- Define an exact duplicate as records identical across the publisher identifier and all raw price-defining fields. Remove only exact duplicates, log the count and retained record, and preserve a duplicate-audit report.
- Required fields for a usable EC2 price include region, term type, unit, and parseable nonnegative `PricePerUnit`; rows failing those conditions are retained in a quarantine/error report and excluded from price comparisons.
- Configuration fields may legitimately be blank or `NA` for non-compute products; do not impute them. The comparability flag must be false if a required baseline value is absent.

## Bedrock preparation

### Inputs

`bedrock_foundation_models.csv` and `bedrock_service_all.csv`, loaded under the common ingestion rules. They remain separate source relations because they have different schemas and billing conventions.

### Common Bedrock price relation

Produce a normalized, source-aware Bedrock pricing relation. Its contract must be explicit enough for the next component to filter it without consulting raw CSVs:

| Field | Rule |
| --- | --- |
| `source_file`, `source_type`, `offer_version`, `publication_date` | Provenance and source distinction (`marketplace` or `amazon_billed`) |
| `model_raw`, `provider_raw`, `model_normalized` | Preserve supplied names; do not assume cross-source names identify the same model/version |
| `region_raw`, `region_normalized` | Preserve raw region; standardize only when an explicit source field or documented parser supplies the value |
| `inference_type_raw`, `feature_raw`, `service_tier_raw` | Preserve the source pricing dimensions |
| `price_dimension_raw`, `token_direction`, `pricing_mode`, `cache_status`, `commitment_context` | Raw description plus derived classifications; derived fields are null when not safely identified |
| `unit_raw`, `price_per_unit_raw`, `price_per_unit_decimal`, `price_usd_per_1m_tokens`, `conversion_multiplier` | Raw and normalized price fields; normalized price and multiplier are null for non-token or unresolved rows |
| publisher rate identifier / source row identifier | Traceability and duplicate review |
| `record_status`, `flag_reason` | One of `comparison_eligible`, `retained_noncomparable`, or `quarantined`, plus a machine-readable reason when not eligible |

`model_normalized` is a matching aid, not proof that two vendors' labels represent the same model version. Any exact cross-source model matching rule is unresolved and must be reviewed by the analysis component. `comparison_eligible` means a row has a nonblank model, region, rate identifier, recognized token direction, token unit, and parseable nonnegative price; it does not mean the row is suitable for a stakeholder's final comparison.

### Source-specific rules

#### Marketplace foundation models

- `PriceDescription` is the authoritative source for the region and price dimension. Preserve it unchanged, then split only the pipe-delimited prefix, region, and remaining description; a missing second segment is a flag, not an inferred region.
- Classify only clearly labelled token descriptions. The complete sample provides these grounded examples: `Million Input Tokens Global` → input/global; `Output Tokens - Standard, Global` → output/standard/global; `Cache Read Tokens - Standard, Global` → cache-read/standard/global; and `Million Batch Response Tokens Global` → output/batch/global. Preserve the remaining descriptive words as raw context.
- A record such as `Per Hour per 1K Input TPM Reserved 3 Month Regional` with unit `1M TPM Hour`, or `Provisioned Throughput Hourly Price (6 Months Commit)` with unit `hour`, is retained as a non-token rate; it must not receive `price_usd_per_1m_tokens`.
- Any description not covered by an approved, clearly labelled classification is `quarantined` with `flag_reason=unrecognized_price_description`. Do not use a heuristic or model-name-based parser to guess direction, cache status, region, tier, or commitment.

#### Amazon-billed Bedrock service

- Use explicit `Model`, `Provider`, `Inference Type`, `Feature`, `service_tier`, `Region Code`, and `Unit` values where populated. Preserve original case and text in `_raw` fields.
- For a `1K tokens` record, classify the explicit labels without merging modes: `Input tokens priority` → input/priority; `output tokens batch` → output/batch; `Output tokens` with `service_tier=standard` → output/standard; `Prompt cache read input tokens` → cache-read-input; and `Input tokens` with `Feature=Batch Inference` → input/batch. These are examples present in the complete sample tables.
- A blank `Inference Type` is not evidence of an input or output price. For example, a `1K tokens` row with `service_tier=global-flex` but blank inference type is retained_noncomparable and flagged `missing_token_direction`; it is not assigned a direction from its model or tier.
- `TextUnit`, `hour`, `Custom Model Unit per Min`, and other units that are not exactly recognized token units are retained_noncomparable and flagged `non_token_unit`. Do not mix standard, flex, priority, batch, global, provisioned-throughput, cache-related, or other distinct modes as equivalent rates.

### Token-unit normalization

1. Preserve the publisher's `Unit`, price, and price-description text.
2. Normalize only exact units `1K tokens` and `1M tokens`, after a recognized token direction has been assigned. For `1K tokens`, set `conversion_multiplier=1000` and `price_usd_per_1m_tokens = price_per_unit_decimal * 1000`; for `1M tokens`, set `conversion_multiplier=1` and retain the decimal price.
3. Example acceptance calculation: the sample's `Input tokens priority` price of `0.0002625000` per `1K tokens` becomes `0.2625000` per 1M tokens. The sample's Marketplace `Output Tokens - Standard, Global` price of `25.0000000000` per `1M tokens` remains `25.0000000000`.
4. Do not normalize non-token prices—such as `1M TPM Hour` or `hour` provisioned-throughput prices—into token prices. Keep them as separate pricing dimensions.
5. Keep input, output, cache-read, and batch prices distinct. They can be joined into a workload-cost calculation only after the next component supplies a traffic and service-mode assumption.

### Duplicates and missing values

- Never deduplicate solely on model name. A model can have distinct regions, source types, inference types, features, tiers, token directions, units, and rates.
- Remove only exact duplicates after comparing the publisher identifier and every source price-defining dimension; log removed records.
- A price-comparison-ready token record requires a nonblank model, known region, nonblank rate identifier, recognized token direction, unit exactly `1K tokens` or `1M tokens`, and parseable nonnegative price. Records that fail are retained in source-cleaned output and listed in a quality report, but excluded from normalized token-price output.
- Do not impute provider, region, service tier, token direction, or units.

## Expected outputs and downstream handoff

The component produces these logical outputs. The team has not yet chosen a storage format or final output directory; those are unresolved implementation details. Outputs may be committed only if they are compact derived data/metadata and do not include the full raw files.

| Logical output | Contents | Next component use |
| --- | --- | --- |
| `source_provenance` | One record per downloaded raw file with version, timestamp, hash, size, and row count | Cites exact source versions and makes results reproducible |
| `ec2_prices_clean` | One output row per raw EC2 row after exact-duplicate handling; source/version, rate identifier, raw and standardized labels, decimal price, `record_status`, and `flag_reason` | Filters feasible configurations, compares regions/terms, and pairs Reserved price components only under documented assumptions |
| `bedrock_prices_clean` | One output row per raw Bedrock row after exact-duplicate handling; source/version, rate identifier, raw and derived dimensions, raw/normalized prices, `conversion_multiplier`, `record_status`, and `flag_reason` | Filters to `comparison_eligible` rows, then selects comparable model/region/service-mode rates and applies workload token assumptions |
| `data_quality_report` | Row counts by file/stage, duplicates removed, parse failures, missing required fields, unknown labels/units, and validation results | Prevents downstream use of unvalidated or excluded rows |
| `quarantine_records` | Traceable rows that could not be safely parsed or standardized, with reason codes | Enables review; these records are not silently lost or used in rankings |

The next component consumes cleaned records plus their provenance and quality status. It owns the stakeholder-driven filters and calculations—for example, effective Reserved Instance cost, workload monthly cost, and final rankings—not this component.

## Data-quality and validation requirements

Run and record these checks on every refresh:

1. **Acquisition acceptance:** all four in-scope files exist in `data/`, have size greater than zero, and have one provenance record each. Record expected-versus-observed size and checksum status; a changed current-file checksum is a warning, not a failed run, when metadata was captured.
2. **Structure acceptance:** every full CSV has exactly five metadata rows before its header, and each required transformation column is present. Failure of either condition fails that file's transform; no fallback column name is allowed.
3. **Record-status acceptance:** every loaded raw row has exactly one terminal outcome: emitted clean record, quarantined record, or exact duplicate removed. A clean record has a nonblank rate identifier, unit, and parseable nonnegative price. A record lacking any of these is quarantined with a reason code; it is never converted to zero or imputed.
4. **EC2 acceptance:** source-file region and `Region Code` agree when both are populated; disagreement is quarantined as `region_mismatch`. The six documented baseline fields must all be present before setting the comparability flag. `1 yr`/`1yr`, `3 yr`/`3yr`, and the documented no-space purchase options must map to the stated normalized labels; all other labels remain raw and are reported.
5. **Bedrock acceptance:** `price_usd_per_1m_tokens` is populated only when `record_status=comparison_eligible`, `unit_raw` is exactly `1K tokens` or `1M tokens`, and a recognized direction exists. Every populated normalized price must equal decimal price × `conversion_multiplier`, where multiplier is 1000 or 1. Other units or unresolved descriptions retain a null normalized price and a flag.
6. **Duplicate acceptance:** remove a row only when its publisher rate identifier and all raw price-defining fields are identical. Report candidate, removed, and retained counts by source file.
7. **Reconciliation acceptance:** for each source file, `raw_rows = clean_rows + quarantined_rows + exact_duplicates_removed`; and `clean_rows = comparison_eligible_rows + retained_noncomparable_rows`. Both equations must balance exactly.
8. **Sample/full-data safeguard:** label every output run as sample or full. Do not allow sample EC2 data to produce final population counts, averages, or effective Reserved rates.

### Small test case

Given a Bedrock service row with `Inference Type="Input tokens priority"`, `Unit="1K tokens"`, `PricePerUnit="0.0002625000"`, nonblank model/region/rate identifier, and valid decimal parsing, the expected output is `token_direction=input`, `pricing_mode=priority`, `conversion_multiplier=1000`, `price_usd_per_1m_tokens=0.2625000`, and `record_status=comparison_eligible`.

Given an otherwise valid row with `Unit="hour"` and `Feature="Provisioned Throughput Inference - 6 months"`, the expected output has `price_usd_per_1m_tokens=null`, `record_status=retained_noncomparable`, and `flag_reason=non_token_unit`.

## Component boundaries

| This component owns | Other components own |
| --- | --- |
| Downloading the four specified raw files, version capture, local raw-data handling, parsing, standardization, validation, and handoff tables | Choosing workload assumptions, acceptable regions/configurations, model-quality and latency evidence, cost scenarios, rankings, recommendations, visualizations, and stakeholder conclusions |
| Preserving Reserved EC2 components and exposing fields necessary to pair them | Selecting a valid pairing method and amortization period for an effective Reserved rate |
| Normalizing valid Bedrock token prices to a common per-1M-token basis while preserving service-mode distinctions | Selecting comparable model versions/tier/mode and applying input/output/cache/batch workload mixes |
| Reporting unavailable/ambiguous records | Deciding whether and how to resolve them with domain or stakeholder evidence |

## Unresolved questions requiring team decision

1. What committed format and location should hold compact cleaned outputs and quality reports (for example, CSV versus Parquet, and directory names)?
2. What stable key and business assumptions should pair EC2 Reserved upfront and hourly components, and what usage horizon should amortize upfront fees?
3. Which EC2 workload constraints and accepted values should define the final comparison filter beyond the documented Linux/shared/used/no-preinstalled-software baseline?
4. What canonical model/version matching rule, if any, is acceptable across the two Bedrock source files and external quality data?
5. Which Bedrock regions, inference modes, service tiers, token categories, and workload token mix are eligible for the final comparison?
6. Should the project use only the current four offers or add EC2 historical versions? Historical analysis is not included in this component's current scope.

## Source documents used

- `README.md`
- `objectives.md`
- `technical.md`
- `data_overview_aws-price-list.md`
- `download_data.py`
