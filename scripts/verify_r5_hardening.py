"""Reproducible local R5 interaction and calculation checks (not browser evidence)."""
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import statistics
import time
from streamlit.testing.v1 import AppTest
from src.config import ROOT, MANIFEST
from src.filter import COLUMNS, evaluate, parse_scenarios
from src.loader import available_regions, load_slice, LoadRequest


def main():
    started = time.perf_counter()
    regions = available_regions(MANIFEST)
    loaded = load_slice(MANIFEST, LoadRequest('bedrock', regions, COLUMNS))
    all_result = evaluate(loaded.rows, regions, scenarios=list(range(30)))
    assert len(all_result.page) <= 50 and len(all_result.scenarios) <= 310
    assert set(c['region'] for c in all_result.rows) <= set(regions)
    timings = []
    for i in range(30):
        tick = time.perf_counter()
        result = evaluate(loaded.rows, regions, requests=1000+i, scenarios=list(range(30)), page=1+i%3)
        assert all(a['monthly_cost_usd'] <= b['monthly_cost_usd'] for a, b in zip(result.rows, result.rows[1:]))
        assert len(result.page) <= 50
        timings.append(time.perf_counter()-tick)
    tiny = evaluate(loaded.rows, ['ap-east-1'])
    assert tiny.total and all(c['region'] == 'ap-east-1' for c in tiny.rows)
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=60).run()
    events = []
    def record(label):
        assert not app.exception, label
        events.append(dict(action=label, metrics=[m.value for m in app.metric],
                           errors=[v.value for v in app.error], info=[v.value for v in app.info]))
    def compare_table():
        return next(t.value for t in app.dataframe if 'Monthly USD' in t.value.columns)
    record('opening')
    opening_table = compare_table()
    # Check the exact displayed projection against explicit arithmetic, not cost().
    east = evaluate(loaded.rows, ['us-east-1'])
    cheapest = east.rows[0]
    expected = (Decimal(1000000)*cheapest['input_usd_per_1m'] + Decimal(1000000)*cheapest['output_usd_per_1m']) / Decimal(1000000)
    assert cheapest['monthly_cost_usd'] == expected
    assert opening_table.iloc[0]['Monthly USD'] == f'${expected:,.2f}'
    assert opening_table.iloc[0]['USD/request'] == '$'+format(expected/1000, 'f')
    base_table = next(t.value for t in app.dataframe if 'Exact monthly USD' in t.value.columns)
    active = base_table[base_table['Active workload']]
    assert active.iloc[0]['Exact monthly USD'] == '$'+format(expected, 'f')
    assert f'Exact total: ${expected}' in app.code[0].value
    for text, message in [('500,', 'item 2'), ('500,,1000', 'item 2'), ('10,000, 50,000, 100,000', 'thousands separators')]:
        app.text_input[4].set_value(text).run(); record(text)
        assert any(message in v.value for v in app.error)
        assert len(compare_table()) > 0 and not app.get('plotly_chart')
    app.text_input[4].set_value(', '.join(str(v) for v in range(30))).run(); record('30 scenarios')
    app.text_input[4].set_value(', '.join(str(v) for v in range(31))).run(); record('31 scenarios rejected')
    assert any('at most 30' in v.value for v in app.error)
    app.text_input[4].set_value('500, 1000, 2000')
    for index, text in [(2, '1'+'0'*30), (1, '1'+'0'*30), (0, '-1'), (3, 'NaN')]:
        app.text_input[index].set_value(text).run(); record(f'field {index}: {text}')
        assert app.error and not app.dataframe
        app.text_input[index].set_value('' if index == 3 else '1000').run()
    app.text_input[0].set_value('1000000000000')
    app.text_input[1].set_value('1000000000000')
    app.text_input[2].set_value('1000000000000').run(); record('all workload fields at maximum')
    assert not app.error and app.dataframe
    for index in (0, 1, 2): app.text_input[index].set_value('1000')
    app.text_input[3].set_value('0.05').run(); record('budget empties results')
    assert app.metric[0].value == '0' and any('budget' in v.value.lower() for v in app.info)
    app.button(key='use_minimum_budget').click().run(); record('use minimum budget')
    assert int(app.metric[0].value) > 0 and app.text_input[3].value == '0.08'
    app.text_input[3].set_value('0.05').run()
    app.button(key='clear_budget_filter').click().run(); record('clear budget')
    assert app.metric[0].value == str(east.total)
    app.multiselect[0].set_value([]).run(); record('no region')
    assert not app.dataframe and any('choose a region' in v.value.lower() for v in app.info)
    app.selectbox[0].set_value('ap-east-1').run(); record('recover tiny region')
    assert app.metric[0].value == str(tiny.total)
    app.multiselect[0].set_value(list(regions)).run(); record('all regions')
    assert app.metric[0].value == str(all_result.total)
    app.number_input[0].set_value(2).run(); record('page two')
    app.multiselect[1].set_value([all_result.rows[-1]['configuration_id']]).run(); record('pin from full shortlist')
    app.checkbox[0].check().run(); record('answer length enabled')
    app.text_input[5].set_value('250,').run(); record('invalid answer-length list')
    assert any('item 2' in v.value for v in app.error) and len(compare_table())
    app.text_input[5].set_value('250, 500, 1000').run()
    app.checkbox[0].uncheck().run()
    app.multiselect[1].set_value([]).run(); record('clear pins')
    app.multiselect[0].set_value(['us-east-1'])
    app.number_input[0].set_value(1).run(); record('restore opening selection')
    assert compare_table().equals(opening_table)
    manifest = json.loads(MANIFEST.read_text())
    report = dict(checked_at_utc=datetime.now(timezone.utc).isoformat(), dataset_revision=manifest['dataset_revision'],
        source_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in ['app.py','src/filter.py','src/views.py','src/loader.py']},
        local_only=True, region_count=len(regions), eligible_rate_rows=len(loaded.rows), all_region_configurations=all_result.total,
        tiny_region=dict(region='ap-east-1', configurations=tiny.total, distinct_model_labels=len({c['model'] for c in tiny.rows}), models=sorted({c['model'] for c in tiny.rows})),
        repeated_evaluations=30, repeated_evaluation_median_seconds=statistics.median(timings), repeated_evaluation_max_seconds=max(timings),
        opening=dict(configurations=east.total, model=cheapest['model'], monthly_usd=str(expected), per_request_usd=str(expected/1000)),
        cross_view_consistency='Compare, exact breakdown and active Sensitivity agree with explicit arithmetic; opening table restored exactly',
        events=events, seconds=time.perf_counter()-started,
        browser_status='Not verified: CUA browser access host unavailable. Browser tabs, layout, live deployment and video remain release checks.')
    output = ROOT/'reports/r5'; output.mkdir(parents=True, exist_ok=True)
    (output/'hardening.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__': main()
