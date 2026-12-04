"""Rendering receives already-calculated amounts; money is only formatted here."""
from decimal import Decimal, localcontext
import pandas as pd
import plotly.express as px
import streamlit as st
from src.filter import EMPTY_MESSAGE, configuration_label, output_scenarios, pinned_scenarios, parse_scenarios

PIN_STATE = 'sensitivity_pinned_configurations'

def money(value, monthly=False):
    with localcontext() as ctx:
        ctx.prec = 100
        if monthly: return f'${value:,.2f}'
        return '$' + format(value, 'f')

def compare(result):
    a,b = st.columns(2)
    a.metric('Eligible configurations', result.total)
    b.metric('Distinct model labels', len({c['model'] for c in result.rows}))
    st.caption('A model label can occur in several priced configurations; labels are not verified unique model IDs.')
    st.caption('Labels ending “(AWS usage type)” are recovered from the publisher usage type because the model field was blank; confirm the model identity before use.')
    if not result.total:
        st.session_state.pop(PIN_STATE, None)
        st.info('No configurations fit the budget. Increase or clear the maximum monthly USD.' if result.excluded.get('over_budget_configurations') else EMPTY_MESSAGE)
        return []
    names = {'model':'Model','region':'Region','monthly_cost_usd':'Monthly USD',
             'input_usd_per_1m':'Input USD/1M tokens', 'output_usd_per_1m':'Output USD/1M tokens',
             'per_request_cost_usd':'USD/request','per_1000_requests_usd':'USD/1,000 requests',
             'provider':'Provider','source':'Source','pricing_mode':'Inference mode',
             'serving_scope':'Serving scope','tier':'Tier',
             'input_price_dimension':'Input price dimension','output_price_dimension':'Output price dimension',
             }
    records = [{label: money(c[k], k=='monthly_cost_usd') if isinstance(c[k],Decimal) else c[k] for k,label in names.items()} for c in result.page]
    st.dataframe(pd.DataFrame(records), hide_index=True, width='stretch')
    st.caption(f'Page {result.page_number} of {max(1,(result.total+49)//50)} · 50 configurations per page. Sorted by exact monthly cost, then configuration ID.')
    choices = {c['configuration_id']: c for c in result.rows}
    previous = list(st.session_state.get(PIN_STATE, []))
    eligible = [key for key in previous if key in choices]
    removed = len(previous) - len(eligible)
    st.session_state[PIN_STATE] = eligible
    if removed:
        st.info(f'Removed {removed} pinned configuration(s) no longer in the current shortlist.')
    pins = st.multiselect('Pin configurations for Sensitivity', list(choices),
        key=PIN_STATE, max_selections=10,
        format_func=lambda key: configuration_label(choices[key]))
    st.caption('Choose up to 10 configurations from the full filtered shortlist, across all Compare pages. '
               'Pins stay selected when pages or workload inputs change, while the configuration remains eligible. '
               'Clear all pins to restore the lowest-cost 10. Different tiers remain separate configurations.')
    with st.expander('Publisher identifiers and offer details for this page'):
        for c in result.page:
            st.markdown(f'**{c["model"]} · {c["region"]} · {c["serving_scope"]}**')
            st.json({k:c[k] for k in ['configuration_id','source_file','offer_version','publication_date','input_price_dimension','output_price_dimension','input_rate_code','output_rate_code','input_sku','output_sku','input_source_row_id','output_source_row_id']})
    with st.expander('Monthly token and cost breakdown'):
        choices = {c['configuration_id']: c for c in result.page}
        selected = st.selectbox('Configuration for cost breakdown', list(choices),
            format_func=lambda key: configuration_label(choices[key]))
        c = choices[selected]
        st.code(f'{result.requests:,} requests/month x {result.input_tokens:,} input tokens = {c["monthly_input_tokens"]:,} input tokens/month\n'
                f'{result.requests:,} requests/month x {result.output_tokens:,} output tokens = {c["monthly_output_tokens"]:,} output tokens/month\n'
                f'Input: {c["monthly_input_tokens"]:,} / 1,000,000 x {money(c["input_usd_per_1m"])} = {money(c["input_cost_usd"])}\n'
                f'Output: {c["monthly_output_tokens"]:,} / 1,000,000 x {money(c["output_usd_per_1m"])} = {money(c["output_cost_usd"])}\n'
                f'Exact total: {money(c["monthly_cost_usd"])}; displayed monthly: {money(c["monthly_cost_usd"], True)}', language='text')
    with st.expander('Non-AWS evaluation metrics'):
        st.write('Model quality: Not available · Output speed: Not available · TTFT/latency: Not available')
    return pins

