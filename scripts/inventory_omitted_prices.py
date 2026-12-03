"""Inventory explicitly identified uncached text-price candidates, not a complete census.

Snapshot raw fields are verified separately by verify_original_rows.py. This uses
app pairing to identify rows absent from the app; it does not decide whether every
candidate is a distinct, usable product or assert all other omissions are covered.
"""
import json
from pathlib import Path
import pandas as pd
from src.filter import configurations

ROOT = Path(__file__).resolve().parents[1]

def main():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    used = {c[key] for c in configs for key in ('input_source_row_id', 'output_source_row_id')}
    present_models = {c['model'] for c in configs}
    candidate = rows[rows.unit_raw.isin(['1K tokens', '1M tokens']) &
        rows.feature_raw.str.lower().isin(['', 'on-demand inference']) &
        rows.service_tier_raw.str.lower().isin(['', 'standard', 'global-standard']) &
        rows.price_dimension_raw.str.fullmatch(r'(?i)text (?:input|output) tokens?')].copy()
    raw = candidate.raw_attributes.map(json.loads)
    candidate['usage_type'] = raw.map(lambda r: r.get('usageType', ''))
    candidate['term'] = raw.map(lambda r: r.get('TermType', ''))
    candidate['range'] = raw.map(lambda r: (r.get('StartingRange', ''), r.get('EndingRange', '')))
    candidate = candidate[(candidate.term == 'OnDemand') & (candidate['range'] == ('0','Inf')) &
                          ~candidate.usage_type.str.contains('batch|priority|flex|cache', case=False, regex=True)]
    candidate = candidate[~candidate.source_row_id.isin(used)].copy()
    candidate['model_absent_from_all_comparisons'] = ~candidate.model_normalized.isin(present_models)
    cols = ['source_file','original_row_number','model_normalized','region_normalized','price_dimension_raw',
            'feature_raw','service_tier_raw','usage_type','unit_raw','price_per_unit_raw',
            'rate_code','model_absent_from_all_comparisons']
    out = ROOT / 'reports/omitted-text-price-candidates.csv'
    candidate[cols].sort_values(['model_normalized','region_normalized','price_dimension_raw']).to_csv(out, index=False)
    print(f'Unrepresented candidate source price rows: {len(candidate)}')
    print('By model and direction label:')
    print(candidate.groupby(['model_normalized','price_dimension_raw']).size().to_string())
    print('Candidate model labels absent from all comparisons:', ', '.join(sorted(candidate.loc[candidate.model_absent_from_all_comparisons,'model_normalized'].unique())))
    print(f'Row-level detail: {out.relative_to(ROOT)}')
    print('These are candidate source rate rows, not a complete count of valid omitted prices or distinct purchasable configurations.')

if __name__ == '__main__':
    main()
