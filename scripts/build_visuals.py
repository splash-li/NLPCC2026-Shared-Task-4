"""Rebuild charts from the official result CSV and transcribed paper table.
Requires matplotlib. Run from the repository root: python scripts/build_visuals.py
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/visuals'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#cbd5e1','text.color':'#152b47','axes.labelcolor':'#526479','xtick.color':'#526479','ytick.color':'#152b47','savefig.facecolor':'#ffffff'})
rows = list(csv.DictReader((ROOT/'results.csv').open()))
fig, axes = plt.subplots(1,2,figsize=(16,8.8), gridspec_kw={'wspace':.64})
for track, ax, color, title in [(1,axes[0],'#2463ad','Macro-asset allocation'),(2,axes[1],'#008e89','Sector rotation')]:
    rr=[r for r in rows if int(r['track'])==track]
    values=[float(r['b_sharpe_ratio']) for r in rr]
    ax.barh(range(len(rr)),values,color=[color if i==0 else '#93b5d7' if track==1 else '#87c9c5' for i in range(len(rr))],height=.61,zorder=3)
    ax.set_yticks(range(len(rr)),[f"{r['rank']:>2}  {r['system']}" for r in rr],fontsize=10)
    ax.invert_yaxis(); ax.set_xlim(-2.1,2.3); ax.axvline(0,color='#7890a6',lw=.8)
    ax.xaxis.set_major_locator(MultipleLocator(1));ax.grid(axis='x',color='#e8eef4',zorder=0)
    ax.tick_params(axis='y',length=0,pad=10)
    ax.set_title(f'TRACK {track}  /  {title}',loc='left',fontweight='bold',fontsize=13,pad=24)
    ax.set_xlabel('B-board Sharpe ratio',labelpad=12)
    for i,v in enumerate(values): ax.text(v+(.06 if v>=0 else -.06),i,f'{v:.2f}',va='center',ha='left' if v>=0 else 'right',fontsize=10,fontweight='bold' if i==0 else 'normal')
fig.suptitle('Final competition results',x=.055,y=.975,ha='left',fontsize=24,fontweight='bold')
fig.text(.055,.913,'Hidden 2026 B-board  |  January 1 - June 1  |  All valid entries',fontsize=12,color='#526479')
fig.text(.055,.025,'Source: overview paper, official leaderboard tables / results.csv. Order follows unrounded official scores; labels are rounded.',fontsize=10,color='#526479')
fig.subplots_adjust(left=.17,right=.965,bottom=.12,top=.83)
fig.savefig(OUT/'final-results.png',dpi=160);plt.close(fig)
# Full baseline rows: values reproduced from the overview paper's unified baseline table.
base=list(csv.DictReader((OUT/'baseline-bboard.csv').open()))
fig,axes=plt.subplots(1,2,figsize=(15,8.5),gridspec_kw={'wspace':.1})
colors={'CPA':'#2867ae','Quantitative':'#008e89','Market':'#8594a6'}
for t,ax in enumerate(axes,1):
    values=[float(r[f'track{t}_sharpe']) for r in base]
    ax.barh(range(len(base)),values,color=[colors[r['family']] for r in base],height=.62,zorder=3)
    ax.set_yticks(range(len(base)),[r['baseline'] for r in base] if t==1 else ['']*len(base),fontsize=10)
    ax.invert_yaxis();ax.set_xlim(-1.15,1.35);ax.axvline(0,color='#7890a6',lw=.8);ax.grid(axis='x',color='#e8eef4',zorder=0)
    ax.tick_params(axis='y',length=0,pad=10);ax.set_xlabel('B-board Sharpe ratio',labelpad=10)
    ax.set_title('Track 1: Macro-asset allocation' if t==1 else 'Track 2: Sector rotation',loc='left',fontweight='bold',fontsize=13,pad=22)
    for i,v in enumerate(values):ax.text(v+(.04 if v>=0 else -.04),i,f'{v:.2f}',va='center',ha='left' if v>=0 else 'right',fontsize=10)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=c,label=l) for l,c in colors.items()],loc='upper right',bbox_to_anchor=(.97,.927),ncol=3,frameon=False,fontsize=10)
fig.suptitle('Same CPA workflow. Different model behavior.',x=.045,y=.975,ha='left',fontsize=23,fontweight='bold')
fig.text(.045,.915,'Organizer baselines  |  2026 B-board  |  10 LLMs + 4 quantitative / market references',fontsize=11,color='#526479')
fig.text(.045,.025,'Source: overview paper, unified organizer baseline table. CPA = Compression - Perception - Allocation. B&H = buy and hold.',fontsize=10,color='#526479')
fig.subplots_adjust(left=.2,right=.97,bottom=.12,top=.81)
fig.savefig(OUT/'baseline-comparison.png',dpi=160);plt.close(fig)
