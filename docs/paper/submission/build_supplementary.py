"""Generate parts/Supplementary_Materials.md from the FROZEN scoring artifacts
(src/rubric_prompt.py) so the system prompt and response schema are reproduced
verbatim rather than retyped. Prose sections (inclusion criteria, configuration,
aggregation) are drawn from src/01_build_master_file.py and the Methods."""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent.parent.parent / "src"          # v2/src
sys.path.insert(0, str(SRC))
import rubric_prompt as rp

PROMPT = rp.SYSTEM_PROMPT
SCHEMA = json.dumps(rp.RESPONSE_SCHEMA, indent=2)
USERMSG = rp.USER_MESSAGE_TEMPLATE

doc = f"""# Supplementary Materials

Forecasting Occupational Exposure in the Age of Generative AI: a four-criterion, externally validated index of occupational task substitutability

This document reproduces, verbatim, the scoring instrument used in the study: the task inclusion and preprocessing criteria (S1), the full system prompt (S2), the strict response schema (S3), the per-task user message (S4), the model-call configuration (S5), and the aggregation rule (S6). The system prompt and schema were frozen before the production run; any change would have re-triggered the pilot.

## S1. Task inclusion and preprocessing criteria

**Source.** O*NET 30.2 (US Department of Labor). The unit of analysis is the task statement. The corpus is the complete set of **18,796 task statements** in the O*NET 30.2 Task Statements file, which span **923 occupations** (the O*NET-SOC occupations that carry task statements; occupations without task statements are not scored). No sample-size or survey-date cutoffs are applied.

**Scoring input.** Each task is scored from its task statement together with its occupation title only. The occupation title is included because the same task verb can mean different things across occupations. No other O*NET fields, and no demographic, wage, or employment data, enter the scoring or the index.

**Aggregation weight.** Each task carries its O*NET Importance rating (IM, scale 1 to 5), used as the aggregation weight when task composites are combined into occupation scores.

**Data-quality handling.**

- O*NET flags a small number of ratings for low data precision (Recommend Suppress = Y). These rows are retained in the master file for audit transparency but are excluded from importance-weighting (six tasks).
- Analyst-coded tasks (task type absent in the source file; **845 tasks, 4.5%**) have no incumbent importance rating. They are imputed the within-occupation mean importance, computed excluding suppressed rows.
- For the **29 occupations composed entirely of analyst-coded tasks** (no incumbent-rated task anywhere), the corpus-mean importance is assigned to every task and the occupation is flagged as unweighted; its importance-weighted mean is then mathematically identical to a simple mean.

The preprocessing is deterministic and reproducible from the raw O*NET 30.2 files.

## S2. System prompt (verbatim, frozen)

The following system prompt was sent, unchanged, with every task. It defines the evaluator role, the scope (current frontier foundation models; substitution, not augmentation or robotics), the disambiguation rule, and the four criteria with their {{0, 1, 2}} anchors.

```
{PROMPT}
```

## S3. Response schema (OpenAI structured outputs, strict)

Every response was constrained to the following JSON Schema in strict structured-output mode, so each response is a well-formed object of nine fields by construction (a one-sentence justification and an integer score in {{0, 1, 2}} for each of the four criteria, with Capability Match carrying two justification fields that must be completed before its score).

```json
{SCHEMA}
```

## S4. Per-task user message

```
{USERMSG}
```

The two placeholders are filled with the task statement and the occupation title, respectively.

## S5. Model-call configuration

| Setting | Value |
|---|---|
| Model | `gpt-4o-2024-11-20` (fixed version) |
| Temperature | 0 (greedy) |
| Seed | 20260603 (fixed, best-effort determinism) |
| Max output tokens | 600 |
| Response format | strict JSON schema (structured outputs) |
| Endpoint | synchronous Chat Completions |
| Reliability re-score | 643 tasks re-scored with Claude Sonnet 4.5 under the byte-identical prompt, schema, temperature, and aggregation rule |

The complete production run scored all 18,796 tasks with zero terminal failures and zero content retries.

## S6. Aggregation rule (Design Y)

Let IS, OV, CtxI, and CM denote the four criterion scores in {{0, 1, 2}}. The task composite follows a non-compensatory (conjunctive) rule:

- composite = 0 if IS = 0 **or** CM = 0 (categorical impossibility: no physical embodiment, or performance beyond current capability);
- composite = mean(IS, OV, CtxI, CM) / 2 otherwise, in [0, 1].

Objective Verifiability and Contextual Independence therefore modulate the composite downward without zeroing it. Occupation scores are the importance-weighted mean of task composites.
"""

out = HERE / "parts" / "Supplementary_Materials.md"
out.write_text(doc, encoding="utf-8")
print("wrote", out)
print("system-prompt chars:", len(PROMPT), "| schema required fields:",
      len(rp.RESPONSE_SCHEMA["json_schema"]["schema"]["required"]),
      "| em dashes:", doc.count(chr(8212)), "| section symbols:", doc.count(chr(167)))
