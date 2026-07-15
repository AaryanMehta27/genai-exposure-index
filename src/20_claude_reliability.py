"""
20_claude_reliability.py  —  Tier-1 multi-model reliability check (Prof. Dash #1)
================================================================================
Re-scores as many tasks as a fixed budget allows with a SECOND frontier model
(Anthropic Claude), using the *identical* locked rubric/schema/aggregation, and
reports Cohen's kappa against the GPT-4o production scores. Addresses model-
evaluator dependence (NBER WP 35110) — the one open validation item.

Budget-driven: scores tasks from the (randomly ordered) shuffled master until a
hard cost cap is reached, with prompt caching to stretch the budget and per-task
checkpointing so it is crash-safe and resumable (re-run to continue). At the end
it reports kappa vs GPT-4o on everything scored, and — on whichever of the 100
human-validation tasks were covered — Claude-vs-human agreement too.

    pip install anthropic pandas scikit-learn scipy
    export ANTHROPIC_API_KEY=sk-ant-...        # or the wrapper reads a key file
    python src/20_claude_reliability.py --max-cost-usd 4.5

Model default claude-3-5-sonnet-20241022 (same era as gpt-4o-2024-11-20 → clean
test of model-*family* dependence). --model to override; --preflight N to run
only N tasks (cost probe); --analyze to recompute metrics from the checkpoint
without any API calls. Pre-locked threshold (data_documentation 3.4): pooled
kappa >= 0.70 supports reliable scoring; 0.50-0.70 moderate; < 0.50 investigate.
"""
import argparse, json, os, sys, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, pandas as pd
from sklearn.metrics import cohen_kappa_score
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from rubric_prompt import SYSTEM_PROMPT, RESPONSE_SCHEMA, format_user_message

CRIT = ["information_sufficiency_score", "objective_verifiability_score",
        "contextual_independence_score", "capability_match_score"]
SCHEMA = RESPONSE_SCHEMA["json_schema"]["schema"]
PROG = ROOT / "data/processed/validation/claude_reliability_scores.csv"
# claude-3-5-sonnet pricing, USD per 1M tokens (sonnet-class; conservative cap)
P_IN, P_OUT, P_CW, P_CR = 3.00, 15.00, 3.75, 0.30


def compute_composite(p):
    if p["information_sufficiency_score"] == 0 or p["capability_match_score"] == 0:
        return 0.0, "GATED"
    return sum(p[f] for f in CRIT) / 8.0, "PASS"


