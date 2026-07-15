"""
16_build_wage_panel.py
======================
Build the canonical occupation wage/employment panel from CURRENT BLS OEWS data
(May 2025 national, the latest vintage as of mid-2026), replacing the ~2019-2020
wages previously borrowed from Eloundou's bundled file (pre-generative-AI, and
only an 81% match). Output is the single source of wage/employment for all wage
analyses (src/11, 13, 14, 15 fig3).

Source: BLS OEWS national May 2025 (oesm25nat/national_M2025_dl.xlsx), public,
downloaded from bls.gov/oes/special-requests. Fields: OCC_CODE (6-digit SOC),
TOT_EMP (total employment), A_MEAN (annual mean wage), A_MEDIAN. We use the
O_GROUP=='detailed' rows (one per 6-digit SOC). Robot exposure (pct_robot, Webb
2020) is still taken from Eloundou's autoScores.csv — it is a COMPARATOR, not our
wage anchor, and has no newer source.

Merge: O*NET-SOC truncated to 6-digit (e.g. 15-1252.00 -> 15-1252) == OEWS
OCC_CODE. O*NET .00/.01/.02 sub-occupations that share a 6-digit SOC inherit the
same BLS wage (BLS only prices at the 6-digit level); this is standard and flagged.

Output: data/processed/occupation_wage_employment.csv
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
occ = pd.read_csv(ROOT / "data/processed/occupation_exposure_index.csv")
occ["soc6"] = occ.onet_soc_code.str[:7]

# --- OEWS May 2025 (current) -------------------------------------------------
oe = pd.read_excel(ROOT / "data/raw/external/bls_oews/oesm25nat/national_M2025_dl.xlsx")
oe = oe[oe["O_GROUP"] == "detailed"].copy()
for c in ["TOT_EMP", "A_MEAN", "A_MEDIAN"]:
    oe[c] = pd.to_numeric(oe[c], errors="coerce")   # '*'/'#' -> NaN
oe = oe.rename(columns={"OCC_CODE": "soc6", "OCC_TITLE": "oews_title",
                        "TOT_EMP": "tot_emp", "A_MEAN": "a_mean", "A_MEDIAN": "a_median"})
oe = oe[["soc6", "oews_title", "tot_emp", "a_mean", "a_median"]].drop_duplicates("soc6")
print(f"OEWS May 2025 detailed occupations: {len(oe)}  "
      f"(usable wage: {oe.a_mean.notna().sum()}, usable emp: {oe.tot_emp.notna().sum()})")

# --- robot comparator (unchanged source) ------------------------------------
auto = pd.read_csv(ROOT / "data/raw/external/eloundou/data/autoScores.csv").drop_duplicates("simpleOcc")
auto = auto.rename(columns={"simpleOcc": "soc6"})[["soc6", "pct_robot"]]

# --- merge -------------------------------------------------------------------
m = occ.merge(oe, on="soc6", how="left").merge(auto, on="soc6", how="left")
matched = m.a_mean.notna().sum()
print(f"Occupations matched to OEWS 2025 wage: {matched} / {len(occ)} ({matched/len(occ)*100:.0f}%)")
print(f"  (previously 750/923 = 81% on the stale 2019-20 file)")
unm = m[m.a_mean.isna()]
print(f"  unmatched: {len(unm)}  e.g. {unm.soc6.head(6).tolist()}")
out = ROOT / "data/processed/occupation_wage_employment.csv"
keep = ["exposure_rank", "onet_soc_code", "occupation_title", "exposure_score",
        "soc6", "oews_title", "tot_emp", "a_mean", "a_median", "pct_robot"]
m[keep].to_csv(out, index=False, encoding="utf-8")
print(f"Written: {out}")

# =================== RECOMPUTE THE HEADLINE WAGE STATS =======================
# BLS prices employment at the 6-digit SOC level, but our index is at the
# O*NET-SOC (8-digit) level, and 192 O*NET occupations share a 6-digit SOC.
# Summing employment over O*NET occupations would DOUBLE-COUNT those workers, so
# for any employment/wage-bill total or share we first COLLAPSE to the unique
# 6-digit SOC: exposure = simple mean across that SOC's O*NET sub-occupations
# (no sub-occupation employment split exists), with BLS employment/wage attached
# once. (The wage rank-correlation is computed at this same SOC level to avoid
# pseudo-replication.)
soc = (m.dropna(subset=["a_mean", "tot_emp"])
         .groupby("soc6")
         .agg(exposure_score=("exposure_score", "mean"),
              tot_emp=("tot_emp", "first"), a_mean=("a_mean", "first"),
              pct_robot=("pct_robot", "first"))
         .reset_index())
print("\n" + "=" * 72)
print(f"WAGE ANALYSES ON CURRENT OEWS (May 2025), collapsed to {len(soc)} unique 6-digit SOCs")
print("=" * 72)
rho = spearmanr(soc.exposure_score, soc.a_mean)[0]
sr = soc.dropna(subset=["pct_robot"])
rho_r = spearmanr(sr.pct_robot, sr.a_mean)[0]
print(f"rho(exposure, wage)          = {rho:+.3f}")
print(f"rho(Webb robots, wage)       = {rho_r:+.3f}  (n={len(sr)})")
print(f"employment-weighted exposure = {np.average(soc.exposure_score, weights=soc.tot_emp):.3f}")
print(f"wage-bill-weighted exposure  = {np.average(soc.exposure_score, weights=soc.tot_emp*soc.a_mean):.3f}")
soc["wq"] = pd.qcut(soc.a_mean, 5, labels=["Q1", "Q2", "Q3", "Q4", "Q5"])
print("mean exposure by wage quintile:",
      {q: round(v, 3) for q, v in soc.groupby("wq", observed=True).exposure_score.mean().items()})

soc["wage_bill"] = soc.tot_emp * soc.a_mean
E, B = soc.tot_emp.sum(), soc.wage_bill.sum()
print(f"\nCoverage (deduplicated): {E/1e6:.1f}M workers, ${B/1e9:,.0f}B annual wage bill")
print(f"{'band':12s} {'#SOC':>5s} {'emp%':>7s} {'wagebill%':>10s}")
for lo, hi, lab in [(-0.01, 0.2, "<0.2"), (0.2, 0.4, "0.2-0.4"), (0.4, 0.6, "0.4-0.6"), (0.6, 1.01, ">=0.6")]:
    s = soc[(soc.exposure_score > lo) & (soc.exposure_score <= hi)]
    print(f"{lab:12s} {len(s):5d} {s.tot_emp.sum()/E*100:6.1f}% {s.wage_bill.sum()/B*100:9.1f}%")
hi = soc[soc.exposure_score >= 0.6]
print(f">=0.6: {hi.tot_emp.sum()/1e6:.1f}M workers ({hi.tot_emp.sum()/E*100:.0f}% emp), "
      f"${hi.wage_bill.sum()/1e9:,.0f}B ({hi.wage_bill.sum()/B*100:.0f}% wage bill)")
ws = soc.sort_values("exposure_score", ascending=False)
half = ws.head(len(ws) // 2)
print(f"most-exposed half of SOCs: {half.tot_emp.sum()/E*100:.0f}% of employment, "
      f"{half.wage_bill.sum()/B*100:.0f}% of wage bill")
soc.to_csv(ROOT / "data/processed/soc_wage_exposure.csv", index=False, encoding="utf-8")
print(f"\nWritten SOC-level frame: data/processed/soc_wage_exposure.csv")

# --- sector breakdown (deduplicated, current data) --------------------------
SOC = {"11": "Management", "13": "Business & Financial", "15": "Computer & Math",
       "17": "Architecture & Engineering", "19": "Life/Physical/Social Science",
       "21": "Community & Social Service", "23": "Legal", "25": "Education & Library",
       "27": "Arts/Design/Media", "29": "Healthcare Practitioners", "31": "Healthcare Support",
       "33": "Protective Service", "35": "Food Prep & Serving", "37": "Building/Grounds",
       "39": "Personal Care & Service", "41": "Sales", "43": "Office & Admin Support",
       "45": "Farming/Fishing/Forestry", "47": "Construction & Extraction",
       "49": "Installation/Maint/Repair", "51": "Production", "53": "Transportation & Moving"}
soc["grp"] = soc.soc6.str[:2].map(SOC)
print("\n" + "-" * 72)
print("BY SECTOR (deduplicated SOC level) — employment, exposure, % high-exposure")
print("-" * 72)
rows = []
for grp, gp in soc.groupby("grp"):
    rows.append({"sector": grp, "emp_m": gp.tot_emp.sum() / 1e6,
                 "ew_exposure": np.average(gp.exposure_score, weights=gp.tot_emp),
                 "pct_emp_high": gp.loc[gp.exposure_score >= 0.6, "tot_emp"].sum() / gp.tot_emp.sum() * 100})
sec = pd.DataFrame(rows).sort_values("emp_m", ascending=False)
for _, r in sec.iterrows():
    print(f"  {r.sector[:28]:28s} {r.emp_m:6.1f}M  exposure {r.ew_exposure:.3f}  {r.pct_emp_high:5.1f}% high")
