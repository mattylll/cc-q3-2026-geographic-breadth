"""Reproduce the invented draw-timing illustration with Python's standard library."""
import csv
import json
from decimal import Decimal
from pathlib import Path

BASE = Path(__file__).resolve().parent
inputs = json.loads((BASE / 'inputs.json').read_text())
n = inputs['construction_months']
cost = inputs['monthly_cost_gbp']
share = Decimal(inputs['assumed_reimbursement_share'])
lags = inputs['receipt_lags_months']
assert n > 0 and cost > 0 and 0 < share < 1
assert all(isinstance(x, int) and 0 <= x < n for x in lags)
draw_decimal = Decimal(cost) * share
assert draw_decimal == draw_decimal.to_integral_value(), 'This fixture uses whole GBP only.'
draw = int(draw_decimal)
horizon = n + max(lags)
schedule, events, summaries = [], [], []

for lag in lags:
    scenario = f'lag_{lag}'
    cumulative_cost = cumulative_draw = 0
    rows = []
    for month in range(1, horizon + 1):
        cost_paid = cost if month <= n else 0
        source_month = month - lag
        receipt = draw if 1 <= source_month <= n else 0
        cumulative_cost += cost_paid
        pre = cumulative_cost - cumulative_draw
        events.append(dict(scenario=scenario, month=month, sequence=1, event='cost_paid_before_draw', cash_out_gbp=cost_paid, cash_in_gbp=0, cumulative_gap_gbp=pre))
        cumulative_draw += receipt
        post = cumulative_cost - cumulative_draw
        events.append(dict(scenario=scenario, month=month, sequence=2, event='scheduled_draw_received', cash_out_gbp=0, cash_in_gbp=receipt, cumulative_gap_gbp=post))
        row = dict(scenario=scenario, receipt_lag_months=lag, month=month, construction_cost_gbp=cost_paid, scheduled_draw_gbp=receipt, cumulative_cost_gbp=cumulative_cost, cumulative_draw_gbp=cumulative_draw, cash_gap_before_draw_gbp=pre, cash_gap_month_end_gbp=post)
        # Independent closed forms verify the event recurrence at every point.
        assert cumulative_cost == min(month, n) * cost
        assert cumulative_draw == max(0, min(month - lag, n)) * draw
        assert pre == min(month, n) * cost - max(0, min(month - 1 - lag, n)) * draw
        assert post == min(month, n) * cost - max(0, min(month - lag, n)) * draw
        assert 0 <= cumulative_draw <= n * draw
        assert pre >= post >= 0
        rows.append(row)
    schedule.extend(rows)
    peak_pre = max(x['cash_gap_before_draw_gbp'] for x in rows)
    peak_end = max(x['cash_gap_month_end_gbp'] for x in rows)
    assert peak_pre == n * cost - (n - 1 - lag) * draw
    assert peak_end == n * cost - (n - lag) * draw
    assert cumulative_cost == n * cost and cumulative_draw == n * draw
    assert rows[-1]['cash_gap_month_end_gbp'] == n * (cost - draw)
    summaries.append(dict(scenario=scenario, receipt_lag_months=lag, total_construction_cost_gbp=cumulative_cost, total_drawn_debt_gbp=cumulative_draw, peak_month_end_gap_gbp=peak_end, peak_cost_before_draw_gap_gbp=peak_pre, difference_between_peak_measures_gbp=peak_pre-peak_end, residual_gap_after_all_scheduled_draws_gbp=rows[-1]['cash_gap_month_end_gbp'],first_month_of_peak_pre_draw=min(x['month'] for x in rows if x['cash_gap_before_draw_gbp']==peak_pre)))

def write_csv(name, rows):
    with (BASE / name).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

write_csv('monthly-schedule.csv', schedule)
write_csv('event-ledger.csv', events)
write_csv('scenario-summary.csv', summaries)
results = dict(model_id=inputs['model_id'], kind=inputs['kind'], months_per_scenario=horizon, monthly_rows=len(schedule), event_rows=len(events), summary_rows=len(summaries), assumed_monthly_draw_gbp=draw, total_cost_gbp=n*cost, total_drawn_debt_gbp=n*draw, residual_cost_gap_gbp=n*(cost-draw), scenarios=summaries, assertions='Event recurrence reconciled to independent cumulative closed forms and peak identities; exact whole-GBP arithmetic.')
(BASE / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