def score_one(client, model, task_text, occ):
    # PROMPT/DELIVERY PARITY WITH THE GPT-4o RUN (src/03_score_tasks.py):
    #   identical: SYSTEM_PROMPT, format_user_message(), the 9-field SCHEMA
    #   (name "rubric_scoring", 0/1/2 enums, all required, additionalProperties
    #   false, same field descriptions), Design-Y aggregation, temperature 0,
    #   and max_tokens 600.
    #   provider-native (unavoidable, no effect on rubric content): OpenAI
    #   json_schema strict-mode -> Anthropic tool-use with the SAME input_schema;
    #   OpenAI seed=20260603 -> Anthropic has no seed (temp 0 keeps it ~deterministic).
    #   cache_control is a caching directive invisible to the model.
    r = client.messages.create(
        model=model, max_tokens=600, temperature=0,
        system=[{"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}}],
        tools=[{"name": "rubric_scoring",
                "description": "Record the four-criterion rubric scores and reasoning for the task.",
                "input_schema": SCHEMA}],
        tool_choice={"type": "tool", "name": "rubric_scoring"},
        messages=[{"role": "user", "content": format_user_message(task_text, occ)}],
    )
    u = r.usage
    cost = (getattr(u, "input_tokens", 0) / 1e6 * P_IN
            + getattr(u, "output_tokens", 0) / 1e6 * P_OUT
            + getattr(u, "cache_creation_input_tokens", 0) / 1e6 * P_CW
            + getattr(u, "cache_read_input_tokens", 0) / 1e6 * P_CR)
    for b in r.content:
        if b.type == "tool_use":
            return b.input, cost
    raise RuntimeError("no tool_use block")


def metrics(model):
    r = pd.read_csv(PROG)
    gpt = pd.read_csv(ROOT / "data/processed/scored_master_tasks_shuffled.csv")
    gpt = gpt[gpt.scoring_status != "TERMINAL_FAILURE"][["task_id"] + CRIT + ["composite_score"]]
    m = r.merge(gpt, on="task_id", suffixes=("_cl", "_gpt"))
    print("\n" + "=" * 66)
    print(f"TIER-1 RELIABILITY — Claude ({model}) vs GPT-4o,  n = {len(m)} tasks")
    print("=" * 66)
    for c in CRIT:
        k = cohen_kappa_score(m[c + "_gpt"], m[c + "_cl"])
        kw = cohen_kappa_score(m[c + "_gpt"], m[c + "_cl"], weights="linear")
        print(f"  {c:32s} kappa {k:.3f}  (lin-wtd {kw:.3f})")
    pooled = cohen_kappa_score(pd.concat([m[c + "_gpt"] for c in CRIT]),
                               pd.concat([m[c + "_cl"] for c in CRIT]))
    gate = cohen_kappa_score(m.composite_score.eq(0), m.claude_composite.eq(0))
    rho = spearmanr(m.composite_score, m.claude_composite)[0]
    print("  " + "-" * 60)
    print(f"  POOLED criterion kappa   {pooled:.3f}   "
          f"[{'PASS >=0.70' if pooled>=.7 else 'moderate 0.50-0.70' if pooled>=.5 else 'INVESTIGATE <0.50'}]")
    print(f"  gate (exposed vs not)    kappa {gate:.3f}")
    print(f"  composite Spearman rho   {rho:.3f}")
    # Claude vs human on the validation subset that got covered
    keyp = ROOT / "data/processed/validation/validation_sample_100_KEY.csv"
    if keyp.exists():
        vids = set(pd.read_csv(keyp).task_id)
        mv = m[m.task_id.isin(vids)]
        if len(mv):
            print(f"  (Claude covers {len(mv)}/100 human-validation tasks — "
                  f"Claude-vs-GPT composite rho on them {spearmanr(mv.composite_score, mv.claude_composite)[0]:.3f})")
    return pooled


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-3-5-sonnet-20241022")
    ap.add_argument("--max-cost-usd", type=float, default=4.5)
    ap.add_argument("--pace", type=float, default=1.0)
    ap.add_argument("--preflight", type=int, default=0)
    ap.add_argument("--analyze", action="store_true")
    a = ap.parse_args()
    if a.analyze:
        metrics(a.model); return
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Set ANTHROPIC_API_KEY.")
    import anthropic
    client = anthropic.Anthropic()

    d = pd.read_csv(ROOT / "data/processed/scored_master_tasks_shuffled.csv")
    d = d[d.scoring_status != "TERMINAL_FAILURE"]
    done = set(pd.read_csv(PROG).task_id) if PROG.exists() else set()
    todo = d[~d.task_id.isin(done)]
    if a.preflight:
        todo = todo.head(a.preflight)
    print(f"model {a.model} | already done {len(done)} | cap ${a.max_cost_usd} | to score up to {len(todo)}")

    spent, n, t0 = 0.0, 0, time.time()
    STATE = PROG.parent / "claude_run_cost.txt"   # cumulative $ across ALL runs (global cap)
    prior = float(open(STATE).read().strip()) if STATE.exists() else 0.0
    print(f"prior cumulative spend on record: ${prior:.2f}  ->  global cap ${a.max_cost_usd}")
    hdr = not PROG.exists()
    f = open(PROG, "a", encoding="utf-8", newline="")
    if hdr:
        f.write("task_id," + ",".join(CRIT) + ",claude_composite,claude_status\n")
    for _, t in todo.iterrows():
        if not a.preflight and prior + spent >= a.max_cost_usd:
            print(f"  GLOBAL cost cap reached (total ${prior+spent:.2f}); stopping cleanly."); break
        for attempt in range(5):
            try:
                p, cost = score_one(client, a.model, str(t.task_text), str(t.occupation_title)); break
            except Exception as e:
                if attempt == 4:
                    print(f"  task {t.task_id} failed: {str(e)[:100]}"); p = None; cost = 0
                else:
                    time.sleep(2 ** attempt)
        if p is None:
            continue
        spent += cost; n += 1
        comp, status = compute_composite(p)
        f.write(f"{int(t.task_id)}," + ",".join(str(int(p[c])) for c in CRIT) + f",{comp},{status}\n")
        f.flush()
        STATE.write_text(f"{prior + spent:.4f}")   # persist cumulative spend after every task
        if n % 25 == 0:
            rate = spent / n
            print(f"  {n} scored | run ${spent:.2f} | total ${prior+spent:.2f} | ${rate*1000:.1f}/1k | "
                  f"remaining tasks in cap ≈ {int((a.max_cost_usd-prior-spent)/rate)}", flush=True)
        time.sleep(a.pace)
    f.close()
    STATE.write_text(f"{prior + spent:.4f}")
    print(f"\nScored {n} new tasks this run for ${spent:.2f} (cumulative ${prior+spent:.2f}) "
          f"in {(time.time()-t0)/60:.1f} min. Total tasks in file: {len(done)+n}.")
    if not a.preflight:
        metrics(a.model)


if __name__ == "__main__":
    main()
