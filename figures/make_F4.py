"""Figure F4: worst RAC1P x class cell coverage.

Needs results/group/group_conditional_arms_2014_2023.csv and
results/group/group_class_cell_diagnostic_2014_2023.csv.
"""
import numpy as np, pandas as pd
from figstyle import plt, OI, ST, NM, RESULTS, save

ST = dict(ST)
ST.update({'frozen_grpcls_rac1p':(OI['purple'],'X','-','frozen, group x class'),
           'lag_classwise':(OI['black'],'^','-.','previous-year thresholds, class-wise'),
           'retrain_grpcls_rac1p':(OI['green'],'v','--','retrained, group x class')})
A = pd.read_csv(RESULTS / 'group' / 'group_conditional_arms_2014_2023.csv')
D = pd.read_csv(RESULTS / 'group' / 'group_class_cell_diagnostic_2014_2023.csv')
arms = ['frozen_marginal','frozen_classwise','lag_classwise','frozen_grpcls_rac1p','retrain_grpcls_rac1p']
S3 = ['Income|nominal','Income|cpi_dh','PublicCoverage|nominal']
fig, ax = plt.subplots(2,2,figsize=(7,5)); ax = ax.flat
for a, s, l in zip(ax,S3,'abc'):
    for arm in arms:
        c, m, ls, lab = ST[arm]; d = A[(A.Scenario==s)&(A.Arm==arm)].sort_values('Year'); x = d.Year.astype(str)
        a.plot(x,d.Worst_cell,color=c,marker=m,ls=ls,ms=3,lw=1,label=lab); a.fill_between(x,d.Worst_cell_lo,d.Worst_cell_hi,color=c,alpha=.18,lw=0)
    a.axhline(.9,color='gray',lw=.7,ls=(0,(1,2))); a.set_ylim(.3,.95); a.set_title(f'({l}) {NM[s]}',loc='left')
    a.tick_params(axis='x',rotation=45); a.set_ylabel('worst RAC1P x class cell coverage')
b = ax[3]; w = .38
for i, yr in enumerate((2018,2023)):
    v = [D[(D.Scenario==s)&(D.Year==yr)&(D.Family=='RAC1P x class')&(D.Arm=='frozen_marginal')].N.min() for s in NM]
    b.bar(np.arange(5)+(i-.5)*w,v,w,color=[OI['sky'],OI['blue']][i],label=str(yr))
b.axhline(300,color='k',ls=(0,(1,2)),lw=.7,label='MIN_EVAL_CELL = 300')
b.set_xticks(range(5)); b.set_xticklabels(['Inc.\nnom.','Inc.\nconst.','PubCov\nnom.','PubCov\nreal','Empl.'],fontsize=6.5)
b.set_ylabel('rows in smallest evaluated cell'); b.set_title('(d) smallest evaluated cell',loc='left'); b.legend(frameon=False,fontsize=6.5)
h, l = ax[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.07))
fig.tight_layout(); save(fig,'F4_worst_cell_trajectory')
