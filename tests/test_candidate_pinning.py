"""Protect user-selected configurations and their exact volume projections (O5/CR-05)."""
from copy import deepcopy
from decimal import Decimal
from pathlib import Path
import json

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from src import filter as pricing
from src.config import MANIFEST
from src.loader import LoadRequest, load_slice
from test_filter import pair


APP = Path(__file__).resolve().parents[1] / 'app.py'
PIN_LABEL = 'Pin configurations for Sensitivity'


def synthetic_result():
    rows = []
    for number in range(1, 13):
        records = pair(f'Candidate {number}')
        records[0]['price_usd_per_1m_tokens'] = str(number)
        records[1]['price_usd_per_1m_tokens'] = str(3 * number)
        rows.extend(records)
    return pricing.evaluate(pd.DataFrame(rows), ['us-east-1'], budget='48')


def real_result(regions=('us-east-1',)):
    loaded = load_slice(MANIFEST, LoadRequest('bedrock', tuple(regions), pricing.COLUMNS))
    return pricing.evaluate(loaded.rows, list(regions))


def pin_control(app):
    matches = [widget for widget in app.multiselect if widget.label == PIN_LABEL]
    assert len(matches) == 1, 'Compare must let users pin configurations for Sensitivity'
    return matches[0]


def scenario_table(app):
    matches = [table.value for table in app.dataframe
               if 'Exact monthly USD' in table.value.columns]
    assert len(matches) == 1
    return matches[0]


def test_pinned_candidate_outside_cheapest_ten_has_exact_costs():
    result = synthetic_result()
    candidate = result.rows[11]
    assert candidate['configuration_id'] not in {s['configuration_id'] for s in result.scenarios}
    before = deepcopy(result)
    series = pricing.pinned_scenarios(result, [candidate['configuration_id']])
    assert {s['configuration_id'] for s in series} == {candidate['configuration_id']}
    assert [s['requests'] for s in series] == [500, 1000, 2000]
    assert [s['monthly_cost_usd'] for s in series] == [Decimal('24'), Decimal('48'), Decimal('96')]
    assert [s['difference_usd'] for s in series] == [Decimal('-24'), Decimal('0'), Decimal('48')]
    assert [s['is_base_case'] for s in series] == [False, True, False]
    assert [s['over_budget'] for s in series] == [False, False, True]
    assert result == before


def test_no_pins_preserves_default_and_duplicate_pins_do_not_duplicate_lines():
    result = synthetic_result()
    assert pricing.pinned_scenarios(result, []) == result.scenarios
    first = result.rows[0]['configuration_id']
    last = result.rows[-1]['configuration_id']
    series = pricing.pinned_scenarios(result, [last, first, last])
    assert len(series) == 6
    assert [series[0]['configuration_id'], series[3]['configuration_id']] == [last, first]


def test_unknown_pin_cannot_bypass_current_filters():
    with pytest.raises(ValueError, match='current shortlist'):
        pricing.pinned_scenarios(synthetic_result(), ['outside-current-shortlist'])


def test_pin_limit_is_enforced_without_silently_truncating():
    result = synthetic_result()
    with pytest.raises(ValueError, match='at most 10'):
        pricing.pinned_scenarios(result, [c['configuration_id'] for c in result.rows[:11]])


def test_empty_shortlist_has_no_default_series():
    result = pricing.evaluate(pd.DataFrame(pair()), ['us-east-1'], budget='0')
    assert pricing.pinned_scenarios(result, []) == []


def test_compare_can_pin_outside_top_ten_and_clear_back_to_default():
    result = real_result()
    target = result.rows[10]
    app = AppTest.from_file(APP, default_timeout=60).run()
    assert not app.exception
    assert len(scenario_table(app)) == 30
    pin_control(app).set_value([target['configuration_id']]).run()
    assert not app.exception
    table = scenario_table(app)
    assert len(table) == 3
    assert table['Configuration'].str.contains(target['configuration_id'][:6], regex=False).all()
    assert [Decimal(value.removeprefix('$')) for value in table['Exact monthly USD']] == [
        Decimal('.135'), Decimal('.27'), Decimal('.54')]
    assert int(app.metric[0].value) == result.total
    assert any('1 pinned configuration' in caption.value for caption in app.caption)
    chart = json.loads(app.get('plotly_chart')[0].proto.spec)
    assert len(chart['data']) == 1
    assert target['configuration_id'][:6] in chart['data'][0]['name']
    pin_control(app).set_value([]).run()
    assert not app.exception
    assert len(scenario_table(app)) == 30
    assert any('Lowest-cost 10 configurations' in caption.value for caption in app.caption)


def test_same_model_pricing_contexts_remain_separate_chart_lines():
    result = real_result()
    first = result.rows[0]
    second = next(c for c in result.rows if c['model'] == first['model']
                  and c['configuration_id'] != first['configuration_id'])
    app = AppTest.from_file(APP, default_timeout=60).run()
    pin_control(app).set_value([first['configuration_id'], second['configuration_id']]).run()
    assert not app.exception
    assert len(scenario_table(app)) == 6
    assert scenario_table(app)['Configuration'].nunique() == 2
    chart = json.loads(app.get('plotly_chart')[0].proto.spec)
    assert len(chart['data']) == 2
    assert chart['data'][0]['name'] != chart['data'][1]['name']


def test_pins_survive_compare_pagination_and_workload_changes():
    target = real_result().rows[60]
    app = AppTest.from_file(APP, default_timeout=60).run()
    pin_control(app).set_value([target['configuration_id']]).run()
    app.number_input[0].set_value(2).run()
    assert not app.exception
    assert pin_control(app).value == [target['configuration_id']]
    assert scenario_table(app)['Configuration'].str.contains(target['configuration_id'][:6], regex=False).all()
    app.text_input[0].set_value('2000')
    app.text_input[2].set_value('1500').run()
    assert not app.exception
    assert pin_control(app).value == [target['configuration_id']]
    assert 1500 in scenario_table(app)['Requests/month'].tolist()


def test_filter_changes_remove_only_ineligible_pins_and_empty_results_clear_them():
    combined = real_result(('us-east-1', 'eu-west-1'))
    east = next(c for c in combined.rows if c['region'] == 'us-east-1')
    ireland = next(c for c in combined.rows if c['region'] == 'eu-west-1')
    app = AppTest.from_file(APP, default_timeout=60).run()
    app.multiselect[0].set_value(['us-east-1', 'eu-west-1']).run()
    pin_control(app).set_value([east['configuration_id'], ireland['configuration_id']]).run()
    app.multiselect[0].set_value(['us-east-1']).run()
    assert not app.exception
    assert pin_control(app).value == [east['configuration_id']]
    assert len(scenario_table(app)) == 3
    assert any('Removed 1 pinned configuration' in message.value for message in app.info)
    app.text_input[3].set_value('0.05').run()
    assert not app.exception and not app.dataframe
    app.text_input[3].set_value('').run()
    assert not app.exception
    assert pin_control(app).value == []
    assert len(scenario_table(app)) == 30
    pin_control(app).set_value([east['configuration_id']]).run()
    app.multiselect[0].set_value([]).run()
    app.multiselect[0].set_value(['us-east-1']).run()
    assert not app.exception
    assert pin_control(app).value == []
