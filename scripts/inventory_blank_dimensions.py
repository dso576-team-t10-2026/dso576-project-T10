"""Find additional possible omitted rates whose inference dimension is blank.

Review list only: usage types may describe different serving contexts or price
conditions. No claim is made that every row is a valid, pairable omission.
"""
import json
from pathlib import Path
import pandas as pd
from src.filter import configurations

ROOT = Path(__file__).resolve().parents[1]
rows = pd.read_parquet(ROOT/'data/snapshot/bedrock_prices.parquet')
configs, _ = configurations(rows)
used = {c[k] for c in configs for k in ('input_source_row_id', 'output_source_row_id')}
rows = rows[rows.price_dimension_raw.eq('') & rows.unit_raw.isin(['1K tokens','1M tokens'])].copy()
rows['usage_type'] = rows.raw_attributes.map(lambda value: json.loads(value).get('usageType', ''))
rows = rows[rows.usage_type.str.contains('input|output', case=False, regex=True) &
            ~rows.usage_type.str.contains('cache|batch|priority|flex|audio|image|video|speech|embedding', case=False, regex=True)]
rows['represented_in_comparison'] = rows.source_row_id.isin(used)
rows['long_context'] = rows.usage_type.str.contains('long-ctx',case=False,regex=False)
cols=['source_file','original_row_number','model_normalized','region_normalized','unit_raw','price_per_unit_raw','feature_raw','service_tier_raw','usage_type','rate_code','long_context','represented_in_comparison']
path=ROOT/'reports/blank-dimension-candidates.csv';rows[cols].sort_values(cols[:4]).to_csv(path,index=False)
print('Blank-dimension candidate rate rows:',len(rows));print(rows.groupby(['model_normalized','long_context']).size().to_string())
print('Represented:', rows.represented_in_comparison.sum(), '; not represented:', (~rows.represented_in_comparison).sum())
print('These are candidates requiring source/context review, not a verified omission count.')
