"""Pure matching, Decimal money, budget filtering and scenario preparation."""
import hashlib
import re
from collections import Counter
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, localcontext
import pandas as pd

PAIR_KEY = ['source_type','source_file','offer_version','model_raw','provider_raw','region_normalized',
            'pricing_mode','serving_scope','feature_raw','service_tier_raw','cache_status','commitment_context']
COLUMNS = tuple(dict.fromkeys(PAIR_KEY + ['model_normalized','token_direction','price_usd_per_1m_tokens',
    'rate_code','sku','source_row_id','publication_date','record_status','flag_reason','price_dimension_raw']))
EMPTY_MESSAGE = 'No model configurations match the current filters.'
MAX_INPUT = 10**12

def provider_label(raw):
    """Present publisher aliases consistently without merging price configurations."""
    name = str(raw).strip()
    return {'mistral': 'Mistral AI', 'mistral ai': 'Mistral AI',
            'moonshot ai': 'Moonshot AI', 'kimi ai': 'Moonshot AI'}.get(name.lower(), name or 'Not available')

def integer(value, field):
    try:
        n = Decimal(str(value))
        if not n.is_finite() or n < 0 or n != n.to_integral_value(): raise InvalidOperation
        if n > MAX_INPUT: raise ValueError(f'{field}: maximum is {MAX_INPUT:,}')
        return int(n)
    except InvalidOperation: raise ValueError(f'{field}: enter a nonnegative integer')

def parse_scenarios(text, field='Sensitivity scenarios'):
    parts = text.split(',')
    if len(parts) > 30:
        raise ValueError(f'{field}: use at most 30 values')
    for i, part in enumerate(parts, 1):
        value = part.strip()
        if not value:
            raise ValueError(f'{field}: item {i} is blank; remove it or enter a value')
    if re.search(r',(?=\S)', text):
        raise ValueError(f'{field}: separate values with a comma and a space; do not use thousands separators')
    for i, part in enumerate(parts, 1):
        value = part.strip()
        if not value.isascii() or not value.isdigit() or (len(value) > 1 and value.startswith('0')):
            raise ValueError(f'{field}: item {i} ({value}) is invalid; use whole numbers without thousands separators')
    return [integer(v.strip(), field) for v in parts]

def budget_value(value):
    if value is None or str(value).strip() == '': return None
    try:
        n = Decimal(str(value).strip())
        if not n.is_finite() or n < 0: raise InvalidOperation
        if n > Decimal('1000000000000000'): raise ValueError('Budget: maximum is 1,000,000,000,000,000 USD')
        return n
    except InvalidOperation: raise ValueError('Budget: enter a finite nonnegative USD amount')

def cost(input_total, output_total, input_rate, output_rate):
    with localcontext() as ctx:
        rates = (Decimal(input_rate), Decimal(output_rate))
        ctx.prec = max(100, len(str(input_total)) + len(str(output_total)) + sum(len(r.as_tuple().digits) + abs(r.as_tuple().exponent) for r in rates) + 10)
        return (Decimal(input_total)*rates[0]+Decimal(output_total)*rates[1])/Decimal(1000000)

