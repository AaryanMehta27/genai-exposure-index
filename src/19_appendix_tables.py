"""
19_appendix_tables.py
=====================
Emit Markdown tables for the manuscript appendix from the verified outputs:
  A1 top-25 / bottom-25 occupations by exposure
  A2 exposure by SOC major group (with current OEWS employment)
  A3 external-validation correlation table
The full 923-occupation index is the supplementary dataset
(data/processed/occupation_exposure_index.csv); these tables are the in-paper digest.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
occ = pd.read_csv(ROOT / "data/processed/occupation_exposure_index.csv")
soc = pd.read_csv(ROOT / "data/processed/soc_wage_exposure.csv")
ev = pd.read_csv(ROOT / "data/processed/external_validation_results.csv")
SOC = {"11": "Management", "13": "Business & Financial", "15": "Computer & Mathematical",
       "17": "Architecture & Engineering", "19": "Life, Physical & Social Science",
       "21": "Community & Social Service", "23": "Legal", "25": "Educational Instruction & Library",
       "27": "Arts, Design, Entertainment, Sports & Media", "29": "Healthcare Practitioners & Technical",
       "31": "Healthcare Support", "33": "Protective Service", "35": "Food Preparation & Serving",
       "37": "Building & Grounds Cleaning & Maintenance", "39": "Personal Care & Service",
       "41": "Sales & Related", "43": "Office & Administrative Support",
       "45": "Farming, Fishing & Forestry", "47": "Construction & Extraction",
       "49": "Installation, Maintenance & Repair", "51": "Production", "53": "Transportation & Material Moving"}


def md_table(rows, header):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(["---"] * len(header)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


print("### Appendix A1. Most- and least-exposed occupations (of 923)\n")
top = occ.sort_values("exposure_score", ascending=False).head(25)
rows = [(i + 1, r.occupation_title, f"{r.exposure_score:.3f}", int(r.n_tasks)) for i, (_, r) in enumerate(top.iterrows())]
print("**Top 25 (most exposed)**\n")
print(md_table(rows, ["#", "Occupation", "Exposure", "Tasks"]))
bot = occ.sort_values("exposure_score").head(25)
rows = [(int(r.exposure_rank), r.occupation_title, f"{r.exposure_score:.3f}", int(r.n_tasks)) for _, r in bot.iterrows()]
print("\n**Bottom 25 (least exposed)**\n")
print(md_table(rows, ["Rank", "Occupation", "Exposure", "Tasks"]))

print("\n### Appendix A2. Exposure by SOC major group\n")
occ["grp"] = occ.onet_soc_code.str[:2].map(SOC)
emp = soc.assign(grp=soc.soc6.str[:2].map(SOC)).groupby("grp").tot_emp.sum() / 1e6
g = occ.groupby("grp").agg(n=("exposure_score", "size"), mean=("exposure_score", "mean"),
                           sd=("exposure_score", "std")).sort_values("mean", ascending=False)
rows = [(grp, int(r.n), f"{r['mean']:.3f}", f"{r['sd']:.2f}", f"{emp.get(grp, float('nan')):.1f}")
        for grp, r in g.iterrows()]
print(md_table(rows, ["SOC major group", "Occ.", "Mean exposure", "SD", "Employment (M)"]))

print("\n### Appendix A3. External validation (Spearman ρ with the index)\n")
rows = [(r.comparator, f"{r.spearman_rho:+.3f}", int(r.n), r.tier) for _, r in ev.iterrows()]
print(md_table(rows, ["Comparator", "ρ", "n", "Role"]))
