"""Figure F2: positive rate and ECE by label definition, with state-cluster bands."""
import pandas as pd
from figstyle import plt, OI, RESULTS, save

H = pd.read_csv(RESULTS / 'heap' / 'sens_prev_ece_by_year.csv')
V = {'nominal|keep':('nominal $50K label',OI['verm'],'s','--'),
     'cpi_u|keep':('CPI-U, heap kept',OI['sky'],'o','-'),
     'cpi_u|remove':('CPI-U, heap removed',OI['blue'],'^','-')}
fig, ax = plt.subplots(1,2,figsize=(7,2.7))
for a, met, yl, l in zip(ax,('Prev','ECE'),('positive rate (ACSIncome)','ECE (frozen 2014 model)'),'ab'):
    for k, (n,c,m,ls) in V.items():
        d = H[(H.Variant==k)&(H.Metric==met)].sort_values('Year'); x = d.Year.astype(str)
        a.plot(x,d.Point,color=c,marker=m,ls=ls,ms=3,lw=1,label=n); a.fill_between(x,d.Lo,d.Hi,color=c,alpha=.18,lw=0)
    a.set_ylabel(yl); a.set_title(f'({l})',loc='left'); a.tick_params(axis='x',rotation=45)
h, l = ax[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.08))
fig.tight_layout(); save(fig,'F2_label_definition_prevalence_ece')