def sensitivity(result, pinned_ids=()):
    if not result.total: st.info(EMPTY_MESSAGE); return
    series = pinned_scenarios(result, pinned_ids)
    selection = (f'{len(pinned_ids)} pinned configuration(s) selected in Compare.' if pinned_ids
                 else 'Lowest-cost 10 configurations in the current base-case shortlist.')
    st.caption(selection + ' Tokens/request stay fixed; the base-case budget is not reapplied at each scenario. The active request volume is always included. This is a cost projection, not an AWS spending limit.')
    chart = pd.DataFrame(series)
    # Float conversion is for Plotly rendering only, after Decimal calculations.
    chart['Estimated monthly USD'] = chart.monthly_cost_usd.map(float)
    chart['Exact USD'] = chart.monthly_cost_usd.map(str)
    chart['Base case'] = chart.is_base_case
    chart['Over budget'] = chart.over_budget
    fig = px.line(chart,x='requests',y='Estimated monthly USD',color='label',markers=True,
                  labels={'requests':'Monthly requests','label':'Model · region · source · scope'},hover_data=['Exact USD','Base case','Over budget'])
    fig.add_vline(x=result.requests, line_dash='dot', annotation_text='Active volume')
    if result.budget is not None:
        fig.add_hline(y=float(result.budget), line_dash='dash', line_color='red', annotation_text=f'Budget {money(result.budget)}')
        over = chart[chart.over_budget]
        if not over.empty:
            fig.add_scatter(x=over.requests, y=over['Estimated monthly USD'], mode='markers',
                marker=dict(color='red', symbol='x', size=10), name='Over budget',
                text=over.label, hovertemplate='%{text}<br>Requests: %{x}<br>USD: %{y}<extra>Over budget</extra>')
    fig.update_layout(legend=dict(orientation='h',y=-.3),margin=dict(t=20))
    st.plotly_chart(fig,use_container_width=True)

    records = [{'Configuration': s['label'], 'Requests/month': s['requests'],
        'Exact monthly USD': money(s['monthly_cost_usd']),
        'Change from active workload USD': money(s['difference_usd']),
        'Active workload': s['is_base_case'], 'Over budget': s['over_budget']}
        for s in series]
    st.dataframe(pd.DataFrame(records), hide_index=True, width='stretch')
    with st.expander('Compare answer lengths'):
        enabled = st.checkbox('Compare output-token scenarios', value=False)
        if enabled:
            choices = {c['configuration_id']: c for c in result.rows}
            key = st.selectbox('Fixed configuration for answer-length comparison', list(choices),
                format_func=lambda key: configuration_label(choices[key]))
            values = st.text_input('Assumed output tokens/request (comma-separated)', '250, 500, 1000')
            st.caption(f'Fixed: {result.input_tokens:,} input tokens/request and {result.requests:,} requests/month. Separate values with a comma and a space, without thousands separators. The active output assumption is included as the baseline. These are assumed generated lengths, not guaranteed behavior or a maxTokens setting; review actual usage and answer usefulness separately.')
            try:
                outputs = parse_scenarios(values, 'Output-token scenarios')
                scenarios = output_scenarios(choices[key], result.input_tokens, result.requests, outputs, result.output_tokens)
            except ValueError as error:
                st.error(str(error))
                return
            records = [{'Output tokens/request': s['output_tokens'], 'Input USD': money(s['input_cost_usd']),
                'Output USD': money(s['output_cost_usd']), 'Total USD': money(s['monthly_cost_usd']),
                'Savings vs active USD': money(s['savings_usd']),
                'Savings percent': f'{s["savings_percent"]:.2f}%' if s['savings_percent'] is not None else 'Not defined (zero baseline)',
                'Active output assumption': s['is_base_case']} for s in scenarios]
            st.dataframe(pd.DataFrame(records), hide_index=True, width='stretch')
