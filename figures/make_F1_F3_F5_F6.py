"""Figures F1, F3, F5 and F6 from the Step 6 state-cluster interval CSVs."""
import numpy as np, pandas as pd
from matplotlib.lines import Line2D
from figstyle import plt, OI, ST, NM, RESULTS, save

S = RESULTS / 'step6_policy_origin'
P = pd.read_csv(S / 'step6_policy_ci_long.csv')
D = pd.read_csv(S / 'step6_origin_deficits_ci.csv')

def sel(s, arm, b):
    return P[(P.Scenario==s)&(P.Arm==arm)&(P.Budget==b)&(P.Metric=='Cov_Y1')].sort_values('Year')

S4 = ['Income|nominal','Income|cpi_dh','PublicCoverage|nominal','Employment|nominal']

# F1
fig, ax = plt.subplots(2,2,figsize=(7,4.6),sharex=True)
for a, s, l in zip(ax.flat, S4, 'abcd'):
    for arm, b in (('frozen_marginal',0),('frozen_classwise',0),('qupdate_classwise',5000),('oracle_sameyear_marginal',5000)):
        c, m, ls, lab = ST[arm]; d = sel(s,arm,b); x = d.Year.astype(str)
        a.plot(x,d.Point,color=c,marker=m,ls=ls,ms=3,lw=1,label=lab); a.fill_between(x,d.Lo,d.Hi,color=c,alpha=.18,lw=0)
    a.axhline(.9,color='gray',lw=.7,ls=(0,(1,2))); a.set_title(f'({l}) {NM[s]}',loc='left'); a.set_ylim(.5,.95)
    a.tick_params(axis='x',rotation=45)
for a in ax[:,0]: a.set_ylabel('positive-class coverage')
h, l = ax[0,0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=2,frameon=False,bbox_to_anchor=(.5,-.07))
fig.tight_layout(); save(fig,'F1_frozen_vs_oracle_trajectories')

# F3 label budget
fig, ax = plt.subplots(1,4,figsize=(7,2.3),sharey=True)
for a, s, l in zip(ax, S4, 'abcd'):
    for arm in ('qupdate_classwise','intercept_qupdate_marginal','oracle_sameyear_marginal'):
        c, m, ls, lab = ST[arm]
        d = P[(P.Scenario==s)&(P.Arm==arm)&(P.Year==2023)&(P.Metric=='Cov_Y1')&(P.Budget>0)].sort_values('Budget')
        a.errorbar(d.Budget,d.Point,yerr=[d.Point-d.Lo,d.Hi-d.Point],color=c,marker=m,ls=ls,ms=3,lw=1,capsize=1.5,elinewidth=.6,label=lab)
    for arm in ('frozen_marginal','frozen_classwise','retrain_lag_classwise'):
        c, m, ls, lab = ST[arm]
        a.axhline(sel(s,arm,0).query('Year==2023').Point.iloc[0],color=c,ls=ls,lw=.7,alpha=.9,label=lab)
    a.axhline(.9,color='gray',lw=.7,ls=(0,(1,2))); a.set_xscale('log'); a.set_xlabel('previous-year labels')
    a.set_title(f'({l}) {NM[s].split(",")[0]}'+(', constant-dollar' if 'cpi' in s else ''),loc='left',fontsize=7); a.set_ylim(.5,.95)
ax[0].set_ylabel('positive-class coverage, 2023')
h, l = ax[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.2))
fig.tight_layout(); save(fig,'F3_label_budget_2023')

# F5 deficit vs prevalence change and horizon
d = D[D.Arm=='marginal'].copy(); d['h'] = d.Year-d.Origin; d['ad'] = d.dPos_pp_pt.abs()
col = {'Income|nominal':OI['blue'],'Income|cpi_dh':OI['sky'],'PublicCoverage|nominal':OI['green'],'PublicCoverage|real_pincp':OI['orange'],'Employment|nominal':OI['verm']}
mk = {'Income|nominal':'o','Income|cpi_dh':'s','PublicCoverage|nominal':'^','PublicCoverage|real_pincp':'v','Employment|nominal':'D'}
fig, ax = plt.subplots(1,2,figsize=(7,2.9),sharey=True)
for a, x, xl, l in zip(ax,('ad','h'),('absolute change in positive rate since origin (pp)','horizon (years)'),'ab'):
    for s in col:
        t = d[d.Scenario==s]
        for sp, fill in ((False,True),(True,False)):
            u = t[t.Spans2020==sp]
            a.errorbar(u[x],u.Y1_deficit_pp_pt,yerr=[u.Y1_deficit_pp_pt-u.Y1_deficit_pp_lo,u.Y1_deficit_pp_hi-u.Y1_deficit_pp_pt],
                       fmt=mk[s],ms=3.5,color=col[s],mfc=col[s] if fill else 'white',elinewidth=.4,capsize=0,alpha=.9,label=NM[s] if (not sp) else None)
    a.set_xlabel(xl); a.set_title(f'({l})',loc='left'); a.axhline(0,color='gray',lw=.6)
ax[0].set_ylabel('positive-class coverage deficit (pp)'); h, l = ax[0].get_legend_handles_labels()
h += [Line2D([],[],marker='o',ls='',mfc='white',mec='k',ms=3.5)]; l += ['hollow: pair spans 2020']
fig.legend(h,l,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,-.14)); fig.tight_layout()
save(fig,'F5_deficit_vs_prevalence_and_horizon')

# F6 structural vs shift
fig, ax = plt.subplots(1,2,figsize=(7,2.5),sharey=True)
for a, yr in zip(ax,(2018,2023)):
    st, sh = [], []
    for s in S4:
        o = sel(s,'oracle_sameyear_marginal',5000).query('Year==@yr').Point.iloc[0]
        f = sel(s,'frozen_marginal',0).query('Year==@yr').Point.iloc[0]
        st.append((.9-o)*100); sh.append((o-f)*100)
    x = np.arange(4); a.bar(x,st,color=OI['orange'],label='structural: 0.90 minus same-year oracle marginal')
    a.bar(x,sh,bottom=np.maximum(st,0),color=OI['verm'],hatch='///',edgecolor='white',lw=0,label='shift-induced: oracle minus frozen marginal')
    a.set_xticks(x); a.set_xticklabels(['Income\nnominal','Income\nconst.-$','Public\nCoverage','Employment'],fontsize=6.5)
    a.set_title(f'({"ab"[yr==2023]}) {yr}',loc='left'); a.axhline(0,color='k',lw=.5)
ax[0].set_ylabel('positive-class shortfall (pp)')
h, l = ax[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=1,frameon=False,bbox_to_anchor=(.5,-.17))
fig.tight_layout(); save(fig,'F6_structural_vs_shift')
