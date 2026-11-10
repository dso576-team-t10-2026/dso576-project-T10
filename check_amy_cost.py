"""Independent arithmetic using rates visible in Amy's live-app screenshot.
No AWS calls, app functions, or private documents are used.
This checks scenario arithmetic, not rate freshness or actual model usage.
"""
from decimal import Decimal

requests = 1000
input_tokens = 1000
input_rate = Decimal("0.05")
output_rate = Decimal("0.09")
baseline = (Decimal(requests * input_tokens) * input_rate
            + Decimal(requests * 1000) * output_rate) / Decimal(1000000)
print("Gemma 3 4B | eu-west-1 | standard | amazon_billed")
print("Rates from live screenshot: input $0.05/M; output $0.09/M")
print("Fixed assumptions: 1000 requests/month; 1000 input tokens/request")
print("output_tokens/request | input_USD | output_USD | total_USD | saving_USD | saving_percent")
for output_tokens in [1000, 500, 250]:
    input_charge = Decimal(requests * input_tokens) * input_rate / Decimal(1000000)
    output_charge = Decimal(requests * output_tokens) * output_rate / Decimal(1000000)
    total = input_charge + output_charge
    saving = baseline - total
    percent = saving / baseline * 100
    print(f"{output_tokens} | {input_charge:.4f} | {output_charge:.4f} | {total:.4f} | {saving:.4f} | {percent:.2f}%")
print("Scenario arithmetic only: actual usage, answer quality and current AWS rates are unverified.")
