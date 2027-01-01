"""Fig8: worst group-by-class cell under different 2014 split designs. Fig9: three model families by year."""
import os, sys
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
here = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(here, "..", "results"); O = os.path.join(here, "out"); os.makedirs(O, exist_ok=True)
plt.rcParams.update({"font.size": 8, "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})
BLACK, BLUE, GREEN, VERM, PURP = "#000000", "#0072B2", "#009E73", "#D55E00", "#CC79A7"
YEARS = [2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023]; X = list(range(len(YEARS)))
def axis(ax):
    ax.set_xticks(X); ax.set_xticklabels([str(y)[2:] for y in YEARS]); ax.set_xlabel("Target year (20xx)"); ax.axvline(4.5, color="#999999", lw=0.8, ls="--")
def save(fig, n):
    fig.savefig(os.path.join(O, n + ".pdf"), bbox_inches="tight"); fig.savefig(os.path.join(O, n + ".png"), dpi=300, bbox_inches="tight"); plt.close(fig)

B = pd.read_csv(os.path.join(R, "step4", "step4_B_summary.csv")); B = B[(B.Arm == "frozen_grpcls_rac1p") & B.Year.isin(YEARS)]
print(B.groupby(["Split", "Eval"]).size())
def line(split, ev): return B[(B.Split == split) & (B.Eval == ev)].groupby("Year").Worst_cell.mean().reindex(YEARS)
held = [e for e in B[B.Split == "state"].Eval.unique() if e != "all_states"][0]
fig, ax = plt.subplots(figsize=(4.7, 2.9))
for split, ev, lab, c, m, ls in [("random_row", "all_states", "Random rows (main design)", BLACK, "o", "-"), ("household", "all_states", "Household groups", BLUE, "s", "--"),
                                 ("puma", "all_states", "PUMA groups", GREEN, "^", "-."), ("state", "all_states", "State-grouped split, all 50 states", VERM, "D", "-"),
                                 ("state", held, "State-grouped split, 10 held-out states", PURP, "v", ":")]:
    v = line(split, ev); assert v.notna().all(), (split, ev); ax.plot(X, v.values, color=c, marker=m, ms=3.5, ls=ls, label=lab)
    print(split, ev, v.round(3).tolist())
ax.axhline(0.90, color="k", lw=0.7, ls=":"); axis(ax); ax.set_ylabel("Worst RAC1P x class cell coverage"); ax.set_ylim(0.75, 0.91)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, fontsize=7); save(fig, "F8_split_design")

A = pd.read_csv(os.path.join(R, "step5", "step5_arms.csv")); A = A[(A.Scenario == "Income|nominal") & (A.Origin == 2014) & A.Year.isin(YEARS)]
fig, axs = plt.subplots(1, 3, figsize=(6.9, 2.4))
for ax, (arm, col, title) in zip(axs, [("frozen_marginal", "Cov_Y1", "(a) Marginal, positive class"), ("frozen_classwise", "Cov_Y1", "(b) Class-wise, positive class"),
                                       ("frozen_grpcls_rac1p", "Worst_cell", "(c) Group x class, worst cell")]):
    for fam, lab, c, m, ls in [("xgb", "XGBoost", BLACK, "o", "-"), ("lgbm", "LightGBM", BLUE, "s", "--"), ("logistic", "Logistic regression", VERM, "^", "-.")]:
        g = A[(A.Arm == arm) & (A.Model == fam)].groupby("Year")[col].agg(["mean", "min", "max"]).reindex(YEARS)
        ax.errorbar(X, g["mean"], yerr=[g["mean"] - g["min"], g["max"] - g["mean"]], color=c, marker=m, ms=3, ls=ls, lw=1, capsize=1.5, label=lab)
    ax.set_title(title, fontsize=8); axis(ax)
axs[0].set_ylabel("Coverage"); axs[1].legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.27), ncol=3); fig.tight_layout(w_pad=1.2); save(fig, "F9_model_families")
