"""Draw the six checked hypothetical peak comparisons, with no market-data claim."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

b=Path(__file__).resolve().parent
rows=json.loads((b/'backing/results.json').read_text())['scenarios']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
fig,ax=plt.subplots(figsize=(12.8,7.2),dpi=150)
fig.patch.set_facecolor('#F7F4EE');ax.set_facecolor('#F7F4EE')
fig.subplots_adjust(left=.21,right=.92,top=.70,bottom=.31)
for i,r in enumerate(rows):
 ax.barh(i-.14,r['peak_month_end_gap_gbp']/1000,height=.23,color='#B8C7CE',label='Largest month-end gap' if i==0 else None)
 ax.barh(i+.14,r['peak_cost_before_draw_gap_gbp']/1000,height=.23,color='#087F82',label='Largest cost-before-draw gap' if i==0 else None)
 for offset,field in [(-.14,'peak_month_end_gap_gbp'),(.14,'peak_cost_before_draw_gap_gbp')]:
  value=r[field]/1000;ax.text(value+8,i+offset,f'£{value:,.0f}k',va='center',fontsize=11,fontweight='bold',color='#16313C')
ax.set_yticks(range(3),['Same-month receipt','One month later','Two months later'])
ax.invert_yaxis();ax.set_xlim(0,745);ax.set_xticks(range(0,701,100));ax.set_xlabel('Modelled cash gap (£000)',labelpad=9)
ax.grid(axis='x',color='#E0E1DB',linewidth=.6);ax.set_axisbelow(True)
ax.tick_params(axis='both',length=0,pad=9)
for s in ax.spines.values():s.set_visible(False)
fig.text(.08,.94,'CONSTRUCTION CAPITAL  /  DEVELOPMENT FINANCE',color='#087F82',fontsize=10,fontweight='bold')
fig.text(.08,.845,'A month-end forecast can miss\nthe cash needed before a draw arrives',color='#16313C',fontsize=23,fontweight='bold',linespacing=1.15)
fig.text(.08,.755,'Invented construction-only example. Costs are paid before each scheduled receipt.',color='#51626A',fontsize=11)
handles,labels=ax.get_legend_handles_labels();fig.legend(handles,labels,loc='lower left',bbox_to_anchor=(.08,.18),frameon=False,ncol=2,fontsize=10)
fig.text(.08,.135,'Same costs (£1.5m) and assumed debt receipts (£1.2m) in every case. Debt is still outstanding.',fontsize=10,color='#16313C')
fig.text(.08,.075,'Ten £150k cost periods; assumed £120k receipt per cost period. No land, interest, fees, tax or sales.\nTiming choices and amounts are hypothetical, not lender terms or recommended cash reserves.',fontsize=9,color='#51626A',linespacing=1.6)
fig.text(.08,.018,'Matt Lenzie / Construction Capital | CC-DF-2026Q3-A14 | 2 December 2026 | Original chart CC BY 4.0',fontsize=8,color='#65747A')
fig.savefig(b/'drawdown-cash-gap.png',facecolor=fig.get_facecolor())
fig.savefig(b/'drawdown-cash-gap.svg',facecolor=fig.get_facecolor())
print('Rendered checked chart: drawdown-cash-gap.png and .svg')
