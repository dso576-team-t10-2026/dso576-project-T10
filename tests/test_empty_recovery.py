from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from src.config import MANIFEST
from src.filter import Result


APP = Path(__file__).resolve().parents[1] / 'app.py'


def compare_table(app):
    tables = [table.value for table in app.dataframe
              if {'Provider', 'Model', 'Region', 'Monthly USD'} <= set(table.value.columns)]
    assert len(tables) == 1
    return tables[0]


def app_with_budget(budget, input_tokens='1000', output_tokens='1000', requests='1000'):
    app = AppTest.from_file(APP, default_timeout=30).run()
    assert not app.exception
    app.text_input[0].set_value(input_tokens)
    app.text_input[1].set_value(output_tokens)
    app.text_input[2].set_value(requests)
    app.text_input[3].set_value(budget).run()
    assert not app.exception
    return app


def test_budget_empty_state_explains_cause_and_recovers_only_on_click():
    assert MANIFEST.exists()
    app = app_with_budget('0.05')
    messages = ' '.join(i.value for i in app.info)
    assert '0.05 USD' in messages and '0.08 USD' in messages
    assert '$' not in messages
    assert 'budget' in messages.lower()
    assert app.text_input[3].value == '0.05'
    assert app.metric[0].value == '0'
    assert len(app.dataframe) == 0
    assert len(app.get('plotly_chart')) == 0
    assert {button.label for button in app.button} >= {'Use minimum budget', 'Clear budget filter'}

    app.button(key='use_minimum_budget').click().run()
    assert not app.exception
    assert app.text_input[3].value == '0.08'
    assert int(app.metric[0].value) == 2
    restored = compare_table(app)
    assert set(zip(restored['Model'], restored['Region'], restored['Monthly USD'], restored['Tier'])) == {
        ('Voxtral Mini 1.0', 'us-east-1', '$0.08', 'standard'),
        ('Voxtral Mini 1.0', 'us-east-1', '$0.08', 'standard (explicit on-demand context)'),
    }

    app = app_with_budget('0.05')
    app.button(key='clear_budget_filter').click().run()
    assert not app.exception
    assert app.text_input[3].value == ''
    # The expanded, versioned snapshot includes additional valid configurations.
    assert int(app.metric[0].value) == 173
    restored = compare_table(app)
    assert restored.iloc[0]['Model'] == 'Voxtral Mini 1.0'
    assert restored.iloc[0]['Monthly USD'] == '$0.08'


def test_minimum_budget_uses_exact_cost_for_small_workload():
    app = app_with_budget('0', input_tokens='1', output_tokens='1', requests='1')
    messages = ' '.join(i.value for i in app.info)
    assert '0.00000008 USD' in messages
    assert '$' not in messages
    app.button(key='use_minimum_budget').click().run()
    assert not app.exception
    assert app.text_input[3].value == '0.00000008'
    assert int(app.metric[0].value) > 0


def test_no_region_has_distinct_message_and_recovery_selection():
    app = AppTest.from_file(APP, default_timeout=30).run()
    app.multiselect[0].set_value([]).run()
    assert not app.exception
    assert app.multiselect[0].value == []
    assert any('choose a region' in i.value.lower() for i in app.info)
    assert len(app.selectbox) == 1
    assert app.selectbox[0].value is None
    app.selectbox[0].set_value('us-east-1').run()
    assert not app.exception
    assert app.multiselect[0].value == ['us-east-1']
    assert int(app.metric[0].value) > 0


def test_no_configuration_for_other_cause_has_no_budget_recovery():
    empty = Result([], 0, [], [], {}, 1)
    loaded = type('Loaded', (), {'rows': [], 'quality_summary': {}})()
    with patch('src.setup.run_comparison', return_value=(loaded, empty)):
        app = AppTest.from_file(APP, default_timeout=30).run()
        app.text_input[3].set_value('0.05').run()
    assert not app.exception
    assert any(i.value == 'No model configurations match the current filters.' for i in app.info)
    assert not any('minimum estimated monthly cost' in i.value.lower() for i in app.info)
    assert not any(button.key in {'use_minimum_budget', 'clear_budget_filter'} for button in app.button)
