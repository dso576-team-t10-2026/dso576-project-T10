"""Regressions found while checking professor feedback R5."""
import pytest
from streamlit.testing.v1 import AppTest
from src.config import ROOT
from src.filter import parse_scenarios


@pytest.mark.parametrize('text,item', [('500,', 2), ('500,,1000', 2), (', 500', 1), ('500, , 1000', 2)])
def test_blank_scenario_identifies_item(text, item):
    with pytest.raises(ValueError, match=f'item {item} is blank'):
        parse_scenarios(text)


def test_integer_minimum_budget_preserves_trailing_zeroes():
    app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=30).run()
    app.text_input[2].set_value('1250000')
    app.text_input[3].set_value('50').run()
    assert not app.exception
    assert any('minimum estimated monthly cost is 100 USD' in v.value for v in app.info)
    app.button(key='use_minimum_budget').click().run()
    assert not app.exception
    assert app.text_input[3].value == '100'
    assert int(app.metric[0].value) > 0


def test_minimum_budget_with_integer_decimal():
    from decimal import Decimal
    from types import SimpleNamespace
    from unittest.mock import patch
    from src.filter import Result
    result = Result([], 0, [], [], {}, 1, budget=Decimal('50'), minimum_monthly_cost_usd=Decimal('100'))
    with patch('src.setup.run_comparison', return_value=(SimpleNamespace(rows=[], quality_summary={}), result)):
        app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=30).run()
        app.text_input[3].set_value('50').run()
        assert any('minimum estimated monthly cost is 100 USD' in v.value for v in app.info)
        app.button(key='use_minimum_budget').click().run()
        assert not app.exception
        assert app.text_input[3].value == '100'
