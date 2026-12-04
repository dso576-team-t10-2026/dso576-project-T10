"""R6 direct original-CSV arithmetic. Standard library only; no app imports.

Usage from repository root:
python "reports/R6 - Validation/evidence/check_case_csv.py" data/original/bedrock_service_all.csv
"""
import csv
import json
import sys
from decimal import Decimal
from pathlib import Path

source = Path(sys.argv[1])
with source.open(newline='', encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    metadata = [next(reader) for _ in range(5)]
    header = next(reader)
    rows = [(number, dict(zip(header, values))) for number, values in enumerate(reader, 1)]

def pair(model, region):
    selected = {}
    for direction in ('input', 'output'):
        found = [(n, r) for n, r in rows if
                 r.get('Model', '').strip() == model and
                 r.get('Region Code', '').strip() == region and
                 r.get('service_tier', '').strip().lower() == 'standard' and
                 r.get('TermType', '').strip() == 'OnDemand' and
                 r.get('Currency', '').strip() == 'USD' and
                 r.get('Unit', '').strip() == '1K tokens' and
                 r.get('Inference Type', '').strip().lower() == direction + ' tokens']
        assert len(found) == 1, (model, region, direction, len(found))
        n, r = found[0]
        selected[direction] = dict(original_row_number=n, sku=r['SKU'],
            rate_code=r['RateCode'], unit=r['Unit'], rate=r['PricePerUnit'],
            usage_type=r['usageType'], provider=r.get('Provider', ''),
            term=r['TermType'], tier=r['service_tier'])
    return selected

def cost(p, it, ot, n):
    a = Decimal(p['input']['rate']) * it * n / 1000
    b = Decimal(p['output']['rate']) * ot * n / 1000
    return dict(input_usd=str(a), output_usd=str(b), monthly_usd=str(a+b),
                per_request_usd=str((a+b)/n))

result = {'source':source.name, 'metadata':metadata, 'checks':[]}
for model, region, scenarios in [
    ('Voxtral Mini 1.0','us-east-1',[(1000,1000,n) for n in (1000,10000,25000,50000,100000)]),
    ('Gemma 3 4B','us-east-1',[(1000,1000,1000)]),
    ('Ministral 3B 3.0','eu-central-1',[(1000,1000,1000)]),
    ('Ministral 3B 3.0','eu-west-1',[(1000,1000,1000)]),
    ('Gemma 3 4B','eu-west-1',[(1000,ot,1000) for ot in (250,500,1000)])]:
    p=pair(model,region)
    amounts=[dict(input_tokens=it,output_tokens=ot,requests=n,**cost(p,it,ot,n)) for it,ot,n in scenarios]
    result['checks'].append(dict(model=model,region=region,source_rows=p,scenarios=amounts))
assert [Decimal(x['monthly_usd']) for x in result['checks'][0]['scenarios']] == list(map(Decimal,['.08','.8','2','4','8']))
assert [Decimal(x['monthly_usd']) for x in result['checks'][-1]['scenarios']] == list(map(Decimal,['.0725','.095','.14']))
assert Decimal(result['checks'][1]['scenarios'][0]['monthly_usd']) == Decimal('.12')
assert all(Decimal(x['scenarios'][0]['monthly_usd']) == Decimal('.24') for x in result['checks'][2:4])
print(json.dumps(result,indent=2))
print('DIRECT ORIGINAL-CSV CASE ARITHMETIC: PASS')
