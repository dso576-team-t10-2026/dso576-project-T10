"""Independent SQL pairing and original-unit arithmetic; no src app imports.

The raw attributes are preserved inside the snapshot. This verifies internal
transformations, pairing counts and arithmetic, not a fresh AWS download.
"""
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import duckdb

ROOT = Path(__file__).resolve().parents[1]
PAIR = ['source_type','source_file','offer_version','model_raw','provider_raw','region_normalized',
        'pricing_mode','serving_scope','feature_raw','service_tier_raw','cache_status','commitment_context']

def main():
    path=ROOT/'data/snapshot/bedrock_prices.parquet'
    manifest=json.loads((path.parent/'manifest.json').read_text())
    for name,meta in manifest['outputs'].items():
        assert hashlib.sha256((path.parent/name).read_bytes()).hexdigest()==meta['sha256'], name
    columns=','.join('"'+k+'"' for k in PAIR)
    query = f"""SELECT {columns}, first(model_normalized) AS model,
       CASE WHEN lower(trim(price_dimension_raw)) IN ('input token count','output token count')
            THEN 'Token Count' ELSE '' END AS publisher_dimension_family,
       CASE WHEN trim(model_raw) = '' THEN model_normalized ELSE '' END AS inferred_model,
       count_if(token_direction='input') AS ni, count_if(token_direction='output') AS no,
       first(raw_attributes) FILTER (WHERE token_direction='input') AS input_raw,
       first(raw_attributes) FILTER (WHERE token_direction='output') AS output_raw,
       first(price_usd_per_1m_tokens) FILTER (WHERE token_direction='input') AS input_stored,
       first(price_usd_per_1m_tokens) FILTER (WHERE token_direction='output') AS output_stored
       FROM read_parquet(?) WHERE record_status='comparison_eligible'
       AND pricing_mode='standard' AND cache_status='uncached'
       AND token_direction IN ('input','output')
       AND lower(service_tier_raw) IN ('','standard','global-standard')
       AND lower(feature_raw) IN ('','on-demand inference')
       GROUP BY {columns}, publisher_dimension_family, inferred_model HAVING ni=1 AND no=1"""
    with duckdb.connect(config={'threads':1}) as db:
        data=db.execute(query,[str(path)]).fetchdf().to_dict('records')
        stored_rows=db.execute('SELECT count(*) FROM read_parquet(?)',[str(path)]).fetchone()[0]
    for c in data:
        for direction in ('input','output'):
            raw=json.loads(c[direction+'_raw'])
            factor={'1K tokens':Decimal(1000),'1M tokens':Decimal(1)}[raw['Unit']]
            rate=Decimal(raw['PricePerUnit'])*factor
            assert rate==Decimal(c[direction+'_stored'])
            c[direction+'_rate']=rate
    def subset(regions):
        return [c for c in data if c['region_normalized'] in regions]
    def amount(c,it,ot,n):
        return Decimal(n*it)*c['input_rate']/1000000+Decimal(n*ot)*c['output_rate']/1000000
    east=subset(['us-east-1']);eu=subset(['eu-west-1','eu-central-1'])
    vox=next(c for c in east if c['model']=='Voxtral Mini 1.0' and c['source_type']=='amazon_billed' and c['service_tier_raw']=='standard')
    gemma=next(c for c in eu if c['model']=='Gemma 3 4B' and c['region_normalized']=='eu-west-1' and c['source_type']=='amazon_billed' and c['service_tier_raw']=='standard')
    gemma_east=next(c for c in east if c['model']=='Gemma 3 4B' and c['source_type']=='amazon_billed' and c['service_tier_raw']=='standard')
    marta=[c for c in eu if c['model']=='Ministral 3B 3.0' and c['source_type']=='amazon_billed' and c['service_tier_raw']=='standard']
    assert len(marta)==2
    recovered = [c for c in data if c['publisher_dimension_family'] == 'Token Count']
    assert {(c['model'].strip(), c['region_normalized']) for c in recovered} == {
        ('Claude Haiku 4.5 (Amazon Bedrock Edition)', region)
        for region in ('ap-south-1', 'ap-south-2', 'ap-southeast-6')
    } | {(model + ' (Amazon Bedrock Edition)', 'ap-southeast-6')
         for model in ('Claude Sonnet 4.5', 'Claude Sonnet 4.6', 'Claude Opus 4.6')}
    output=dict(dataset_revision=manifest['dataset_revision'],stored_price_rows=stored_rows,
        complete_configurations_all_regions=len(data),
        recovered_count_label_configurations=[dict(model=c['model'], region=c['region_normalized'],
            input_usd_per_million=str(c['input_rate']), output_usd_per_million=str(c['output_rate']),
            monthly_usd_at_1000_requests_and_1000_tokens_each=str(amount(c,1000,1000,1000)))
            for c in sorted(recovered, key=lambda c: (c['model'], c['region_normalized']))],
        us_east_configurations=len(east),us_east_distinct_model_labels=len({c['model'] for c in east}),
        eu_pair_configurations=len(eu),
        voxtral_default_monthly_usd=str(amount(vox,1000,1000,1000)),
        elena_gemma_monthly_usd=str(amount(gemma_east,1000,1000,1000)),
        elena_difference_usd=str(amount(gemma_east,1000,1000,1000)-amount(vox,1000,1000,1000)),
        opening_cheapest=[dict(model=c['model'], region=c['region_normalized'], source=c['source_file'], tier=c['service_tier_raw'], monthly_usd=str(amount(c,1000,1000,1000))) for c in sorted(east, key=lambda c: amount(c,1000,1000,1000))[:10]],
        sophie=[dict(requests=n,monthly_usd=str(amount(vox,1000,1000,n)),
                     configurations_within_5_usd=sum(amount(c,1000,1000,n)<=5 for c in east))
                for n in [10000,50000,100000]],
        marta=[dict(region=c['region_normalized'],monthly_usd=str(amount(c,1000,1000,1000))) for c in marta],
        amy=[dict(output_tokens=n,input_usd=str(Decimal(1000000)*gemma['input_rate']/1000000),
                  output_usd=str(Decimal(1000*n)*gemma['output_rate']/1000000),
                  total_usd=str(amount(gemma,1000,n,1000))) for n in [250,500,1000]],
        amy_saving_usd=str(amount(gemma,1000,1000,1000)-amount(gemma,1000,250,1000)),
        amy_saving_percent=str((amount(gemma,1000,1000,1000)-amount(gemma,1000,250,1000))/amount(gemma,1000,1000,1000)*100),
        scope='Independent SQL and preserved original-unit checks of the committed snapshot, not current AWS prices or real invoices.')
    assert output['us_east_configurations']==173
    assert output['eu_pair_configurations']==231
    assert Decimal(output['voxtral_default_monthly_usd'])==Decimal('.08')
    assert [Decimal(x['total_usd']) for x in output['amy']]==[Decimal('.0725'),Decimal('.095'),Decimal('.14')]
    dest=ROOT/'reports/independent-numbers.json'
    dest.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
    print('INDEPENDENT NUMBER CHECKS: PASS')

if __name__=='__main__':
    main()
