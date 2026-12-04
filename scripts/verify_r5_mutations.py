"""Demonstrate four killed mutations in disposable copies, never editing the checkout.

Run: python -m scripts.verify_r5_mutations
A pytest failure is expected for each mutant; collection/runtime errors do not count.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
MUTATIONS = [
    ('monthly-cost', "c['monthly_cost_usd'] = cost(it*volume, ot*volume,", "c['monthly_cost_usd'] = cost(it, ot,", 'tests/test_filter.py::test_money_budget_scenarios'),
    ('per-request-cost', "c['per_request_cost_usd'] = cost(it,ot,", "c['per_request_cost_usd'] = cost(it*volume,ot*volume,", 'tests/test_filter.py::test_money_budget_scenarios'),
    ('cheapest-first', "priced.sort(key=lambda c:(c['monthly_cost_usd'],c['configuration_id']))", "priced.sort(key=lambda c:(c['monthly_cost_usd'],c['configuration_id']), reverse=True)", 'tests/test_final_feedback.py::test_cheapest_first_with_distinct_prices'),
    ('region-filter', 'selected = rows[rows.region_normalized.isin(regions)]', 'selected = rows', 'tests/test_final_feedback.py::test_region_filter_excludes_other_regions'),
]


def main():
    output = ROOT / 'reports/r5'
    output.mkdir(parents=True, exist_ok=True)
    original = (ROOT / 'src/filter.py').read_text()
    digest = hashlib.sha256(original.encode()).hexdigest()
    results = []
    with tempfile.TemporaryDirectory(prefix='t10-r5-mutations-') as directory:
        scratch = Path(directory)
        for name in ('src', 'tests'):
            shutil.copytree(ROOT / name, scratch / name, ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copy2(ROOT / 'pyproject.toml', scratch / 'pyproject.toml')
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        def run(label, targets):
            command = [sys.executable, '-m', 'pytest', '-vv', '--tb=short', *targets]
            result = subprocess.run(command, cwd=scratch, env=env, capture_output=True, text=True)
            text = result.stdout + result.stderr
            (output / f'{label}.txt').write_text('$ python -m pytest -vv --tb=short ' + ' '.join(targets) + '\n' + text)
            return result, text
        controls = list(dict.fromkeys(item[3] for item in MUTATIONS))
        clean, _ = run('mutation-clean-control', controls)
        if clean.returncode:
            raise RuntimeError('Clean control did not pass; see saved log')
        for name, old, new, target in MUTATIONS:
            assert original.count(old) == 1, name
            (scratch / 'src/filter.py').write_text(original.replace(old, new))
            try:
                result, transcript = run('mutation-' + name, [target])
                killed = result.returncode == 1 and 'AssertionError' in transcript and '1 failed' in transcript and 'ERROR collecting' not in transcript
                results.append(dict(name=name, test=target, before=old, after=new, returncode=result.returncode, killed=killed))
                print(f'{name}: {"KILLED (assertion failed)" if killed else "NOT PROVEN"}', flush=True)
            finally:
                (scratch / 'src/filter.py').write_text(original)
        restored, _ = run('mutation-restored-control', controls)
        assert restored.returncode == 0
    assert hashlib.sha256((ROOT / 'src/filter.py').read_bytes()).hexdigest() == digest
    report = dict(checked_at_utc=datetime.now(timezone.utc).isoformat(), filter_sha256=digest,
                  checkout_untouched=True, clean_control_passed=True, restored_control_passed=True, mutations=results)
    (output / 'mutations.json').write_text(json.dumps(report, indent=2) + '\n')
    if not all(r['killed'] for r in results):
        raise SystemExit('At least one mutation was not detected')


if __name__ == '__main__':
    main()
