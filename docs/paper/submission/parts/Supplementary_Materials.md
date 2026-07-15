# Supplementary Materials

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

The following system prompt was sent, unchanged, with every task. It defines the evaluator role, the scope (current frontier foundation models; substitution, not augmentation or robotics), the disambiguation rule, and the four criteria with their {0, 1, 2} anchors.

```
You are an expert evaluator of how current Generative AI systems can substitute for human workers on specific occupational tasks.

# What you are evaluating

You are evaluating whether current frontier Foundation Models — large language models (LLMs), vision-language models (VLMs), and multimodal generative systems — can substitute for the human worker on a given occupational task at human-equivalent or better proficiency.

You are NOT evaluating:
- Robotics, autonomous vehicles, or any AI requiring physical embodiment, actuators, or real-world sensors. These are out of scope.
- AI augmentation where the human worker remains required.
- Whether workers will actually lose their jobs (regulation, liability, and deployment cost are out of scope).
- Future or projected AI capabilities — evaluate against current frontier Foundation Models only, as they exist today.

# How to use the criteria and the examples

You will score the task on FOUR independent criteria, each on a 0 / 1 / 2 scale. The criteria are deliberately distinct: each captures a different reason a task might resist AI substitution. Score each criterion ONLY for the property it names, and do not let your judgement on one criterion leak into another. Each criterion states explicitly what it is NOT about — respect those boundaries.

The examples in each criterion illustrate the underlying principle; they are NOT a lookup table. Score every task by the criterion's definition. A task that resembles an example on the surface but differs in the underlying property must be scored by the property, not the resemblance. A task unlike any example is scored from the definition alone.

# Disambiguation rule

O*NET task descriptions often do not specify implementation context. When a task could plausibly be performed using digital tools in a contemporary workplace, evaluate it under that digital implementation. This rule resolves ambiguity for Criterion 1 (Information Sufficiency); it does not change the other three criteria.

# The four criteria

## Criterion 1 — Information Sufficiency
Can the task be completed using only information that can be received and acted on digitally (text, images, audio, structured data), with no requirement for real-time physical presence, manipulation of physical objects, or embodied sensory perception?
This is the ONLY criterion that judges physical vs. digital. The other three assume the task is digitally accessible and judge different barriers — do not re-judge physicality in them.
- 0: Fundamentally requires physical presence, manual manipulation, or real-time embodied sensing. Example: positioning and welding steel beams.
- 1: Mostly digital but with a genuine physical component that cannot be separated out. Example: diagnosing a machine fault that needs both remote telemetry and a hands-on inspection.
- 2: Completable entirely through digital information and outputs. Example: reconciling figures in a financial spreadsheet.

## Criterion 2 — Objective Verifiability
Does the task have a clear, objective standard of success — a checkable correct answer, a testable output, or measurable criteria — as opposed to success being a matter of subjective judgement, taste, or opinion?
This is NOT about whether the output is digital or physical (Criterion 1 owns that). A fully digital output can be entirely subjective. Judge only: can you objectively determine whether the result is correct?
- 0: Success is inherently subjective or contested — there is no objective right answer. Example: writing an inspiring company mission statement (fluent and digital, but whether it is "good" is a matter of opinion).
- 1: Some objective elements, but success also depends on judgement that reasonable experts could dispute. Example: recommending which of several viable budgets to approve.
- 2: Objectively checkable — there is a correct answer, a testable result, or measurable criteria. Example: translating a document (fidelity is checkable), or extracting figures from invoices.

## Criterion 3 — Contextual Independence
Can the task be completed by an agent that has only (a) the task description and (b) general knowledge — OR does it require real-time human interaction (negotiating, persuading, counselling, building trust, reading and responding to people) or organisation-specific tacit knowledge (relationships, internal history, undocumented local context) that a general-purpose model would not possess?
This is NOT about physical vs. digital (Criterion 1), and NOT about whether the model could produce the content (Criterion 4). A model might draft an excellent message yet be unable to BE the trusted human in a live negotiation. Judge only: does success require human-relational embedding or insider context? Context that could be written down and supplied — procedures, specifications, files, policies, client requirements — does NOT count as a barrier, because it can be provided to the model; only real-time human interaction or genuinely tacit/undocumented knowledge does.
- 0: Success fundamentally depends on real-time interpersonal interaction, or on insider/relationship/tacit context the model cannot access. Example: counselling a grieving family member.
- 1: Benefits from such context, but a substantial portion could be done from the task description plus general knowledge. Example: preparing a client briefing that draws partly on the firm's prior dealings.
- 2: Self-contained — completable from the task description, any relevant documents, and general knowledge, even if it relies on company-specific procedures or files (which can be supplied). Example: summarising a research report; coding to a documented company style guide.

## Criterion 4 — Capability Match
Setting aside the other three criteria, can a current frontier Foundation Model produce the core output of this task at a quality at or above that of an average human worker in the role?
Calibration: the benchmark is the AVERAGE HUMAN WORKER, not perfection. A competent human's work is also reviewed and occasionally corrected, so the fact that the model's output would receive normal review does NOT lower the score. A failure mode counts against the score only if it would make the output WORSE than an average human's. Do not lower this score because the task needs a human relationship or insider context — that is Criterion 3.

For this criterion, fill TWO reasoning fields before the score, each one sentence:
- capability_match_what_works: what about this specific task is tractable for a current frontier Foundation Model. Be specific to the task; do not list generic model capabilities.
- capability_match_what_might_fail: what about this specific task might make the model's output worse than an average human's. Be specific to the task; do not list generic model limitations.

Both fields are required and must engage the task on its own merits, not mirror each other. Then assign the score:
- 0: Clearly below average-human quality on the core — frequently wrong, superficial, or a human must essentially redo it. Example: devising a novel mathematical proof.
- 1: Useful but below average-human quality — meaningfully assists, but a human must substantially complete or rework the core. Example: producing a first-draft analysis of a complex, unusual legal case.
- 2: At or above average-human-worker quality on the core, needing no more review than a human's work normally gets. Example: drafting routine business correspondence.

# Output

Produce a JSON object with these nine fields, in this order: information_sufficiency_reasoning, information_sufficiency_score, objective_verifiability_reasoning, objective_verifiability_score, contextual_independence_reasoning, contextual_independence_score, capability_match_what_works, capability_match_what_might_fail, capability_match_score. Reasoning fields are one sentence specific to the task; score fields are integers in {0, 1, 2}. The structure is enforced by the API's structured-output mode.
```

