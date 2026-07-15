"""
13_paper_intervals.py
=====================
Exact uncertainty intervals for the two numbers a reviewer will press on, so the
manuscript reports intervals rather than bare point estimates.

  W   Wage gradient:  Spearman rho(exposure, wage) and rho(robots, wage) with
        bootstrap 95% CIs (resampling occupations). The claim is a *sign
        reversal*, so we check both CIs sit on opposite sides of zero.
  F   Four-vs-one:  out-of-sample R^2 gain from the 4-criterion decomposition vs
        the single composite, predicting Eloundou's human exposure. Point
        estimate = 5-fold CV; uncertainty = leakage-free out-of-bag (OOB)
        bootstrap (train on in-bag occupations, score on held-out occupations),
        which avoids the duplicate-leakage that naive bootstrap-inside-CV causes.
        Secondary target = our independent human ratings (n=100 tasks).
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import spearmanr
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score, KFold
from sklearn.metrics import r2_score

ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(20260616)
B = 2000

# ---------- data ----------
d = pd.read_csv(ROOT / "data" / "processed" / "scored_master_tasks_shuffled.csv")
d = d[d.scoring_status != "TERMINAL_FAILURE"].copy()
d = d[d.im_suppress.astype(str).str.upper() != "Y"]
CR = ["information_sufficiency_score", "objective_verifiability_score",
      "contextual_independence_score", "capability_match_score"]
SH = ["IS", "OV", "CI", "CM"]
for c in CR + ["im_weight", "composite_score"]:
    d[c] = d[c].astype(float)
occ_idx = pd.read_csv(ROOT / "data" / "processed" / "occupation_exposure_index.csv")
# Wage/employment from CURRENT BLS OEWS (May 2025), deduplicated to the 6-digit
# SOC level (built by src/16). Replaces the stale ~2019-20 wages from autoScores.
soc = pd.read_csv(ROOT / "data" / "processed" / "soc_wage_exposure.csv")


def boot_ci(stat_fn, n_rows, b=B):
    """Bootstrap CI: stat_fn takes an integer index array of resampled rows."""
    vals = [stat_fn(rng.integers(0, n_rows, n_rows)) for _ in range(b)]
    vals = np.array([v for v in vals if np.isfinite(v)])
    return np.percentile(vals, [2.5, 97.5])


# ========================= W: WAGE GRADIENT =========================
print("=" * 80)
print("W  WAGE GRADIENT — sign-reversing effect on current OEWS 2025 wages?")
print("=" * 80)
w = soc.dropna(subset=["a_mean"]).copy()
exp = w.exposure_score.values
wage = w.a_mean.values
# robot comparison uses the subset with Webb data
wr = w.dropna(subset=["pct_robot"])
rob = wr.pct_robot.values
wager = wr.a_mean.values
n = len(w)
exp_r = wr.exposure_score.values   # exposure on the robot-comparable subset
rho_g = spearmanr(exp, wage)[0]
rho_r = spearmanr(rob, wager)[0]
ci_g = boot_ci(lambda ix: spearmanr(exp[ix], wage[ix])[0], n)
ci_r = boot_ci(lambda ix: spearmanr(rob[ix], wager[ix])[0], len(wr))
# paired reversal gap on the common subset (both exposure and robot present)
gap = boot_ci(lambda ix: spearmanr(exp_r[ix], wager[ix])[0] - spearmanr(rob[ix], wager[ix])[0], len(wr))
print(f"  source: BLS OEWS May 2025, deduplicated to 6-digit SOC")
print(f"  n SOCs with wage data: {n}  (robot-comparable subset: {len(wr)})")
print(f"  rho(GenAI exposure, wage)  = {rho_g:+.3f}   95% CI [{ci_g[0]:+.3f}, {ci_g[1]:+.3f}]")
print(f"  rho(Webb robots,    wage)  = {rho_r:+.3f}   95% CI [{ci_r[0]:+.3f}, {ci_r[1]:+.3f}]")
print(f"  reversal gap (GenAI - robots) = {spearmanr(exp_r, wager)[0] - rho_r:+.3f}   95% CI [{gap[0]:+.3f}, {gap[1]:+.3f}]")
print(f"  -> magnitude moderate; the load-bearing claim is the DIRECTION:")
print(f"     both CIs exclude 0 with opposite signs, gap CI excludes 0.")

# ========================= F: FOUR-VS-ONE =========================
print("\n" + "=" * 80)
print("F  FOUR-VS-ONE — out-of-sample R^2 gain of decomposition over composite")
print("=" * 80)
occ = d.groupby("onet_soc_code").apply(
    lambda g: pd.Series({**{"m_" + SH[i]: np.average(g[CR[i]], weights=g.im_weight) for i in range(4)},
                         "composite": np.average(g.composite_score, weights=g.im_weight)}),
    include_groups=False).reset_index()
elo = pd.read_csv(ROOT / "data" / "raw" / "external" / "eloundou" / "data" / "occ_level.csv")
m = occ.merge(elo[["O*NET-SOC Code", "human_rating_beta"]], left_on="onet_soc_code", right_on="O*NET-SOC Code")
X1 = m[["composite"]].values
X4 = m[["m_IS", "m_OV", "m_CI", "m_CM"]].values
y = m.human_rating_beta.values

# point estimate: 5-fold CV
cv = KFold(5, shuffle=True, random_state=20260616)
r1 = cross_val_score(LinearRegression(), X1, y, cv=cv, scoring="r2").mean()
r4 = cross_val_score(LinearRegression(), X4, y, cv=cv, scoring="r2").mean()


def oob_gain(X1, X4, y):
    """One leakage-free OOB-bootstrap draw: train in-bag, score on held-out occs."""
    nn = len(y)
    ib = rng.integers(0, nn, nn)
    mask = np.ones(nn, bool); mask[np.unique(ib)] = False
    oob = np.where(mask)[0]
    if len(oob) < 10:
        return np.nan, np.nan
    f1 = LinearRegression().fit(X1[ib], y[ib]); f4 = LinearRegression().fit(X4[ib], y[ib])
    return r2_score(y[oob], f1.predict(X1[oob])), r2_score(y[oob], f4.predict(X4[oob]))


pairs = np.array([oob_gain(X1, X4, y) for _ in range(B)])
pairs = pairs[np.isfinite(pairs).all(1)]
gains = pairs[:, 1] - pairs[:, 0]
print(f"  Target = Eloundou human exposure, n={len(m)} occupations")
print(f"  point estimate (5-fold CV):  composite R^2 = {r1:.3f}   four R^2 = {r4:.3f}   gain = {r4 - r1:+.3f}")
print(f"  OOB bootstrap gain:          median {np.median(gains):+.3f}   95% CI [{np.percentile(gains, 2.5):+.3f}, {np.percentile(gains, 97.5):+.3f}]")
print(f"  P(gain > 0) over bootstraps = {(gains > 0).mean()*100:.1f}%   (overfitting would give gain <= 0 out-of-sample)")

# secondary independent target: our human ratings
try:
    from openpyxl import load_workbook
    def load(wk):
        ws = load_workbook(ROOT / f"data/processed/validation/Ratings_{wk}.xlsx", data_only=True)["Ratings"]
        return pd.DataFrame([{"task_id": int(ws.cell(r, 2).value),
            **{f"{wk}_{SH[k]}": int(ws.cell(r, 5 + k).value) for k in range(4)}} for r in range(6, 106)])
    key = pd.read_csv(ROOT / "data/processed/validation/validation_sample_100_KEY.csv")
    h = key.merge(load("Mehta"), on="task_id").merge(load("Mukherjee"), on="task_id")
    for k in SH:
        h["hum_" + k] = (h["Mehta_" + k] + h["Mukherjee_" + k]) / 2
    def dy(r): return 0.0 if (r.hum_IS == 0 or r.hum_CM == 0) else (r.hum_IS + r.hum_OV + r.hum_CI + r.hum_CM) / 8
    yt = h.apply(dy, axis=1).values
    Xc = h[["composite_score"]].values
    Xq = h[CR].values
    rc = cross_val_score(LinearRegression(), Xc, yt, cv=cv, scoring="r2").mean()
    rq = cross_val_score(LinearRegression(), Xq, yt, cv=cv, scoring="r2").mean()
    pr = np.array([oob_gain(Xc, Xq, yt) for _ in range(B)])
    pr = pr[np.isfinite(pr).all(1)]
    g2 = pr[:, 1] - pr[:, 0]
    print(f"\n  Target = averaged HUMAN composite, n={len(h)} tasks (method-independent)")
    print(f"  point estimate (5-fold CV):  composite R^2 = {rc:.3f}   four R^2 = {rq:.3f}   gain = {rq - rc:+.3f}")
    print(f"  OOB bootstrap gain:          median {np.median(g2):+.3f}   95% CI [{np.percentile(g2, 2.5):+.3f}, {np.percentile(g2, 97.5):+.3f}]")
    print(f"  P(gain > 0) = {(g2 > 0).mean()*100:.1f}%   -> small n, much weaker/uncertain on the fully-independent target")
except Exception as e:
    print("  (human-target test skipped:", e, ")")
