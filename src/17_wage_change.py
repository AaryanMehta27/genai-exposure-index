"""
17_wage_change.py
=================
EXPLORATORY: does our generative-AI exposure index correlate with how occupations'
wages and employment have CHANGED across the emergence of generative AI?

Logic. The index reflects what frontier Foundation Models could do as of the
evaluating model's training cutoff (gpt-4o-2024-11-20, cutoff ~Oct 2023). If
generative AI is reshaping the labour market, occupations our index scores as
highly exposed should show different wage/employment trajectories from a
pre-generative-AI baseline to now.

Window and matching (the rigor point). BLS OEWS switched SOC 2010 -> SOC 2018 in
May 2021, so a pre-2021 baseline cannot be matched to May 2025 without a
classification crosswalk that injects error. We therefore use SOC-2018 baselines
only: May 2022 (immediately before ChatGPT, Nov 2022) as primary, May 2021 as a
robustness baseline, both vs May 2025. Same classification on both ends; merge on
the 6-digit OCC_CODE.

STRONG CAVEATS (this is observational, not causal):
  - 2022-2025 also contains post-COVID normalisation, the 2023 interest-rate cycle
    and tech-sector layoffs, and sector-specific shocks unrelated to AI.
  - High-exposure work is disproportionately high-wage professional work, which
    tends to grow for reasons unrelated to AI -> a positive or null correlation is
    expected and does NOT confirm "AI helps"; a negative one does NOT prove "AI
    displaces". We report the association and refuse a causal reading.
  - Wages are nominal. Uniform CPI inflation is a level shift that does not affect
    a cross-occupation RANK correlation (Spearman), so nominal growth is used for
    the correlation; magnitudes are nominal.
Output: data/processed/wage_change.csv
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
BLS = ROOT / "data/raw/external/bls_oews"
rng = np.random.default_rng(20260626)


def load_oews(path):
    df = pd.read_excel(path)
    df = df[df["O_GROUP"] == "detailed"].copy()
    for c in ["TOT_EMP", "A_MEAN"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df[["OCC_CODE", "TOT_EMP", "A_MEAN"]].dropna().drop_duplicates("OCC_CODE").rename(columns={"OCC_CODE": "soc6"})


o21 = load_oews(BLS / "oesm21nat/national_M2021_dl.xlsx").rename(columns={"TOT_EMP": "emp21", "A_MEAN": "wage21"})
o22 = load_oews(BLS / "oesm22nat/national_M2022_dl.xlsx").rename(columns={"TOT_EMP": "emp22", "A_MEAN": "wage22"})
o25 = load_oews(BLS / "oesm25nat/national_M2025_dl.xlsx").rename(columns={"TOT_EMP": "emp25", "A_MEAN": "wage25"})
soc = pd.read_csv(ROOT / "data/processed/soc_wage_exposure.csv")[["soc6", "exposure_score"]]

m = soc.merge(o22, on="soc6").merge(o25, on="soc6").merge(o21, on="soc6", how="left")
m["wage_g_22_25"] = (m.wage25 / m.wage22 - 1) * 100
m["emp_g_22_25"] = (m.emp25 / m.emp22 - 1) * 100
m["wage_g_21_25"] = (m.wage25 / m.wage21 - 1) * 100
m["emp_g_21_25"] = (m.emp25 / m.emp21 - 1) * 100
m.to_csv(ROOT / "data/processed/wage_change.csv", index=False, encoding="utf-8")


def boot_rho(x, y, b=2000):
    x, y = np.asarray(x), np.asarray(y)
    ok = np.isfinite(x) & np.isfinite(y); x, y = x[ok], y[ok]
    r = spearmanr(x, y)[0]
    bs = [spearmanr(x[i], y[i])[0] for i in (rng.integers(0, len(x), len(x)) for _ in range(b))]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return r, lo, hi, len(x)


print("=" * 78)
print("EXPOSURE vs WAGE/EMPLOYMENT CHANGE (BLS OEWS, SOC-2018 baselines vs May 2025)")
print("=" * 78)
for lab, col in [("nominal wage growth 2022->2025", "wage_g_22_25"),
                 ("employment growth 2022->2025", "emp_g_22_25"),
                 ("nominal wage growth 2021->2025", "wage_g_21_25"),
                 ("employment growth 2021->2025", "emp_g_21_25")]:
    r, lo, hi, n = boot_rho(m.exposure_score, m[col])
    print(f"  rho(exposure, {lab:30s}) = {r:+.3f}  95% CI [{lo:+.3f}, {hi:+.3f}]  (n={n})")

print("\nMean change by exposure tercile (2022->2025):")
m["terc"] = pd.qcut(m.exposure_score, 3, labels=["low", "mid", "high"])
for t, g in m.groupby("terc", observed=True):
    print(f"  {t:5s} exposure: median wage growth {g.wage_g_22_25.median():+5.1f}%, "
          f"median employment growth {g.emp_g_22_25.median():+6.1f}%  (n={len(g)})")
# employment-weighted, for context
print(f"\nContext: median nominal wage growth across all SOCs 2022->2025 = {m.wage_g_22_25.median():.1f}% "
      f"(US CPI rose ~12-13% over this window, so most of this is inflation).")
print(f"Written: data/processed/wage_change.csv")
