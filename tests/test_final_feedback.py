import pandas as pd
import pytest
from decimal import Decimal
from streamlit.testing.v1 import AppTest
from src.config import ROOT
from src.filter import configurations, integer, parse_scenarios, provider_label
from src.data import normalize
from conftest import raw_row
from test_filter import pair
from src.filter import evaluate


def test_reported_token_count_models_are_in_snapshot():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    required = [('Haiku 4.5', 'ap-south-1'), ('Haiku 4.5', 'ap-south-2'),
                ('Haiku 4.5', 'ap-southeast-6'), ('Sonnet 4.5', 'ap-southeast-6'),
                ('Sonnet 4.6', 'ap-southeast-6'), ('Opus 4.6', 'ap-southeast-6')]
    for model, region in required:
        assert any(model in c['model'] and c['region'] == region for c in configs), (model, region)


def test_provider_aliases_preserve_other_names():
    assert provider_label('Mistral') == provider_label('Mistral AI') == 'Mistral AI'
    assert provider_label('Kimi AI') == provider_label('Moonshot AI') == 'Moonshot AI'
    assert provider_label('Other provider') == 'Other provider'


def test_marketplace_million_token_price_labels_are_recognized():
    from src.data import normalize
    metadata = {'Version': '1', 'Publication Date': '2026'}
    for direction in ('input', 'output'):
        row = raw_row(serviceName='Test model', Unit='1M tokens',
                      PriceDescription=f'AWS Marketplace software usage|us-east-1|Price per 1 million {direction} tokens')
        record = normalize(row, 'bedrock_foundation_models.csv', metadata, 1)
        assert record['token_direction'] == direction
        assert record['record_status'] == 'comparison_eligible'


def test_marketplace_global_aliases_preserve_scope_and_exclude_long_context():
    metadata = {'Version': '1', 'Publication Date': '2026'}
    for label, direction in [('input_tokens_global_standard', 'input'), ('output_tokens_standard', 'output'),
                             ('Input Token Count (Global)', 'input'), ('Output Token Count (Global)', 'output')]:
        row = raw_row(serviceName='Test model', Unit='1M tokens',
                      PriceDescription=f'AWS Marketplace software usage|us-east-1|{label}')
        record = normalize(row, 'bedrock_foundation_models.csv', metadata, 1)
        assert record['token_direction'] == direction and record['record_status'] == 'comparison_eligible'
        if 'global' in label.lower(): assert record['serving_scope'] == 'global'
    row = raw_row(serviceName='Test model', Unit='1M tokens',
                  PriceDescription='AWS Marketplace software usage|us-east-1|input_tokens_long_ctx_global_standard')
    assert normalize(row, 'bedrock_foundation_models.csv', metadata, 1)['record_status'] != 'comparison_eligible'


def test_region_label_and_mixed_alias_price_pairs():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    for model in ('Claude (Amazon Bedrock Edition)', 'Claude 3 Sonnet (Amazon Bedrock Edition)',
                  'Claude Instant (Amazon Bedrock Edition)'):
        for region in ('ap-northeast-1', 'ap-southeast-1', 'eu-central-1'):
            assert any(c['model'] == model and c['region'] == region and
                       '(' in c['input_price_dimension'] and '(' in c['output_price_dimension'] for c in configs)
    assert any(c['model'] == 'Claude 3.5 Sonnet (Amazon Bedrock Edition)' and c['region'] == 'us-gov-west-1'
               and c['input_usd_per_1m'] == Decimal('3.60') and c['output_usd_per_1m'] == Decimal('18') for c in configs)
    raw = raw_row(serviceName='Test', Unit='1M tokens',
                  PriceDescription='AWS Marketplace software usage|us-east-1|Million Input Tokens (eu-central-1)')
    record = normalize(raw, 'bedrock_foundation_models.csv', {'Version':'1','Publication Date':'2026'}, 1)
    assert record['token_direction'] == 'unknown'


def test_cheapest_first_with_distinct_prices():
    cheap, expensive = pair('Cheap'), pair('Expensive')
    for row in expensive:
        row['price_usd_per_1m_tokens'] = str(Decimal(row['price_usd_per_1m_tokens']) * 2)
    result = evaluate(pd.DataFrame(expensive + cheap), ['us-east-1'])
    assert [(r['model'], r['monthly_cost_usd']) for r in result.rows] == [('Cheap', Decimal('4')), ('Expensive', Decimal('8'))]


def test_region_filter_excludes_other_regions():
    rows = pair('East') + pair('West', **{'Region Code': 'us-west-2'})
    result = evaluate(pd.DataFrame(rows), ['us-east-1'])
    assert [r['model'] for r in result.rows] == ['East']


def test_regional_cris_prices_are_available_in_all_18_regions():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    selected = [c for c in configs if 'Claude Sonnet 4.6' in c['model'] and c['serving_scope'] == 'regional CRIS']
    assert len(selected) == len({c['region'] for c in selected}) == 18
    assert all(c['input_usd_per_1m'] == Decimal('3.30') and c['output_usd_per_1m'] == Decimal('16.50') for c in selected)


