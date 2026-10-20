# Bedrock Tool — Design Trade-offs

Discussion notes based on the team's current `00-vision.md` and `one-shot-prompt.md`. Use these comparisons to develop your own design analysis.

## 1. Clear pieces

Does each piece do one job that can be built and checked alone?

| Option | Gains | Costs |
| --- | --- | --- |
| One script handles everything | Quick to write and useful for an early prototype | Changes can affect unrelated behavior; pieces cannot be checked independently |
| Separate preparation, loading, filtering, views, and setup | Each piece has a clear responsibility and can be checked with a small fixture | More files and explicit agreements about what passes between pieces |

The current design chooses separate pieces. Filter has the broadest responsibility, so matching, pricing, and budget filtering should have independent checks.

## 2. Simple connections

What does each piece receive and return, and what must it never touch?

| Option | Gains | Costs |
| --- | --- | --- |
| Pieces share global state and access files directly | Less initial interface code | Hidden dependencies; difficult to reproduce failures or test pieces alone |
| Pieces receive explicit inputs and return defined outputs | Connections are visible; pieces can be tested or replaced independently | The team must maintain consistent field names, types, and units |

| Piece | Receives | Returns | Must never touch |
| --- | --- | --- | --- |
| Data | Raw CSVs and source metadata | Clean Parquet, quality reports, provenance, manifest | UI selections and budget decisions |
| Loader | Manifest, regions, requested columns | Bounded price rows and provenance | Downloading, cleaning, pricing, or UI rendering |
| Filter | Loaded rows, workload inputs, regions, budget | Matched configurations, costs, filtered results, scenario costs | Files, downloads, or UI rendering |
| Views | Priced results, scenario series, metadata | Tables, chart, messages | Recalculating prices or changing filters |
| Setup | Configuration and user inputs | Validated state and calls to the other pieces | Reimplementing cleaning or pricing rules |

The current design uses explicit handoffs. One important boundary: an empty region selection means no matches in the UI but all regions to Loader. Setup must prevent that empty request from reaching Loader.

## 3. Local changes

When something likely changes, how many places change?

| Option | Gains | Costs |
| --- | --- | --- |
| Each screen implements its own calculations and defaults | Screens can initially be developed independently | A formula change requires several edits and risks inconsistent results |
| Centralize pricing in Filter and defaults in Setup | Common changes have one owner; Compare and Sensitivity remain consistent | Both views depend on the shared contracts; broader features still require coordination |

The current design centralizes calculations. Changing the cost formula should affect Filter; changing chart appearance should affect Views. Adding a pricing mode may require changes across Data, Filter, and Setup because it changes behavior across the workflow.

## 4. Real-world operation

Does the tool stay fast and fit in memory at the data's real size?

| Option | Gains | Costs |
| --- | --- | --- |
| Read and process CSVs on every interaction | Simple implementation; little cache management | Repeated parsing slows interactions and creates unnecessary work |
| Prepare Parquet once, load selected data, and cache bounded slices | Faster repeated interactions and controlled loading | Preparation, cache invalidation, and dataset versions add complexity |

The current design chooses prepared data and caching. The supplied Bedrock tables contain 17,326 rate rows in total, so this is a manageable starting scope. However, actual response time and peak memory still need measurement. A row-count limit alone does not guarantee a memory limit, since row width and cached copies also matter. For a small dataset, the extra infrastructure may cost more development effort than it saves initially.

## Open question

Would you keep matching and cost calculation inside Filter, or make pricing a separate piece? What likely future change would justify the extra interface?