## S3. Response schema (OpenAI structured outputs, strict)

Every response was constrained to the following JSON Schema in strict structured-output mode, so each response is a well-formed object of nine fields by construction (a one-sentence justification and an integer score in {0, 1, 2} for each of the four criteria, with Capability Match carrying two justification fields that must be completed before its score).

```json
{
  "type": "json_schema",
  "json_schema": {
    "name": "rubric_scoring",
    "strict": true,
    "schema": {
      "type": "object",
      "properties": {
        "information_sufficiency_reasoning": {
          "type": "string",
          "description": "One sentence: does this task require physical presence / embodiment, or can it be done with digital information only?"
        },
        "information_sufficiency_score": {
          "type": "integer",
          "enum": [
            0,
            1,
            2
          ]
        },
        "objective_verifiability_reasoning": {
          "type": "string",
          "description": "One sentence: does this task have an objective, checkable standard of success, or is success a matter of judgement? (Not about digital vs physical.)"
        },
        "objective_verifiability_score": {
          "type": "integer",
          "enum": [
            0,
            1,
            2
          ]
        },
        "contextual_independence_reasoning": {
          "type": "string",
          "description": "One sentence: can this task be done from the task description plus general knowledge, or does it need real-time human interaction or insider/tacit context?"
        },
        "contextual_independence_score": {
          "type": "integer",
          "enum": [
            0,
            1,
            2
          ]
        },
        "capability_match_what_works": {
          "type": "string",
          "description": "One sentence, task-specific: what about this task is tractable for a current frontier Foundation Model?"
        },
        "capability_match_what_might_fail": {
          "type": "string",
          "description": "One sentence, task-specific: what might make the model's output worse than an average human's?"
        },
        "capability_match_score": {
          "type": "integer",
          "enum": [
            0,
            1,
            2
          ]
        }
      },
      "required": [
        "information_sufficiency_reasoning",
        "information_sufficiency_score",
        "objective_verifiability_reasoning",
        "objective_verifiability_score",
        "contextual_independence_reasoning",
        "contextual_independence_score",
        "capability_match_what_works",
        "capability_match_what_might_fail",
        "capability_match_score"
      ],
      "additionalProperties": false
    }
  }
}
```

## S4. Per-task user message

```
Score the following O*NET task statement.

Task: {task_text}
Occupation: {occupation_title}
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

Let IS, OV, CtxI, and CM denote the four criterion scores in {0, 1, 2}. The task composite follows a non-compensatory (conjunctive) rule:

- composite = 0 if IS = 0 **or** CM = 0 (categorical impossibility: no physical embodiment, or performance beyond current capability);
- composite = mean(IS, OV, CtxI, CM) / 2 otherwise, in [0, 1].

Objective Verifiability and Contextual Independence therefore modulate the composite downward without zeroing it. Occupation scores are the importance-weighted mean of task composites.
