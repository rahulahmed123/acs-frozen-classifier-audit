"""Power figures for the SHAP drift vs coverage deficit tests (Appendix C).

Data are simulated as bivariate normal with correlation rho (Pearson).
All tests are two-sided Spearman tests at the 5% level.

Designs
  n = 6    primary test, exact permutation critical value
  n = 12   one year at a time, exact critical value 0.587 (standard table)
  n = 48   48 cells treated as independent, simulated critical value
  within   12 groups x 4 years; subtract group means, then Spearman over the
           48 cells (the observed statistic); simulated critical value;
           years within a group are independent

Requires numpy and scipy. Run: python power_simulation.py
"""
import itertools

import numpy as np
from scipy.stats import rankdata

SEED = 1
B = 100_000          # replications for critical values and reported power
B_SEARCH = 40_000    # replications per step of the 80% power search
ALPHA = 0.05

rng = np.random.default_rng(SEED)


def pearson_rows(a, b):
    a = a - a.mean(axis=1, keepdims=True)
    b = b - b.mean(axis=1, keepdims=True)
    return (a * b).sum(axis=1) / np.sqrt((a * a).sum(axis=1) * (b * b).sum(axis=1))


def spearman_rows(x, y):
    return pearson_rows(rankdata(x, axis=1), rankdata(y, axis=1))


def draw(rho, shape):
    x = rng.standard_normal(shape)
    y = rho * x + np.sqrt(1 - rho**2) * rng.standard_normal(shape)
    return x, y


def independent(n):
    return lambda rho, reps: spearman_rows(*draw(rho, (reps, n)))


def within_group(rho, reps, groups=12, years=4):
    x, y = draw(rho, (reps, groups, years))
    x = (x - x.mean(axis=2, keepdims=True)).reshape(reps, -1)
    y = (y - y.mean(axis=2, keepdims=True)).reshape(reps, -1)
    return spearman_rows(x, y)


def exact_critical(n):
    """Smallest |rho_s| with exact two-sided p < ALPHA (small n only)."""
    base = np.arange(n, dtype=float)
    perms = np.array(list(itertools.permutations(base)))
    r = np.abs(pearson_rows(np.broadcast_to(base, perms.shape), perms))
    for c in np.unique(r.round(10)):
        if (r >= c - 1e-9).mean() < ALPHA:
            return c - 1e-9
    raise ValueError("no critical value for this n")


def power(stat, crit, rho, reps=B):
    return float((np.abs(stat(rho, reps)) >= crit).mean())


def rho_for_power(stat, crit, target=0.8):
    lo, hi = 0.0, 0.999
    for _ in range(12):
        mid = (lo + hi) / 2
        if power(stat, crit, mid, B_SEARCH) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def simulated_critical(stat):
    return float(np.quantile(np.abs(stat(0.0, B)), 1 - ALPHA))


if __name__ == "__main__":
    print("exact two-sided p, n = 4, |rho_s| = 1:", round(2 / 24, 3))
    designs = [
        ("n = 6", independent(6), exact_critical(6)),
        ("n = 12", independent(12), 0.587 - 5e-4),
        ("n = 48", independent(48), None),
        ("within", within_group, None),
    ]
    for name, stat, crit in designs:
        if crit is None:
            crit = simulated_critical(stat)
        print(f"{name:7s} critical {crit:.3f} | rho for 80% power {rho_for_power(stat, crit):.2f}")
        if name == "within":
            for rho in (0.2, 0.3, 0.4, 0.5, 0.6):
                print(f"        power at rho {rho}: {power(stat, crit, rho):.2f}")
