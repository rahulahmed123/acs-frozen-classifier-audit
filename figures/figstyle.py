"""Shared plot style, names and paths for the figure scripts."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'
OUT = ROOT / 'figures' / 'out'
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({'font.size':8,'axes.labelsize':8,'xtick.labelsize':7,'ytick.labelsize':7,'legend.fontsize':6.5,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.2,
                     'grid.linewidth':.4,'pdf.fonttype':42,'ps.fonttype':42,'axes.titlesize':8})
OI = dict(orange='#E69F00',sky='#56B4E9',green='#009E73',blue='#0072B2',verm='#D55E00',purple='#CC79A7',black='#000000')
ST = {'frozen_marginal':(OI['verm'],'s','--','frozen, marginal'),
      'frozen_classwise':(OI['blue'],'o','-','frozen, class-wise'),
      'qupdate_classwise':(OI['black'],'^','-.','previous-year labels, class-wise'),
      'oracle_sameyear_marginal':(OI['orange'],'D',':','same-year oracle, marginal'),
      'retrain_lag_classwise':(OI['green'],'v','-','retrained on previous year, class-wise'),
      'intercept_qupdate_marginal':(OI['sky'],'P','--','intercept shift, marginal')}
NM = {'Income|nominal':'Income, nominal $50K','Income|cpi_dh':'Income, constant-dollar',
      'PublicCoverage|nominal':'PublicCoverage, nominal PINCP','PublicCoverage|real_pincp':'PublicCoverage, real PINCP',
      'Employment|nominal':'Employment (control)'}

def save(fig, name):
    fig.savefig(OUT / f'{name}.pdf', bbox_inches='tight')
    fig.savefig(OUT / f'{name}.png', dpi=300, bbox_inches='tight')
    plt.close(fig)
    print('saved', OUT / name)