def test_nova_text_rates_distinguish_global_direct_and_batch():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    counts = {'Nova 2.0 Omni': 32, 'Nova 2.0 Pro': 31, 'Nova Sonic': 3, 'Nova Sonic 2.0': 4}
    for model, count in counts.items():
        assert sum(c['model'] == model for c in configs) == count
    pro = [c for c in configs if c['model'] == 'Nova 2.0 Pro' and c['region'] == 'us-east-1']
    assert {(c['serving_scope'], c['input_usd_per_1m'], c['output_usd_per_1m']) for c in pro} == {
        ('global', Decimal('1.25'), Decimal('10')), ('unspecified', Decimal('1.375'), Decimal('11'))}
    used = {c[k] for c in configs for k in ('input_source_row_id', 'output_source_row_id')}
    batch = rows[rows.raw_attributes.str.contains('Nova2.0Pro-text-input-tokens-cross-region-global-batch', regex=False)]
    assert len(batch) > 0 and not set(batch.source_row_id) & used
    bad = raw_row(**{'Inference Type': 'Text Input Token', 'usageType': 'X-text-output-tokens'})
    assert normalize(bad, 'bedrock_service_all.csv', {'Version': '1', 'Publication Date': '2026'}, 1)['token_direction'] == 'unknown'


def test_nova_lite_global_rates_do_not_include_batch():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    selected = [c for c in configs if c['model'] == 'Nova 2.0 Lite' and c['serving_scope'] == 'global']
    assert len(selected) == 26
    used = {c[k] for c in selected for k in ('input_source_row_id', 'output_source_row_id')}
    batch = rows[rows.raw_attributes.str.contains('Nova2.0Lite-input-tokens-cross-region-global-batch', regex=False)]
    assert len(batch) > 0 and not set(batch.source_row_id) & used


def test_titan_blank_model_fields_pair_only_exact_usage_type():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    counts = {'TitanTextG1-Express (AWS usage type)': 12,
              'TitanTextG1-Lite (AWS usage type)': 9,
              'TitanText-Premier (AWS usage type)': 1}
    for model, count in counts.items():
        assert sum(c['model'] == model for c in configs) == count
    raw = raw_row(Model='', **{'Inference Type': 'Input tokens', 'usageType': 'USE1-TitanEmbeddingV2-Text-input-tokens'})
    record = normalize(raw, 'bedrock_service_all.csv', {'Version': '1', 'Publication Date': '2026'}, 1)
    assert record['model_normalized'] == '' and 'missing_model' in record['flag_reason']


def test_blank_dimension_mantle_rates_preserve_tier_and_exclude_long_context():
    rows = pd.read_parquet(ROOT / 'data/snapshot/bedrock_prices.parquet')
    configs, _ = configurations(rows)
    used = {c[k] for c in configs for k in ('input_source_row_id', 'output_source_row_id')}
    import json
    candidates = rows[rows.price_dimension_raw.eq('') & rows.unit_raw.isin(['1K tokens', '1M tokens'])].copy()
    candidates['usage'] = candidates.raw_attributes.map(lambda r: json.loads(r).get('usageType', ''))
    names = ['openai.gpt-5.4','openai.gpt-5.6-luna','openai.gpt-5.6-terra','xai.grok-4.3','xai.grok-4.6']
    candidates = candidates[candidates.model_normalized.isin(names) & candidates.usage.str.contains(r'-mantle-(?:input|output)-tokens-(?:global-)?standard$', case=False, regex=True)]
    assert len(candidates) == 162 and set(candidates.source_row_id).issubset(used)
    long_rows = rows[rows.price_dimension_raw.eq('') & rows.model_normalized.isin(names) & rows.raw_attributes.str.contains('-tokens-long-ctx-standard', regex=False) & ~rows.raw_attributes.str.contains('-cache-read-tokens-long-ctx-standard', regex=False)]
    assert len(long_rows) == 4 and not (set(long_rows.source_row_id) & used)
    invalid = raw_row(Model='xai.grok-4.6', **{'Inference Type':'', 'usageType':'USE1-xai.grok-4.6-mantle-input-tokens-global-standard', 'service_tier':'standard'})
    assert normalize(invalid, 'bedrock_service_all.csv', {'Version':'1', 'Publication Date':'2026'}, 1)['token_direction'] == 'unknown'


def test_scenario_input_rejects_ambiguous_and_blank_items():
    assert parse_scenarios('500, 1000, 2000') == [500, 1000, 2000]
    for value in ('500,', '10,000, 50,000, 100,000', '500,,1000'):
        with pytest.raises(ValueError): parse_scenarios(value)
    with pytest.raises(ValueError, match='maximum'): integer('1e30', 'Requests')


def test_invalid_sensitivity_keeps_compare_and_extremes_show_message():
    app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=30).run()
    app.text_input[4].set_value('500,').run()
    assert not app.exception and len(app.dataframe) >= 1
    assert any('item 2' in error.value for error in app.error)
    app.text_input[4].set_value('10,000, 50,000, 100,000').run()
    assert not app.exception and len(app.dataframe) >= 1
    assert any('thousands separators' in error.value for error in app.error)
    app.text_input[2].set_value('1000000000000000000000000000000').run()
    assert not app.exception and any('maximum' in error.value for error in app.error)
