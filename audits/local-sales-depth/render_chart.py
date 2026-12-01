from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
rows = list(csv.DictReader((ROOT / 'backing/property-type-summary.csv').open()))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':'#132e43','axes.labelcolor':'#132e43','xtick.color':'#53616d','ytick.color':'#132e43'})
fig, ax = plt.subplots(figsize=(13.33,7.5),dpi=120)
fig.patch.set_facecolor('#f8f6ef');ax.set_facecolor('#f8f6ef')
fig.subplots_adjust(left=.20,right=.87,top=.66,bottom=.29)
names=[r['property_type'] for r in rows]
values=[float(r['share_of_explicit_positive_cells_pct']) for r in rows]
bars=ax.barh(names,values,color=['#b8c8cf']*3+['#087f83'],height=.58)
ax.invert_yaxis();ax.set_xlim(0,60);ax.set_xticks([0,10,20,30,40,50,60],['0%','10%','20%','30%','40%','50%','60%'])
ax.set_xlabel('Share of explicitly reported positive district/property-type count cells',labelpad=14)
ax.grid(axis='x',color='#dce2e2',linewidth=.8);ax.set_axisbelow(True);ax.tick_params(axis='y',length=0,pad=14);ax.tick_params(axis='x',length=0,pad=9)
for spine in ax.spines.values():spine.set_visible(False)
for bar, r, value in zip(bars, rows, values):
 ax.text(value+1.1,bar.get_y()+bar.get_height()/2,f"{value:.1f}%  ({r['cells_with_1_to_19_records']}/{r['explicit_positive_type_count_cells']})",ha='left',va='center',fontweight='bold',fontsize=12)
fig.text(.055,.95,'CONSTRUCTION CAPITAL  /  Q3 EVIDENCE AUDIT',fontsize=11,fontweight='bold',color='#087f83',va='top')
fig.text(.055,.88,'Half of the reported flat-count cells\ncontain only 1 to 19 records',fontsize=27,fontweight='bold',linespacing=1.15,va='top')
fig.text(.055,.73,'A count flag for checking evidence depth, not a minimum for valuation or lending.',fontsize=13,color='#53616d',va='top')
fig.text(.055,.15,'Fixed source edition: 5 October 2026. Latest transaction: 28 August 2026. No September records.',fontsize=11,fontweight='bold',va='top')
fig.text(.055,.11,'317 district labels have positive all-type counts; type-specific denominators differ.\nAbsent keys are excluded and retained separately. Counts are not matched valuation comparables.',fontsize=10.8,linespacing=1.5,color='#53616d',va='top')
fig.text(.055,.025,'Source: Construction Capital Q3 export of HM Land Registry Price Paid Data. HMLR-derived data OGL v3.0; original chart CC BY 4.0. Prepared 30 November 2026.',fontsize=8.5,color='#53616d',va='top')
fig.savefig(ROOT/'local-sales-depth.png',facecolor=fig.get_facecolor())
fig.savefig(ROOT/'local-sales-depth.svg',facecolor=fig.get_facecolor())
