"""
18_capability_frontier.py
=========================
What are the 93 'digital but capability-gated' tasks (IS != 0 & CM = 0)? These
are the ONLY tasks whose composite could rise as Foundation Models improve past
the evaluating model's Oct-2023 cutoff (data_documentation 6.3), so understanding
them bounds how much the index could revise upward — and reveals WHY the 2023
frontier model declined them.

Method: classify each task by the model's own `capability_match_what_might_fail`
reasoning into the barrier it actually invoked, using keyword signatures. A task
is assigned to the first matching category in priority order. This is descriptive
(reading the model's stated reason), not a re-score.

Key question for the paper: of these 93, how many are gated for DURABLE reasons
(real-time human interaction, creative originality — the Frey-Osborne/Polanyi
bottlenecks the index captures elsewhere) vs a TRANSIENT cognitive-capability gap
that a stronger 2026 model would plausibly close (novel research/mathematics)?
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import re
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
d = pd.read_csv(ROOT / "data/processed/scored_master_tasks_shuffled.csv")
d = d[d.scoring_status != "TERMINAL_FAILURE"]
f = d[(d.information_sufficiency_score != 0) & (d.capability_match_score == 0)].copy()
f["why"] = f["capability_match_what_might_fail"].astype(str).str.lower()
f["task_l"] = f["task_text"].astype(str).str.lower()

CATS = [
    ("Real-time interpersonal interaction",
     r"real-time|interpersonal|nuanced.*(discussion|interaction|collaborat|conversation)|"
     r"build trust|engage in.*discussion|collaborat|negotiat|consult with|confer|supervis|"
     r"leadership|lead,|interact|communicate|relationship"),
    ("Creative / artistic originality",
     r"creativ|artistic|aesthetic|choreograph|dance|musical|embody|emotional.*interpret|"
     r"original|develop.*new.*(principle|relationship)|novel|personal.*style|artistic vision"),
    ("Real-time situational / embodied awareness",
     r"situational awareness|physical (handling|environment|principles)|observe|monitor|"
     r"device|dynamic.*(scenario|event)|unpredictable"),
    ("Deep / novel domain expertise",
     r"deep domain expertise|research quality|research.*originality|specialized knowledge|"
     r"interpret.*(patient|specific).*data|psychological assess"),
]


def classify(row):
    for name, pat in CATS:
        if re.search(pat, row.why):
            return name
    return "Other / unclear"


f["category"] = f.apply(classify, axis=1)
print("=" * 74)
print(f"THE CAPABILITY FRONTIER: {len(f)} digital tasks the Oct-2023 model gated on capability")
print("=" * 74)
print(f"  (IS=2 fully-digital: {(f.information_sufficiency_score==2).sum()}; "
      f"IS=1 hybrid: {(f.information_sufficiency_score==1).sum()})\n")
vc = f.category.value_counts()
for cat, n in vc.items():
    print(f"  {n:2d} ({n/len(f)*100:4.1f}%)  {cat}")

durable = f[f.category.isin([CATS[0][0], CATS[1][0], CATS[2][0]])]
transient = f[f.category == CATS[3][0]]
print(f"\n  DURABLE bottlenecks (relational / creative / real-time-embodied): "
      f"{len(durable)} ({len(durable)/len(f)*100:.0f}%) — the same barriers the index captures elsewhere;")
print(f"     a stronger model would NOT flip these (the barrier is not cognitive capability).")
print(f"  Plausibly TRANSIENT cognitive frontier (deep/novel expertise): "
      f"{len(transient)} ({len(transient)/len(f)*100:.0f}%) — candidates a 2026 reasoning model might now do.")
print(f"\n  Net: even the 0.49%-of-corpus capability frontier is mostly durable bottleneck;")
print(f"  the genuinely 'newer model could now do it' set is ~{len(transient)} tasks = "
      f"{len(transient)/len(d)*100:.3f}% of the 18,796-task corpus.")

print("\n  The 'plausibly transient' cognitive-frontier tasks (the upside set):")
for _, r in transient.iterrows():
    print(f"    [{r.occupation_title[:30]}] {str(r.task_text)[:70]}")

f[["task_id", "occupation_title", "task_text", "information_sufficiency_score",
   "objective_verifiability_score", "contextual_independence_score",
   "capability_match_what_might_fail", "category"]].to_csv(
    ROOT / "data/processed/capability_frontier_93.csv", index=False, encoding="utf-8")
print(f"\nWritten: data/processed/capability_frontier_93.csv")