def configurations(rows):
    reasons = Counter(); result = []
    if rows.empty: return result, reasons
    valid = rows[(rows.record_status == 'comparison_eligible') & (rows.pricing_mode == 'standard') &
                 (rows.cache_status == 'uncached') & rows.token_direction.isin(['input','output']) &
                 rows.service_tier_raw.str.lower().isin(['','standard','global-standard']) &
                 rows.feature_raw.str.lower().isin(['','on-demand inference'])]
    reasons['nonstandard_or_incompatible_rate_rows'] = len(rows)-len(valid)
    # Keep the exact Count-labelled publisher pair apart from other token labels.
    # Equal rates alone are not evidence that two publisher configurations are one.
    dimensions = valid.price_dimension_raw.str.lower().str.replace(r'\s+', ' ', regex=True)
    valid = valid.assign(_dimension_family=dimensions.isin(
        ['input token count', 'output token count']).map({True: 'Token Count', False: ''}))
    valid = valid.assign(_inferred_model=valid.model_normalized.where(valid.model_raw.str.strip().eq(''), ''))
    for identity, group in valid.groupby(PAIR_KEY + ['_dimension_family', '_inferred_model'], dropna=False, sort=True):
        if group.offer_version.nunique() != 1: raise ValueError('Mixed offer versions')
        directions = {d: group[group.token_direction == d] for d in ('input','output')}
        if any(len(v) > 1 for v in directions.values()): reasons['ambiguous_configurations'] += 1; continue
        if any(len(v) == 0 for v in directions.values()): reasons['incomplete_or_mismatched_configurations'] += 1; continue
        a, b = directions['input'].iloc[0], directions['output'].iloc[0]
        config = {k: a[k] for k in PAIR_KEY}
        # Keep original configuration IDs and distinguish Count-labelled pairs.
        family, inferred_model = identity[-2:]
        config_identity = identity[:-2] + ((family,) if family else ()) + (('usage-model:' + inferred_model,) if inferred_model else ())
        config.update(configuration_id=hashlib.sha256('|'.join(str(v) for v in config_identity).encode()).hexdigest(),
            provider=provider_label(a.provider_raw), model=a.model_normalized, region=a.region_normalized,
            source=a.source_type, tier=a.service_tier_raw or 'standard (explicit on-demand context)',
            input_usd_per_1m=Decimal(a.price_usd_per_1m_tokens), output_usd_per_1m=Decimal(b.price_usd_per_1m_tokens),
            input_rate_code=a.rate_code, output_rate_code=b.rate_code, input_sku=a.sku, output_sku=b.sku,
            input_source_row_id=a.source_row_id, output_source_row_id=b.source_row_id, publication_date=a.publication_date,
            dimension_family=family, input_price_dimension=a.price_dimension_raw,
            output_price_dimension=b.price_dimension_raw,
            quality='Not available', output_speed='Not available', latency='Not available')
        result.append(config)
    return result, reasons

@dataclass
class Result:
    rows: list
    total: int
    page: list
    scenarios: list
    excluded: dict
    page_number: int
    input_tokens: int = 0
    output_tokens: int = 0
    requests: int = 0
    budget: Decimal | None = None
    minimum_monthly_cost_usd: Decimal | None = None

