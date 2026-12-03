"""Review potentially omitted text rate rows; counts are candidates, not certified omissions."""
import json
from pathlib import Path
import pandas as pd
from src.filter import configurations

ROOT = Path(__file__).resolve().parents[1]

def main():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    used = {c[k] for c in configs for k in ('input_source_row_id', 'output_source_row_id')}
    models = {c['model'] for c in configs}
    mask = (~rows.source_row_id.isin(used) & rows.unit_raw.isin(['1K tokens', '1M tokens']) &
            rows.feature_raw.str.lower().isin(['', 'on-demand inference']) &
            rows.service_tier_raw.str.lower().isin(['', 'standard', 'global-standard']) &
            rows.price_dimension_raw.str.contains(r'input|output|response', case=False, regex=True, na=False) &
            ~rows.price_dimension_raw.str.contains(r'batch|priority|flex|cache|audio|video|image|embedding|speech', case=False, regex=True, na=False))
    candidates = rows[mask].copy()
    original = candidates.raw_attributes.map(json.loads)
    candidates['usage_type'] = original.map(lambda r: r.get('usageType', ''))
    candidates['term'] = original.map(lambda r: r.get('TermType', ''))
    candidates['price_range'] = original.map(lambda r: f"{r.get('StartingRange','')}:{r.get('EndingRange','')}")
    candidates = candidates[(candidates.term == 'OnDemand') & (candidates.price_range == '0:Inf') &
        ~candidates.usage_type.str.contains('batch|priority|flex|cache', case=False, regex=True)]
    candidates['model_in_app'] = candidates.model_normalized.isin(models)
    candidates['review_status'] = 'Needs source and context review'
    cols = ['source_file','original_row_number','model_normalized','region_normalized','price_dimension_raw',
            'unit_raw','price_per_unit_raw','feature_raw','service_tier_raw','usage_type','rate_code','model_in_app','flag_reason','review_status']
    dest = ROOT / 'reports/remaining-price-candidates.csv'
    candidates[cols].sort_values(['model_normalized','region_normalized','price_dimension_raw']).to_csv(dest,index=False)
    missing = sorted(set(candidates.loc[~candidates.model_in_app,'model_normalized']) - {''})
    print(f'{len(candidates)} candidate rate rows; {len(missing)} named labels absent from the app; {sum(candidates.model_normalized == "")} rows have a blank model label.')
    print('Labels absent:', ', '.join(missing))
    print('By source label:')
    print(candidates.groupby(['source_file','price_dimension_raw']).size().to_string())
    print(f'Full row list: {dest.relative_to(ROOT)}')
    print('Candidates include unpaired, long-context, and potentially non-text offers; this is NOT a count of confirmed valid omissions or an exhaustive census.')

if __name__ == '__main__':
    main()
