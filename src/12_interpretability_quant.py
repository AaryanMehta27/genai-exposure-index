"""
12_interpretability_quant.py
============================
Quantifies the interpretability claim (does the 4-criterion decomposition carry
information beyond the single composite?), reproducing and hardening Prof. Dash's
two analyses, reconciling with Output D, and adding the formal test + uncertainty.

  A1  Barrier-contribution decomposition (gate-corrected, two-stage):
        Stage 1 — share of IM-weight gated by IS / CM / both
        Stage 2 — among NON-gated tasks, marginal contribution of each criterion
                  (deviation from corpus non-gated mean), shares, Herfindahl H
      + Repair-1 cross-check (conditional-mean imputation on c>0 tasks)
  A2  Within-occupation criterion heterogeneity (non-gated tasks only): mean |r|,
        LOW/MED/HIGH classes  + low-variance robustness (constant-column audit, Spearman)
  REC reconciliation of A2 (within-occupation) with Output D (corpus-level)
  FORMAL  four-criteria vs one-composite: cross-validated R^2 predicting an
        EXTERNAL target (Eloundou human E1; and our human ratings). The OOS test
        is the answer to "4 numbers vs 1 = overfitting?".
  CI  bootstrap 95% intervals on the headline quantities.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import spearmanr
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score, KFold

ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(20260616)
d = pd.read_csv(ROOT / "data" / "processed" / "scored_master_tasks_shuffled.csv")
d = d[d.scoring_status != "TERMINAL_FAILURE"].copy()
d = d[d.im_suppress.astype(str).str.upper() != "Y"]
CR = ["information_sufficiency_score", "objective_verifiability_score",
      "contextual_independence_score", "capability_match_score"]
SH = ["IS", "OV", "CI", "CM"]
for c in CR + ["im_weight", "composite_score"]:
    d[c] = d[c].astype(float)
d["pass"] = d.scoring_status == "PASS"
ng = d[d["pass"]]                                  # non-gated tasks
mu_ng = {c: np.average(ng[c], weights=ng.im_weight) for c in CR}   # corpus non-gated means


def wmean(x, w):
    w = np.asarray(w, float)
    return np.nan if w.sum() == 0 else np.average(np.asarray(x, float), weights=w)


# ============ A1: barrier contribution (gate-corrected, two-stage) ============
rows = []
for soc, g in d.groupby("onet_soc_code"):
    w = g.im_weight
    s1_is = wmean((g.information_sufficiency_score == 0).astype(float), w)
    s1_cm = wmean((g.capability_match_score == 0).astype(float), w)
    s1_both = wmean(((g.information_sufficiency_score == 0) & (g.capability_match_score == 0)).astype(float), w)
    gp = g[g["pass"]]
    rec = {"soc": soc, "title": g.occupation_title.iloc[0], "n": len(g), "n_ng": len(gp),
           "gate_IS": s1_is, "gate_CM": s1_cm, "gate_both": s1_both}
    if len(gp) >= 1:
        contrib = {c: abs(wmean(gp[c], gp.im_weight) - mu_ng[c]) for c in CR}
        tot = sum(contrib.values())
        if tot > 0:
            shares = {c: contrib[c] / tot for c in CR}
            rec["H"] = sum(v * v for v in shares.values())
            rec["primary"] = SH[CR.index(max(shares, key=shares.get))]
            for c, s in zip(SH, CR):
                rec["share_" + c] = shares[s]
    rows.append(rec)
A1 = pd.DataFrame(rows)
A1s = A1.dropna(subset=["H"])

print("=" * 80)
print("A1  BARRIER-CONTRIBUTION DECOMPOSITION (gate-corrected, two-stage)")
print("=" * 80)
print(f"  Stage 1 (gate) — mean IM-weight gated:  IS {A1.gate_IS.mean()*100:.0f}%   "
      f"CM {A1.gate_CM.mean()*100:.0f}%   BOTH {A1.gate_both.mean()*100:.0f}%   "
      f"(IS and CM are nearly the same tasks: both/IS = {A1.gate_both.sum()/A1.gate_IS.sum()*100:.0f}%)")
print(f"  Stage 2 (continuous, non-gated only), n={len(A1s)} occupations with non-gated tasks:")
print(f"     mean contribution share:  " + "  ".join(f"{c} {A1s['share_'+c].mean()*100:.0f}%" for c in SH))
print(f"     primary continuous barrier distribution: {A1s.primary.value_counts().to_dict()}")
print(f"     mean Herfindahl H = {A1s.H.mean():.3f}  (uniform=0.25; 1.0=one criterion dominates)")

# Repair-1 cross-check: conditional-mean imputation on tasks where c>0
mu_pos = {c: np.average(d[d[c] > 0][c], weights=d[d[c] > 0].im_weight) for c in CR}
rows2 = []
for soc, g in d.groupby("onet_soc_code"):
    w = g.im_weight
    def occ_score(df):  # Design-Y composite, IM-weighted
        comp = np.where((df.information_sufficiency_score == 0) | (df.capability_match_score == 0), 0.0,
                        df[CR].sum(axis=1) / 8)
        return wmean(comp, df.im_weight)
    base = occ_score(g)
    contrib = {}
    for c in CR:
        gg = g.copy(); m = gg[c] > 0
        gg.loc[m, c] = mu_pos[c]
        contrib[c] = abs(base - occ_score(gg))
    tot = sum(contrib.values())
    if tot > 0:
        sh = {c: contrib[c] / tot for c in CR}
        rows2.append({"primary": SH[CR.index(max(sh, key=sh.get))], "H": sum(v*v for v in sh.values()),
                      **{"share_"+SH[CR.index(c)]: sh[c] for c in CR}})
R1 = pd.DataFrame(rows2)
print(f"\n  [Repair-1 cross-check, conditional-mean on c>0, n={len(R1)}]:")
print(f"     mean share: " + "  ".join(f"{c} {R1['share_'+c].mean()*100:.0f}%" for c in SH)
      + f"   mean H = {R1.H.mean():.3f}   primary: {R1.primary.value_counts().to_dict()}")

# ============ A2: within-occupation heterogeneity (non-gated only) ============
print("\n" + "=" * 80)
print("A2  WITHIN-OCCUPATION CRITERION HETEROGENEITY (non-gated tasks only)")
print("=" * 80)
def rbar(M, method="pearson"):
    cols = [c for c in CR if M[c].std() > 1e-9]          # drop constant columns
    if len(cols) < 2:
        return np.nan, len(CR) - len(cols)
    if method == "pearson":
        C = M[cols].corr().abs().values
    else:
        C = M[cols].corr(method="spearman").abs().values
    iu = np.triu_indices(len(cols), 1)
    return np.nanmean(C[iu]), len(CR) - len(cols)

res = []
for soc, g in d.groupby("onet_soc_code"):
    gp = g[g["pass"]]
    if len(gp) < 4:
        continue
    rb, nconst = rbar(gp, "pearson")
    rbs, _ = rbar(gp, "spearman")
    res.append({"soc": soc, "title": g.occupation_title.iloc[0], "n_ng": len(gp),
                "rbar": rb, "rbar_spearman": rbs, "n_const_crit": nconst,
                "IS_const": gp.information_sufficiency_score.std() < 1e-9})
A2 = pd.DataFrame(res).dropna(subset=["rbar"])
def classify(s): return pd.cut(s, [-1, 0.40, 0.65, 2], labels=["LOW(indep)", "MED", "HIGH(redundant)"])
A2["cls"] = classify(A2.rbar)
print(f"  occupations with >=4 non-gated tasks: {len(A2)}  (of 923; rest too gated)")
print(f"  Pearson r-bar classes:  {A2.cls.value_counts().reindex(['LOW(indep)','MED','HIGH(redundant)']).to_dict()}")
print(f"     -> LOW (independent) = {(A2.cls=='LOW(indep)').mean()*100:.1f}%   mean r-bar = {A2.rbar.mean():.3f}")
print("  ROBUSTNESS — low within-occupation variance inflates apparent independence:")
print(f"     occupations where IS is constant across non-gated tasks: {A2.IS_const.mean()*100:.0f}%")
print(f"     mean # of 4 criteria that are constant within an occupation: {A2.n_const_crit.mean():.2f}")
A2sp = A2.assign(cls=classify(A2.rbar_spearman))
print(f"     Spearman r-bar LOW(indep) = {(A2sp.cls=='LOW(indep)').mean()*100:.1f}%  (vs Pearson {(A2.cls=='LOW(indep)').mean()*100:.1f}%)")

# ============ REC: reconcile with Output D (corpus-level) ============
print("\n" + "=" * 80)
print("REC  RECONCILE A2 (within-occupation) WITH OUTPUT D (corpus-level)")
print("=" * 80)
corr = ng[CR].corr(method="spearman").abs()
iu = np.triu_indices(4, 1)
print(f"  corpus-level mean |Spearman| across PASS tasks (Output D) = {corr.values[iu].mean():.3f}  "
      f"(OV-CtxI = {corr.loc[CR[1],CR[2]]:.2f} is the high pair)")
print(f"  within-occupation mean r-bar (A2)                         = {A2.rbar.mean():.3f}")
print("  -> corpus pools the 'subjective tasks are also relational' pattern ACROSS occupations;")
print("     within a single occupation's handful of tasks the criteria co-move far less.")
print("     Both are true and measure different things; report side by side.")

# ============ FORMAL: four criteria vs one composite (out-of-sample) ============
print("\n" + "=" * 80)
print("FORMAL  DO FOUR NUMBERS BEAT ONE? (cross-validated R^2 vs external targets)")
print("=" * 80)
occ = d.groupby("onet_soc_code").apply(
    lambda g: pd.Series({**{"m_"+SH[i]: wmean(g[CR[i]], g.im_weight) for i in range(4)},
                         "composite": wmean(g.composite_score, g.im_weight),
                         "title": g.occupation_title.iloc[0]}), include_groups=False).reset_index()
elo = pd.read_csv(ROOT / "data" / "raw" / "external" / "eloundou" / "data" / "occ_level.csv")
m = occ.merge(elo[["O*NET-SOC Code", "human_rating_beta"]], left_on="onet_soc_code", right_on="O*NET-SOC Code")
cv = KFold(5, shuffle=True, random_state=20260616)
def cvr2(X, y): return cross_val_score(LinearRegression(), X, y, cv=cv, scoring="r2")
y = m.human_rating_beta.values
r1 = cvr2(m[["composite"]].values, y); r4 = cvr2(m[["m_IS","m_OV","m_CI","m_CM"]].values, y)
print(f"  Target = Eloundou E1 (human), n={len(m)} occupations:")
print(f"     composite only (1 feature):  CV R^2 = {r1.mean():.3f} +/- {r1.std():.3f}")
print(f"     four criteria  (4 features):  CV R^2 = {r4.mean():.3f} +/- {r4.std():.3f}")
print(f"     gain from decomposition (out-of-sample): {r4.mean()-r1.mean():+.3f}  "
      f"({'real info' if r4.mean()-r1.mean()>0.01 else 'no OOS gain -> composite suffices'})")

# secondary target: our human ratings (task level)
try:
    from openpyxl import load_workbook
    def load(w):
        ws = load_workbook(ROOT/f"data/processed/validation/Ratings_{w}.xlsx", data_only=True)["Ratings"]
        return pd.DataFrame([{"task_id": int(ws.cell(r,2).value),
            **{f"{w}_{SH[k]}": int(ws.cell(r,5+k).value) for k in range(4)}} for r in range(6,106)])
    key = pd.read_csv(ROOT/"data/processed/validation/validation_sample_100_KEY.csv")
    h = key.merge(load("Mehta"),on="task_id").merge(load("Mukherjee"),on="task_id")
    for k in SH:
        h["hum_"+k] = (h["Mehta_"+k]+h["Mukherjee_"+k])/2
    def dy(r): return 0.0 if (r.hum_IS==0 or r.hum_CM==0) else (r.hum_IS+r.hum_OV+r.hum_CI+r.hum_CM)/8
    h["hum_comp"] = h.apply(dy,axis=1)
    yt = h.hum_comp.values
    Xc = h[["composite_score"]].values
    X4 = h[["information_sufficiency_score","objective_verifiability_score","contextual_independence_score","capability_match_score"]].values
    rc = cvr2(Xc, yt); r4t = cvr2(X4, yt)
    print(f"  Target = averaged HUMAN composite, n={len(h)} tasks (independent of method):")
    print(f"     LLM composite only:  CV R^2 = {rc.mean():.3f};   four LLM criteria:  CV R^2 = {r4t.mean():.3f};  "
          f"gain {r4t.mean()-rc.mean():+.3f}")
except Exception as e:
    print("  (human-target test skipped:", e, ")")

# ============ CI: bootstrap headline quantities ============
print("\n" + "=" * 80)
print("CI  BOOTSTRAP 95% INTERVALS (resampling occupations, 1000x)")
print("=" * 80)
def boot(series, fn, n=1000):
    vals = [fn(series.sample(len(series), replace=True, random_state=int(s))) for s in rng.integers(0, 1e9, n)]
    return np.percentile(vals, [2.5, 97.5])
ci_gate = boot(A1.gate_IS.dropna(), lambda s: s.mean())
ci_indep = boot(pd.Series((A2.cls == "LOW(indep)").astype(float).values), lambda s: s.mean())
ci_H = boot(A1s.H, lambda s: s.mean())
print(f"  Stage-1 mean IM-weight gated by IS: {A1.gate_IS.mean()*100:.0f}%  95% CI [{ci_gate[0]*100:.0f}, {ci_gate[1]*100:.0f}]")
print(f"  A2 independent (LOW) share:         {(A2.cls=='LOW(indep)').mean()*100:.1f}%  95% CI [{ci_indep[0]*100:.0f}, {ci_indep[1]*100:.0f}]")
print(f"  A1 Stage-2 mean Herfindahl H:       {A1s.H.mean():.3f}  95% CI [{ci_H[0]:.3f}, {ci_H[1]:.3f}]")