def evaluate(rows, regions, input_tokens=1000, output_tokens=1000, requests=1000, budget=None, scenarios=(500,1000,2000), page=1):
    it = integer(input_tokens,'Input tokens/request'); ot = integer(output_tokens,'Output tokens/request')
    volume = integer(requests,'Requests/month'); cap = budget_value(budget)
    volumes = sorted(set(integer(v,'Sensitivity scenarios') for v in scenarios))
    if not volumes: raise ValueError('Sensitivity scenarios: enter at least one request volume')
    if len(volumes)>30: raise ValueError('Sensitivity scenarios: use at most 30 request volumes')
    if not regions: return Result([],0,[],[],{},1,it,ot,volume,cap)
    volumes = sorted(set(volumes + [volume]))
    selected = rows[rows.region_normalized.isin(regions)]
    # A source baseline cannot contain two offers for the same source file.
    if any(g.offer_version.nunique()>1 for _,g in selected.groupby('source_file')): raise ValueError('Mixed offer versions in source baseline; prepare one revision')
    configs, reasons = configurations(selected)
    priced = []
    minimum_monthly_cost_usd = None
    for c in configs:
        c = c.copy(); c['monthly_cost_usd'] = cost(it*volume, ot*volume, c['input_usd_per_1m'], c['output_usd_per_1m'])
        c['monthly_input_tokens'] = it * volume
        c['monthly_output_tokens'] = ot * volume
        c['input_cost_usd'] = cost(it*volume, 0, c['input_usd_per_1m'], c['output_usd_per_1m'])
        c['output_cost_usd'] = cost(0, ot*volume, c['input_usd_per_1m'], c['output_usd_per_1m'])
        if minimum_monthly_cost_usd is None or c['monthly_cost_usd'] < minimum_monthly_cost_usd:
            minimum_monthly_cost_usd = c['monthly_cost_usd']
        c['per_request_cost_usd'] = cost(it,ot,c['input_usd_per_1m'],c['output_usd_per_1m'])
        c['per_1000_requests_usd'] = cost(it*1000,ot*1000,c['input_usd_per_1m'],c['output_usd_per_1m'])
        if cap is None or c['monthly_cost_usd'] <= cap: priced.append(c)
        else: reasons['over_budget_configurations'] += 1
    priced.sort(key=lambda c:(c['monthly_cost_usd'],c['configuration_id']))
    page = max(1,min(integer(page,'Page'),max(1,(len(priced)+49)//50)))
    series = volume_scenarios(priced[:10], it, ot, volume, volumes, cap)
    return Result(priced,len(priced),priced[(page-1)*50:page*50],series,dict(reasons),page,it,ot,volume,cap,minimum_monthly_cost_usd)


def volume_scenarios(configurations, input_tokens, output_tokens, requests, volumes, budget):
    """Use the same exact arithmetic for default and user-selected chart candidates."""
    series = []
    for c in configurations:
        for v in volumes:
            amount = cost(input_tokens*v, output_tokens*v, c['input_usd_per_1m'], c['output_usd_per_1m'])
            series.append(dict(configuration_id=c['configuration_id'], label=configuration_label(c),
                model=c['model'], region=c['region'], tier=c['tier'], requests=v,
                monthly_cost_usd=amount, difference_usd=difference(amount,c['monthly_cost_usd']),
                is_base_case=v == requests, over_budget=budget is not None and amount > budget))
    return series


def pinned_scenarios(result, configuration_ids=()):
    """Pin exact eligible configurations; empty selection retains the original default."""
    selected = list(dict.fromkeys(configuration_ids))
    if len(selected) > 10:
        raise ValueError('Pin at most 10 configurations for Sensitivity')
    if not selected:
        return result.scenarios
    choices = {c['configuration_id']: c for c in result.rows}
    if any(key not in choices for key in selected):
        raise ValueError('A pinned configuration is no longer in the current shortlist')
    volumes = sorted({scenario['requests'] for scenario in result.scenarios})
    return volume_scenarios([choices[key] for key in selected], result.input_tokens,
        result.output_tokens, result.requests, volumes, result.budget)


def difference(a, b):
    """Subtract finite Decimal amounts without rounding very large workloads."""
    with localcontext() as ctx:
        ctx.prec = max(100, sum(len(v.as_tuple().digits) + abs(v.as_tuple().exponent) for v in (a,b)) + 10)
        return a-b


def configuration_label(c):
    """Identify the exact priced context rather than collapsing equal model labels."""
    family = ' | Token Count' if c.get('dimension_family') == 'Token Count' else ''
    return f'{c["model"]} | {c["region"]} | {c["source"]} | {c["tier"]} | {c["serving_scope"]}{family} | {c["configuration_id"][:6]}'


def output_scenarios(configuration, input_tokens, requests, outputs, baseline_output):
    """Compare assumed generated lengths for one fixed configuration and workload."""
    it = integer(input_tokens, 'Input tokens/request')
    volume = integer(requests, 'Requests/month')
    baseline_output = integer(baseline_output, 'Baseline output tokens/request')
    values = sorted(set(integer(v, 'Output-token scenarios') for v in outputs))
    if not values:
        raise ValueError('Output-token scenarios: enter at least one length')
    if len(values) > 30:
        raise ValueError('Output-token scenarios: use at most 30 lengths')
    values = sorted(set(values + [baseline_output]))
    a, b = configuration['input_usd_per_1m'], configuration['output_usd_per_1m']
    baseline = cost(it*volume, baseline_output*volume, a, b)
    records = []
    for output in values:
        input_charge = cost(it*volume, 0, a, b)
        output_charge = cost(0, output*volume, a, b)
        total = cost(it*volume, output*volume, a, b)
        saving = difference(baseline, total)
        with localcontext() as ctx:
            ctx.prec = 100
            percent = saving / baseline * 100 if baseline else None
        records.append(dict(configuration_id=configuration['configuration_id'], input_tokens=it,
            output_tokens=output, requests=volume, input_cost_usd=input_charge,
            output_cost_usd=output_charge, monthly_cost_usd=total,
            savings_usd=saving, savings_percent=percent, is_base_case=output == baseline_output))
    return records
