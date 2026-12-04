"""Summarize identified portions of the current candidate inventory.

Run the original-row verification and inventory first. Categories are based on
publisher price labels/model and usage-type strings, not a complete audit of
all omitted standard text rates. Check every remaining record before calling
this a complete count.
"""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main():
    path = ROOT / 'reports/remaining-price-candidates.csv'
    rows = pd.read_csv(path, keep_default_na=False)
    dim = rows.price_dimension_raw.str.lower()
    model = rows.model_normalized.str.lower()
    usage = rows.usage_type.str.lower()
    long_context = dim.str.contains(r'long.context|long_ctx', regex=True)
    titan_text = model.eq('') & usage.str.fullmatch(r'[^-]+-(titantextg1-express|titantextg1-lite|titantext-premier)-(input|output)-tokens')
    titan_embedding = model.eq('') & usage.str.contains(r'titanembedding', regex=True)
    cohere_embedding = model.str.contains('cohere embed', regex=False)
    video_output = model.str.contains('twelvelabs pegasus', regex=False)
    remaining = ~(long_context | titan_text | titan_embedding | cohere_embedding | video_output)
    region_label = remaining & rows.price_dimension_raw.str.contains(r'\((?:ap-northeast-1|ap-southeast-1|eu-central-1\s*)\)', case=False, regex=True)
    latency = remaining & rows.price_dimension_raw.str.contains('Latency Optimized', case=False, regex=False)
    amazon_input = remaining & rows.source_file.eq('bedrock_service_all.csv')
    mixed_labels = remaining & model.str.contains('claude 3.5 sonnet', regex=False) & rows.region_normalized.eq('us-gov-west-1')
    checks = [long_context, titan_text, titan_embedding, cohere_embedding, video_output, region_label, latency, amazon_input, mixed_labels]
    if any(((sum(int(mask.iloc[i]) for mask in checks)) > 1) for i in range(len(rows))):
        raise ValueError('Overlapping review groups need a manual decision')
    categories = pd.Series('unclassified', index=rows.index)
    for mask, category in [(long_context,'long-context text rate'), (titan_text,'Titan text rate; model field blank'),
                           (titan_embedding,'Titan embedding input'), (cohere_embedding,'Cohere embedding input'),
                           (video_output,'Pegasus output; source input priced by video seconds'),
                           (region_label,'regional label on text-price pair'),
                           (latency,'latency-optimized price; scope review needed'),
                           (amazon_input,'unpaired Amazon input; output review needed'),
                           (mixed_labels,'mixed-label Claude pair; review needed')]:
        categories.loc[mask] = category
    rows['review_group'] = categories
    result = {'snapshot_revision': json.loads((ROOT/'data/snapshot/manifest.json').read_text())['dataset_revision'],
              'candidate_rate_rows': len(rows), 'groups': {str(k):int(v) for k,v in categories.value_counts().sort_index().items()},
              'scope': 'Candidate source rate rows; classification is partial, not a complete count of valid omitted prices.'}
    out = ROOT/'reports/price-review-groups.csv'
    rows.to_csv(out,index=False)
    print(json.dumps(result,indent=2));print('Record-level groups:',out.relative_to(ROOT))

if __name__ == '__main__': main()
