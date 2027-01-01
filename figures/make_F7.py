"""Figure F7: shift-aware baselines against the update arms (from baselines_ci_long.csv)."""
import pandas as pd
from figstyle import plt, RESULTS, save

B = pd.read_csv(RESULTS / 'baselines' / 'baselines_ci_long.csv')
B = B[B.Metric == 'Cov_Y1']
plt.rcParams.update({'axes.grid': False})

rows = [('Income|nominal', 'ACSIncome, nominal label', (.70, .95)),
        ('PublicCoverage|nominal', 'ACSPublicCoverage, nominal', (.55, .95))]
cols = [('marginal', 'marginal thresholds'), ('classwise', 'class-wise thresholds')]
lines = [('frozen_{}', 'Frozen 2014 thresholds', '#7F7F7F', '-'),
         ('ref_prevyear_{}', 'Previous-year labels (5,000)', '#0072B2', '-'),
         ('wcp_{}_rho0.5', r'Weighted CP ($\rho$ = 0.5, 5,000 per year)', '#D55E00', '-'),
         ('aci_{}', 'ACI (full label stream)', '#009E73', '--')]

fig, ax = plt.subplots(2, 2, figsize=(7, 4.6), sharex=True)
for i, (scn, title, ylim) in enumerate(rows):
    for j, (kind, kname) in enumerate(cols):
        a = ax[i, j]
        for arm, lab, c, ls in lines:
            d = B[(B.Scenario == scn) & (B.Arm == arm.format(kind))].sort_values('Year')
            x = d.Year.astype(str)
            a.plot(x, d.Point, color=c, ls=ls, marker='o', ms=3, lw=1, label=lab)
            a.fill_between(x, d.Lo, d.Hi, color=c, alpha=.15, lw=0)
        a.axhline(.9, color='black', lw=.7, ls=':')
        a.set_ylim(*ylim)
        a.set_title(f'{title}, {kname}')
    ax[i, 0].set_ylabel('Positive-class coverage')
h, l = ax[0, 0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(.5, -.07))
fig.tight_layout()
save(fig, 'F7_baselines_trajectories')
