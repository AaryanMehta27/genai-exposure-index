"""
15_figures.py
=============
Publication figures for the TFSC manuscript, built from the verified output
CSVs. Each figure is written to docs/paper/figures/ as both PDF (vector, for
submission) and PNG (for preview). Descriptive only; no new computation beyond
what the Results already report.

  Fig 1  Occupation exposure distribution
  Fig 2  Exposure by SOC major group (sorted)
  Fig 3  The wage inversion (our index vs wage | robot exposure vs wage)
  Fig 4  Convergent vs discriminant validity (Spearman rho across comparators)
  Fig 5  Labour-market footprint (employment share vs wage-bill share by band)
  Fig 6  Criterion structure (PASS-subset Spearman correlation heatmap)
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "docs" / "paper" / "figures"
FIG.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
    "font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.5,
    "figure.dpi": 120, "savefig.bbox": "tight",
})
NAVY, TEAL, RED, GREY = "#1f3b57", "#2a9d8f", "#c0392b", "#9aa5ad"


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf")
    fig.savefig(FIG / f"{name}.png", dpi=200)
    plt.close(fig)
    print(f"  wrote {name}.pdf / .png")


SOC = {"11": "Management", "13": "Business & Financial", "15": "Computer & Math",
       "17": "Architecture & Engineering", "19": "Life/Phys/Soc Science",
       "21": "Community & Social Svc", "23": "Legal", "25": "Education & Library",
       "27": "Arts/Design/Media", "29": "Healthcare Practitioners", "31": "Healthcare Support",
       "33": "Protective Service", "35": "Food Prep & Serving", "37": "Building/Grounds",
       "39": "Personal Care & Svc", "41": "Sales", "43": "Office & Admin Support",
       "45": "Farming/Fishing/Forestry", "47": "Construction & Extraction",
       "49": "Installation/Maint/Repair", "51": "Production", "53": "Transportation & Moving"}

occ = pd.read_csv(ROOT / "data/processed/occupation_exposure_index.csv")
occ["grp"] = occ.onet_soc_code.str[:2].map(SOC)
# Wage/employment from current BLS OEWS (May 2025), deduplicated to 6-digit SOC
# (built by src/16); robot exposure (pct_robot) carried in the same frame.
w = pd.read_csv(ROOT / "data/processed/soc_wage_exposure.csv").dropna(subset=["a_mean"]).copy()

# ---- Fig 1: distribution ---------------------------------------------------
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.hist(occ.exposure_score, bins=np.arange(0, 1.01, 0.05), color=NAVY, edgecolor="white", linewidth=0.4)
ax.axvline(occ.exposure_score.mean(), color=RED, ls="--", lw=1.2, label=f"mean = {occ.exposure_score.mean():.2f}")
ax.set_xlabel("Generative-AI exposure score"); ax.set_ylabel("Number of occupations")
ax.set_title("Distribution of occupation-level exposure (n = 923)")
ax.legend(frameon=False)
save(fig, "fig1_distribution")

# ---- Fig 2: by SOC major group --------------------------------------------
g = occ.groupby("grp").exposure_score.agg(["mean", "std", "size"]).sort_values("mean")
fig, ax = plt.subplots(figsize=(6.4, 6.0))
colors = [TEAL if m >= 0.4 else (NAVY if m >= 0.2 else GREY) for m in g["mean"]]
ax.barh(g.index, g["mean"], xerr=g["std"], color=colors, edgecolor="white",
        error_kw=dict(ecolor="#5d6d7e", lw=0.8, capsize=2))
ax.set_xlabel("Mean exposure score (± SD across occupations)")
ax.set_title("Generative-AI exposure by occupational group")
ax.set_xlim(0, 1.18)
# place value labels just past the end of each error bar so they never overlap it
for y, (m, sd) in enumerate(zip(g["mean"], g["std"].fillna(0))):
    ax.text(min(m + sd + 0.02, 1.16), y, f"{m:.2f}", va="center", ha="left",
            fontsize=8, color="#34495e")
save(fig, "fig2_by_sector")

# ---- Fig 3: the wage inversion --------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.7), sharey=False)
for ax, (col, lab, color) in zip(axes, [("exposure_score", "Generative-AI exposure (ours)", TEAL),
                                        ("pct_robot", "Robot exposure (Webb 2020)", RED)]):
    wc = w.dropna(subset=[col, "a_mean"])
    ax.scatter(wc.a_mean, wc[col], s=10, alpha=0.4, color=color, edgecolor="none")
    # linear trend on log-wage for the visual guide
    x = np.log10(wc.a_mean.values); y = wc[col].values
    b1, b0 = np.polyfit(x, y, 1); xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(10 ** xs, b0 + b1 * xs, color="#222", lw=1.4)
    rho = spearmanr(wc.a_mean, wc[col])[0]
    ax.set_xscale("log"); ax.set_xlabel("Mean annual wage (USD, log scale)")
    ax.set_ylabel(lab); ax.set_title(f"Spearman ρ = {rho:+.2f}")
    ax.minorticks_off()
    ax.set_xticks([3e4, 5e4, 1e5]); ax.set_xticklabels(["$30k", "$50k", "$100k"])
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
fig.suptitle("The wage inversion: generative-AI exposure rises with pay; robot exposure falls", y=1.02)
save(fig, "fig3_wage_inversion")

# ---- Fig 4: convergent vs discriminant ------------------------------------
ev = pd.read_csv(ROOT / "data/processed/external_validation_results.csv")
order = ["Eloundou E1 (model-labelled)", "Eloundou E2 with-tools (human)", "Eloundou E1 (human-labelled)",
         "Felten AIOE", "Webb AI (patent, pre-LLM)", "Webb software", "Brynjolfsson SML",
         "Frey-Osborne computerisation", "Webb robots"]
ev = ev.set_index("comparator").reindex(order).reset_index()
fig, ax = plt.subplots(figsize=(6.6, 4.2))
colors = [TEAL if "Eloundou" in c else (GREY if r >= 0 else RED) for c, r in zip(ev.comparator, ev.spearman_rho)]
ax.barh(range(len(ev)), ev.spearman_rho, color=colors, edgecolor="white")
ax.set_yticks(range(len(ev))); ax.set_yticklabels(ev.comparator, fontsize=8.5)
ax.invert_yaxis(); ax.axvline(0, color="#222", lw=0.8)
ax.set_xlabel("Spearman ρ with our index"); ax.set_xlim(-0.8, 1.0)
ax.set_title("Convergent (teal: generative-AI measures) vs discriminant (red: pre-LLM automation)")
for i, r in enumerate(ev.spearman_rho):
    ax.text(r + (0.03 if r >= 0 else -0.03), i, f"{r:+.2f}", va="center",
            ha="left" if r >= 0 else "right", fontsize=8)
save(fig, "fig4_validation")

# ---- Fig 5: labour-market footprint ---------------------------------------
w["wage_bill"] = w.tot_emp.astype(float) * w.a_mean.astype(float)
E, B = w.tot_emp.sum(), w.wage_bill.sum()
bands = [(-0.01, 0.2, "<0.2"), (0.2, 0.4, "0.2–0.4"), (0.4, 0.6, "0.4–0.6"), (0.6, 1.01, "≥0.6")]
emp_sh, bill_sh, labs = [], [], []
for lo, hi, lab in bands:
    s = w[(w.exposure_score > lo) & (w.exposure_score <= hi)]
    emp_sh.append(s.tot_emp.sum() / E * 100); bill_sh.append(s.wage_bill.sum() / B * 100); labs.append(lab)
x = np.arange(len(bands)); bw = 0.38
fig, ax = plt.subplots(figsize=(6.2, 3.8))
ax.bar(x - bw / 2, emp_sh, bw, label="Share of employment", color=NAVY, edgecolor="white")
ax.bar(x + bw / 2, bill_sh, bw, label="Share of wage bill", color=TEAL, edgecolor="white")
ax.set_xticks(x); ax.set_xticklabels(labs); ax.set_xlabel("Exposure band")
ax.set_ylabel("Percent of US total"); ax.legend(frameon=False)
ax.set_title("Labour-market footprint: exposure concentrates in the wage bill")
for xi, (e, b) in enumerate(zip(emp_sh, bill_sh)):
    ax.text(xi - bw / 2, e + 0.5, f"{e:.0f}", ha="center", fontsize=8)
    ax.text(xi + bw / 2, b + 0.5, f"{b:.0f}", ha="center", fontsize=8)
save(fig, "fig5_footprint")

# ---- Fig 6: criterion correlation heatmap (PASS subset) -------------------
d = pd.read_csv(ROOT / "data/processed/scored_master_tasks_shuffled.csv")
d = d[d.scoring_status == "PASS"]
CR = ["information_sufficiency_score", "objective_verifiability_score",
      "contextual_independence_score", "capability_match_score"]
LAB = ["Information\nSufficiency", "Objective\nVerifiability", "Contextual\nIndependence", "Capability\nMatch"]
C = d[CR].corr(method="spearman").values
fig, ax = plt.subplots(figsize=(4.8, 4.2))
im = ax.imshow(C, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(4)); ax.set_xticklabels(LAB, fontsize=8)
ax.set_yticks(range(4)); ax.set_yticklabels(LAB, fontsize=8)
for i in range(4):
    for j in range(4):
        ax.text(j, i, f"{C[i, j]:.2f}", ha="center", va="center",
                color="white" if abs(C[i, j]) > 0.5 else "#222", fontsize=9)
ax.set_title("Inter-criterion Spearman ρ (non-gated tasks)")
fig.colorbar(im, fraction=0.046, pad=0.04)
save(fig, "fig6_criterion_corr")

print(f"\nAll figures written to {FIG}")
