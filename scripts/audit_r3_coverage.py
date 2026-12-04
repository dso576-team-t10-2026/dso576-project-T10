"""Reconcile reviewed R3 rate candidates against the prepared original AWS rows.

Counts source rate rows, not models or purchasable configurations. Scope is
on-demand, uncached text input/output token rates; special latency, embeddings
and video inputs are separately reported. Re-run the other inventories first.
"""
import json
from pathlib import Path
import pandas as pd
from src.filter import configurations

ROOT = Path(__file__).resolve().parents[1]

def main():
    raw = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(raw)
    used = {c[k] for c in configs for k in ('input_source_row_id', 'output_source_row_id')}
    models = {c['model'] for c in configs}
    groups = pd.read_csv(ROOT / 'reports/price-review-groups.csv', keep_default_na=False)
    blank = pd.read_csv(ROOT / 'reports/blank-dimension-candidates.csv', keep_default_na=False)
    records = []
    category_map = {'long-context text rate': 'in-scope long-context rate',
        'unpaired Amazon input; output review needed': 'in-scope unpaired input rate',
        'Cohere embedding input': 'outside scope: embedding',
        'Titan embedding input': 'outside scope: embedding',
        'Pegasus output; source input priced by video seconds': 'outside scope: video model',
        'latency-optimized price; scope review needed': 'outside scope: latency-optimized'}
    for row in groups.to_dict('records'):
        if row['review_group'] not in category_map:
            raise ValueError('Review new candidate group: ' + row['review_group'])
        records.append((row['source_file'], str(row['original_row_number']), category_map[row['review_group']]))
    for row in blank[blank.long_context].to_dict('records'):
        records.append((row['source_file'], str(row['original_row_number']), 'in-scope long-context rate'))
    # Six additional embedding rates use a generic dimension without "input".
    extra = raw[(raw.price_dimension_raw.str.lower() == 'price per 1 million tokens') &
                raw.model_normalized.str.lower().str.contains('cohere embed', regex=False)]
    records.extend((r.source_file, str(r.original_row_number), 'outside scope: embedding') for r in extra.itertuples())
    keys = {(a, b) for a, b, _ in records}
    if len(keys) != len(records): raise ValueError('Candidate records overlap')
    # Independently screen all unused flat on-demand token rows, including
    # dimensions without input/output words. Fail rather than silently drop a
    # new text-like spelling; modality and special-mode rows are excluded here.
    attrs = raw.raw_attributes.map(json.loads)
    eligible = attrs.map(lambda a: a.get('TermType') == 'OnDemand' and a.get('StartingRange') == '0' and a.get('EndingRange') == 'Inf')
    usage = attrs.map(lambda a: a.get('usageType', ''))
    text = raw.price_dimension_raw + ' ' + usage
    screen = raw[(~raw.source_row_id.isin(used)) & raw.unit_raw.isin(['1M tokens', '1K tokens']) & eligible &
        raw.feature_raw.str.lower().isin(['', 'on-demand inference']) &
        raw.service_tier_raw.str.lower().isin(['', 'standard', 'global-standard']) &
        ~text.str.contains('cache|batch|priority|flex|audio|image|video|speech|embedding|embed|latency', case=False, regex=True)]
    unseen = {(r.source_file, str(r.original_row_number)) for r in screen.itertuples()} - keys
    if unseen: raise ValueError('Unreviewed text-like source rows: ' + repr(sorted(unseen)))
    indexed = raw.set_index(['source_file','original_row_number'])
    if not indexed.index.is_unique: raise ValueError('Duplicate original source row identifier')
    output = []
    for file, number, group in records:
        row = indexed.loc[(file, number)]
        if row.source_row_id in used: raise ValueError('Candidate already represented')
        attrs = json.loads(row.raw_attributes)
        output.append({'source_file': file, 'original_row_number': number,
            'model': row.model_normalized, 'region': row.region_normalized,
            'dimension': row.price_dimension_raw, 'usage_type': attrs.get('usageType',''),
            'rate_code': row.rate_code, 'model_label_in_comparison': row.model_normalized in models,
            'review': group})
    result = pd.DataFrame(output)
    # For the 13 unpaired source inputs, verify there is no matching standard
    # output record with the same source model and region in this snapshot.
    unmatched = result[result.review == 'in-scope unpaired input rate']
    for row in unmatched.itertuples():
        matches = raw[(raw.source_file == row.source_file) & (raw.model_normalized == row.model) &
            (raw.region_normalized == row.region) & (raw.feature_raw.str.lower() == 'on-demand inference') &
            (raw.service_tier_raw.str.lower().isin(['','standard','global-standard'])) &
            (raw.token_direction == 'output') & (raw.pricing_mode == 'standard') & (raw.cache_status == 'uncached')]
        if not matches.empty: raise ValueError('Check possible output match for ' + row.model + ' ' + row.region)
    counts = result.review.value_counts().sort_index().to_dict()
    absent = sorted(set(result.loc[result.review.str.startswith('in-scope') & ~result.model_label_in_comparison, 'model']))
    if counts != {'in-scope long-context rate':154, 'in-scope unpaired input rate':13,
        'outside scope: embedding':95, 'outside scope: latency-optimized':6, 'outside scope: video model':77}:
        raise ValueError('Counts changed; review the inventory: ' + repr(counts))
    result.sort_values(['review','model','region','source_file','original_row_number']).to_csv(ROOT/'reports/r3-reviewed-price-rows.csv',index=False)
    summary = {'snapshot_revision':json.loads((ROOT/'data/snapshot/manifest.json').read_text())['dataset_revision'],
        'rate_rows_by_review':counts, 'screened_text_like_unused_rows':len(screen), 'unreviewed_text_like_rows':len(unseen), 'in_scope_rate_rows':167,
        'in_scope_rate_rows_for_labels_absent_from_comparison':int((result.review.str.startswith('in-scope') & ~result.model_label_in_comparison).sum()),
        'in_scope_rate_rows_for_labels_present_in_comparison':int((result.review.str.startswith('in-scope') & result.model_label_in_comparison).sum()),
        'absent_source_model_labels':absent,
        'unit':'AWS source rate rows; not unique model families or complete input/output configurations',
        'limitation':'Counts cover the reviewed inventories and matching generic embedding dimensions, not a proof that no other source label is omitted.'}
    (ROOT/'reports/r3-coverage-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__ == '__main__': main()
