"""Decision-focused checks added by Team T10 beyond the imported starting suite."""
import json
from decimal import Decimal
from pathlib import Path
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest
from src.filter import evaluate, output_scenarios, configuration_label
from test_filter import pair


def example():
    return evaluate(pd.DataFrame(pair()), ['us-east-1']).rows[0]


def test_base_volume_is_kept_without_reapplying_budget():
    result = evaluate(pd.DataFrame(pair()), ['us-east-1'], requests=1500, budget='6', scenarios=[500,2000])
    assert [s['requests'] for s in result.scenarios] == [500,1500,2000]
    assert [s['monthly_cost_usd'] for s in result.scenarios] == [Decimal('2'),Decimal('6'),Decimal('8')]
    assert [s['difference_usd'] for s in result.scenarios] == [Decimal('-4'),Decimal('0'),Decimal('2')]
    assert [s['over_budget'] for s in result.scenarios] == [False,False,True]
    assert [s['is_base_case'] for s in result.scenarios] == [False,True,False]


def test_breakdown_adds_to_exact_total_and_labels_identify_tiers():
    c = example()
    assert c['monthly_input_tokens'] == c['monthly_output_tokens'] == 1000000
    assert c['input_cost_usd'] == 1 and c['output_cost_usd'] == 3
    assert c['input_cost_usd'] + c['output_cost_usd'] == c['monthly_cost_usd']
    other = c | {'tier':'a different tier'}
    assert configuration_label(c) != configuration_label(other)


def test_gemma_answer_length_scenarios_have_independent_expected_values():
    c = example() | {'input_usd_per_1m':Decimal('.05'), 'output_usd_per_1m':Decimal('.09')}
    rows = output_scenarios(c,1000,1000,[250,500],1000)
    assert [s['output_tokens'] for s in rows] == [250,500,1000]
    assert [s['input_cost_usd'] for s in rows] == [Decimal('.05')]*3
    assert [s['output_cost_usd'] for s in rows] == [Decimal('.0225'),Decimal('.045'),Decimal('.09')]
    assert [s['monthly_cost_usd'] for s in rows] == [Decimal('.0725'),Decimal('.095'),Decimal('.14')]
    assert rows[0]['savings_usd'] == Decimal('.0675')
    assert round(rows[0]['savings_percent'],2) == Decimal('48.21')
    assert rows[-1]['is_base_case'] and rows[-1]['savings_usd'] == 0
    assert len({s['configuration_id'] for s in rows}) == 1


def test_zero_baseline_negative_savings_and_duplicate_lengths():
    c=example()
    zero=output_scenarios(c,0,0,[0,1000,1000],0)
    assert len(zero)==2 and all(s['savings_percent'] is None for s in zero)
    longer=output_scenarios(c,1000,1000,[2000,2000],1000)
    assert len(longer)==2 and longer[-1]['savings_usd']==Decimal('-3')
    assert longer[-1]['savings_percent'] == Decimal('-75')


@pytest.mark.parametrize('values',[[],[-1],['1.5'],['NaN'],[''],list(range(31))])
def test_invalid_output_lengths_are_rejected(values):
    with pytest.raises(ValueError):
        output_scenarios(example(),1000,1000,values,1000)


def test_real_ui_added_decision_views_and_invalid_length_state():
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=60).run()
    assert not app.exception
    assert app.metric[1].label == 'Distinct model labels'
    assert int(app.metric[1].value) <= int(app.metric[0].value)
    assert 'Exact monthly USD' in app.dataframe[1].value.columns
    app.text_input[3].set_value('1')
    app.text_input[4].set_value('500, 20000').run()
    assert not app.exception
    spec = json.loads(app.get('plotly_chart')[0].proto.spec)
    assert any(shape.get('y0') == 1 for shape in spec['layout']['shapes'])
    assert any(trace.get('name') == 'Over budget' for trace in spec['data'])
    assert 1000 in app.dataframe[1].value['Requests/month'].tolist()
    app.checkbox[0].set_value(True).run()
    assert not app.exception and len(app.dataframe)==3
    assert 'Output tokens/request' in app.dataframe[2].value.columns
    app.text_input[-1].set_value('-1').run()
    assert not app.exception and len(app.dataframe)==2
    assert any('Output-token scenarios' in e.value for e in app.error)
