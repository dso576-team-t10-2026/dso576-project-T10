"""R3.1: recover exact text-token aliases without admitting other dimensions."""
import json
from decimal import Decimal
from pathlib import Path

import pandas as pd
import pytest

from conftest import raw_row
from src.data import normalize
from src.filter import evaluate
from src.setup import run_comparison


SNAPSHOT = Path(__file__).resolve().parents[1] / 'data' / 'snapshot'
CASES = [
    ('Claude Haiku 4.5', 'ap-south-1', '1.1', '5.5', '6.6'),
    ('Claude Haiku 4.5', 'ap-south-2', '1.1', '5.5', '6.6'),
    ('Claude Haiku 4.5', 'ap-southeast-6', '1.1', '5.5', '6.6'),
    ('Claude Sonnet 4.5', 'ap-southeast-6', '3.3', '16.5', '19.8'),
    ('Claude Sonnet 4.6', 'ap-southeast-6', '3.3', '16.5', '19.8'),
    ('Claude Opus 4.6', 'ap-southeast-6', '5.5', '27.5', '33'),
]


@pytest.mark.parametrize('model,region,input_rate,output_rate,monthly', CASES)
def test_original_count_label_pair_is_normalized_and_priced(model, region, input_rate, output_rate, monthly):
    # Preserved original publisher fields, rather than already-normalized directions.
    stored = pd.read_parquet(SNAPSHOT / 'bedrock_prices.parquet')
    label = model + ' (Amazon Bedrock Edition)'
    pair = stored[(stored.model_normalized == label) & (stored.region_normalized == region)
                  & stored.price_dimension_raw.isin(['Input Token Count', 'Output Token Count'])]
    assert len(pair) == 2
    rows = [normalize(json.loads(row.raw_attributes), row.source_file,
                      {'Version': row.offer_version, 'Publication Date': row.publication_date},
                      int(row.original_row_number)) for row in pair.itertuples()]
    assert {row['record_status'] for row in rows} == {'comparison_eligible'}
    assert {row['token_direction'] for row in rows} == {'input', 'output'}
    result = evaluate(pd.DataFrame(rows), [region], input_tokens=1000, output_tokens=1000, requests=1000)
    assert result.total == 1
    configuration = result.rows[0]
    assert (configuration['model'], configuration['region']) == (label, region)
    assert configuration['input_usd_per_1m'] == Decimal(input_rate)
    assert configuration['output_usd_per_1m'] == Decimal(output_rate)
    # One million input and one million output tokens: the two rates simply add.
    assert configuration['monthly_cost_usd'] == Decimal(monthly)


@pytest.mark.parametrize('model,region,input_rate,output_rate,monthly', CASES)
def test_committed_snapshot_lists_the_affected_model_and_region(model, region, input_rate, output_rate, monthly):
    stored = pd.read_parquet(SNAPSHOT / 'bedrock_prices.parquet')
    pair = stored[(stored.model_normalized == model + ' (Amazon Bedrock Edition)')
                  & (stored.region_normalized == region)
                  & stored.price_dimension_raw.isin(['Input Token Count', 'Output Token Count'])]
    assert len(pair) == 2
    ids = dict(zip(pair.price_dimension_raw, pair.source_row_id))
    _, result = run_comparison(SNAPSHOT / 'manifest.json', [region],
                              dict(input_tokens=1000, output_tokens=1000, requests=1000))
    matches = [row for row in result.rows if row['model'] == model + ' (Amazon Bedrock Edition)'
               and row['input_source_row_id'] == ids['Input Token Count']
               and row['output_source_row_id'] == ids['Output Token Count']]
    assert len(matches) == 1
    assert matches[0]['region'] == region
    assert matches[0]['input_usd_per_1m'] == Decimal(input_rate)
    assert matches[0]['output_usd_per_1m'] == Decimal(output_rate)
    assert matches[0]['monthly_cost_usd'] == Decimal(monthly)


@pytest.mark.parametrize('dimension', [
    'Input Image Token Count', 'Output Video Token Count', 'Cache Read Input Token Count',
    'Input Token Count (Batch)', 'Input Token Count Global', 'Input Token Counts',
])
def test_other_count_dimensions_remain_unrecognized(dimension):
    raw = raw_row(serviceName='Example', Unit='1M tokens',
                  PriceDescription='AWS Marketplace software usage|us-east-1|' + dimension)
    row = normalize(raw, 'bedrock_foundation_models.csv',
                    {'Version': 'v1', 'Publication Date': '2026-10-01'}, 1)
    assert row['token_direction'] == 'unknown'
    assert row['record_status'] == 'retained_noncomparable'
    assert 'unrecognized_dimension' in row['flag_reason']


def test_equal_price_count_and_standard_pairs_remain_separate():
    rows = []
    for family, dimensions in [('count', ('Input Token Count', 'Output Token Count')),
                               ('standard', ('Input Tokens - Standard', 'Output Tokens - Standard'))]:
        for dimension, rate in zip(dimensions, ('1.1', '5.5')):
            raw = raw_row(serviceName='Example', Unit='1M tokens', PricePerUnit=rate,
                          SKU=family + dimension, RateCode=family + dimension,
                          PriceDescription='AWS Marketplace software usage|us-east-1|' + dimension)
            rows.append(normalize(raw, 'bedrock_foundation_models.csv',
                                  {'Version': 'v1', 'Publication Date': '2026-10-01'}, len(rows) + 1))
    frame = pd.DataFrame(rows)
    result = evaluate(frame, ['us-east-1'])
    assert result.total == 2
    assert len({row['configuration_id'] for row in result.rows}) == 2
    assert {row['monthly_cost_usd'] for row in result.rows} == {Decimal('6.6')}
    assert {(row['input_rate_code'], row['output_rate_code']) for row in result.rows} == {
        ('countInput Token Count', 'countOutput Token Count'),
        ('standardInput Tokens - Standard', 'standardOutput Tokens - Standard')}
    standard_only = evaluate(frame[frame.rate_code.str.startswith('standard')], ['us-east-1'])
    assert standard_only.rows[0]['configuration_id'] in {row['configuration_id'] for row in result.rows}


def test_conflicting_rows_within_count_family_still_block_comparison():
    rows = []
    for dimension, rate, code in [('Input Token Count', '1.1', 'input'),
                                  ('Input Token Count', '2.2', 'conflict'),
                                  ('Output Token Count', '5.5', 'output')]:
        raw = raw_row(serviceName='Example', Unit='1M tokens', PricePerUnit=rate, SKU=code, RateCode=code,
                      PriceDescription='AWS Marketplace software usage|us-east-1|' + dimension)
        rows.append(normalize(raw, 'bedrock_foundation_models.csv',
                              {'Version': 'v1', 'Publication Date': '2026-10-01'}, len(rows) + 1))
    result = evaluate(pd.DataFrame(rows), ['us-east-1'])
    assert result.total == 0
    assert result.excluded['ambiguous_configurations'] == 1
