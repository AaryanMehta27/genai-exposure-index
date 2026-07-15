"""Post-process parts/Manuscript.md: repair comma-splices left by the em-dash
removal, using colons / semicolons / parentheses so the prose reads naturally
(the 'humanize for readability' requirement). Idempotent: each replacement only
fires if its awkward form is present."""
from pathlib import Path
P = Path(__file__).resolve().parent / "parts" / "Manuscript.md"
t = P.read_text(encoding="utf-8")
FIX = {
 # Section 3
 "enter the scoring or the index, the latter are used only for external analysis in Sections 5 and 6.":
   "enter the scoring or the index; the latter are used only for external analysis in Sections 5 and 6.",
 # Section 4.1 table caption sentence
 "The two gates produce a composite of 0 by different routes, physical work the model cannot embody, and digital work beyond current capability, while the two modulators (Objective Verifiability, Contextual Independence) pull the composite down without zeroing it,":
   "The two gates produce a composite of 0 by different routes: physical work the model cannot embody, and digital work beyond current capability. The two modulators (Objective Verifiability, Contextual Independence) instead pull the composite down without zeroing it,",
 # Section 4.2
 "Every request paired one fixed system prompt, the role, scope, and four criterion definitions, with a per-task user message":
   "Every request paired one fixed system prompt (the role, scope, and four criterion definitions) with a per-task user message",
 "so each response is a well-formed object of nine fields by construction, a one-sentence justification and an integer score in {0,1,2} for each of the four criteria,":
   "so each response is a well-formed object of nine fields by construction: a one-sentence justification and an integer score in {0,1,2} for each of the four criteria,",
 "a content failure (a refusal or an unparseable/invalid response, near-impossible under strict schema mode) triggers":
   "a content failure (a refusal or an unparseable or invalid response, near-impossible under strict schema mode) triggers",
 "The prompt was then frozen, any change would re-trigger the pilot, and all validation thresholds (Section 4.4) were committed before the full run.":
   "The prompt was then frozen (any change would re-trigger the pilot), and all validation thresholds (Section 4.4) were committed before the full run.",
 # Section 4.3
 "a task's composite is 0 if Information Sufficiency = 0 *or* Capability Match = 0, the two conditions representing categorical impossibility (no physical embodiment; beyond current capability), and otherwise is the mean":
   "a task's composite is 0 if Information Sufficiency = 0 *or* Capability Match = 0 (the two conditions representing categorical impossibility: no physical embodiment, or performance beyond current capability); otherwise it is the mean",
 "This distinguishes a task that AI cannot attempt from one it can attempt imperfectly, a distinction a simple mean would erase.":
   "This distinguishes a task that AI cannot attempt from one it can attempt imperfectly, a distinction that a simple mean would erase.",
 # Section 5.1
 "The most exposed occupations are routine-cognitive and clerical, Bookkeeping, Accounting and Auditing Clerks (0.98), Payroll and Timekeeping Clerks (0.92), Insurance Claims and Policy Processing Clerks (0.92), Data Entry Keyers (0.90), Medical Records Specialists (0.87), while the least exposed (0.00) are physically embodied, stonemasons, orderlies, surgical assistants, agricultural-equipment operators, painters.":
   "The most exposed occupations are routine-cognitive and clerical: Bookkeeping, Accounting and Auditing Clerks (0.98), Payroll and Timekeeping Clerks (0.92), Insurance Claims and Policy Processing Clerks (0.92), Data Entry Keyers (0.90), and Medical Records Specialists (0.87). The least exposed (0.00) are physically embodied: stonemasons, orderlies, surgical assistants, agricultural-equipment operators, and painters.",
 "this reflects what the index measures, task-level substitutability, not whole-occupation displacement.":
   "this reflects what the index measures, namely task-level substitutability, not whole-occupation displacement.",
 # Section 5.1 sector sentence
 "exposure is highest in Computer and Mathematical occupations (0.70), notably the single most-exposed group, a reversal of earlier automation that largely spared analytical and programming work, followed by":
   "exposure is highest in Computer and Mathematical occupations (0.70), notably the single most-exposed group and a reversal of earlier automation that largely spared analytical and programming work. This is followed by",
 # Section 5.2
 "The magnitude is moderate, the association explains under a fifth of the rank variance, so we do not treat wages as a *determinant* of exposure":
   "The magnitude is moderate (the association explains under a fifth of the rank variance), so we do not treat wages as a *determinant* of exposure",
 "Webb's (2020) robot-exposure measure correlates ρ = −0.44 (95% CI [−0.50, −0.38]) with wage, the opposite sign, and the paired reversal gap is +0.86":
   "Webb's (2020) robot-exposure measure correlates ρ = −0.44 (95% CI [−0.50, −0.38]) with wage, the opposite sign; the paired reversal gap is +0.86",
 "quantifies the *scale* of exposure, a descriptive cross-sectional footprint, not a displacement forecast":
   "quantifies the *scale* of exposure. This is a descriptive cross-sectional footprint, not a displacement forecast",
 "comparably large groups diverge completely, Office/Administrative Support is heavily exposed while Food Preparation and Serving (13.6 million) and Transportation and Material Moving (13.0 million) have essentially none of their employment in high-exposure work.":
   "comparably large groups diverge completely: Office/Administrative Support is heavily exposed, while Food Preparation and Serving (13.6 million) and Transportation and Material Moving (13.0 million) have essentially none of their employment in high-exposure work.",
 "the *employment-weighted* exposure profile across wage deciles is not monotonic but twin-peaked, a large lower-middle-wage clerical mass and an upper-middle professional mass are both highly exposed, with a trough between, so generative-AI exposure is best described":
   "the *employment-weighted* exposure profile across wage deciles is not monotonic but twin-peaked: a large lower-middle-wage clerical mass and an upper-middle professional mass are both highly exposed, with a trough between. Generative-AI exposure is therefore best described",
 # Section 5.3
 "the *identity* of the dominant barrier varies across occupations, the primary continuous barrier is Objective Verifiability for 347 occupations, Contextual Independence for 334, and Capability Match for 159.":
   "the *identity* of the dominant barrier varies across occupations: the primary continuous barrier is Objective Verifiability for 347 occupations, Contextual Independence for 334, and Capability Match for 159.",
 # Section 6.1
 "At the individual-criterion level, read with linear weights, the appropriate metric for ordinal {0,1,2} scores, which credit a one-point near-miss rather than scoring it as full disagreement, three of the four criteria agree substantially":
   "At the individual-criterion level (read with linear weights, the appropriate metric for ordinal {0,1,2} scores, which credit a one-point near-miss rather than scoring it as full disagreement), three of the four criteria agree substantially",
 "so across three methodologically distinct evaluators, GPT-4o, human raters, and Claude, the relational/tacit criterion is consistently the least reproducible":
   "so across three methodologically distinct evaluators (GPT-4o, human raters, and Claude), the relational/tacit criterion is consistently the least reproducible",
 # Section 6.4
 "a linear model reconstructs the target more flexibly from the four raw criteria than from one gated number, the test shows the criteria are non-redundant, not that each is an independently validated construct.":
   "a linear model reconstructs the target more flexibly from the four raw criteria than from one gated number; the test shows the criteria are non-redundant, not that each is an independently validated construct.",
 "is sensitive to low within-occupation variance, Information Sufficiency is near-constant within 45% of occupations once gated tasks are removed, so a naïve correlation overstates independence.":
   "is sensitive to low within-occupation variance: Information Sufficiency is near-constant within 45% of occupations once gated tasks are removed, so a naïve correlation overstates independence.",
 # Section 6.5
 "the model's resolution of physical/digital ambiguity the wording disguises, scoring \"monitor gauges\" or \"mark frames\" as exposed":
   "the model's resolution of physical/digital ambiguity that the wording disguises: it scores \"monitor gauges\" or \"mark frames\" as exposed",
 # Section 7
 "The paper's central contribution is not the exposure ranking itself, several such rankings already exist, but a mechanism-level":
   "The paper's central contribution is not the exposure ranking itself (several such rankings already exist) but a mechanism-level",
 "**Capability Match** almost never binds among digital work, only ≈0.5% of tasks are digital yet judged beyond the model, and where it does,":
   "**Capability Match** almost never binds among digital work (only about 0.5% of tasks are digital yet judged beyond the model), and where it does,",
 "What actually differentiates capable digital work is therefore not capability but **Objective Verifiability** and **Contextual Independence**, whether success can be objectively checked, and whether it depends on a live human relationship or tacit, undocumented context.":
   "What actually differentiates capable digital work is therefore not capability but **Objective Verifiability** and **Contextual Independence**: whether success can be objectively checked, and whether it depends on a live human relationship or on tacit, undocumented context.",
 "Contextual Independence is the least measurable dimension by every route we can test, between human raters, between humans and the model, between two model families, and in decodability from task text alike, which yields the paper's sharpest inference:":
   "Contextual Independence is the least measurable dimension by every route we can test (between human raters, between humans and the model, between two model families, and in decodability from task text alike), which yields the paper's sharpest inference:",
 "A band of \"embodiment-only-protected\" work, cognitively tractable tasks shielded only by an in-person convention, is the leading edge of further exposure.":
   "A band of \"embodiment-only-protected\" work, cognitively tractable tasks shielded only by an in-person convention, is the leading edge of further exposure.",  # ok (appositive)
 "and, beyond convergent agreement with same-method measures, test for *discriminant* divergence":
   "and, beyond convergent agreement with same-method measures, to test for *discriminant* divergence",
 "from a pre-ChatGPT baseline (May 2022) to the present (May 2025), pre-2021 baselines are excluded because OEWS changed occupational classification then, and crossing that boundary would inject matching error, exposure is essentially uncorrelated with employment growth":
   "from a pre-ChatGPT baseline (May 2022) to the present (May 2025). Pre-2021 baselines are excluded because OEWS changed its occupational classification then, and crossing that boundary would inject matching error. Over this window, exposure is essentially uncorrelated with employment growth",
 "consistent with the index's construct, technical capability, not realised displacement (Section 3.3), and with the broader finding":
   "consistent with the index's construct (technical capability, not realised displacement; Section 3.3) and with the broader finding",
 # Section 8
 "The concern is bounded, not eliminated, both evaluators are RLHF-trained transformer models, and a broader multi-model study would strengthen the bound further; criterion-level agreement":
   "The concern is bounded, not eliminated: both evaluators are RLHF-trained transformer models, and a broader multi-model study would strengthen the bound further. Criterion-level agreement",
 "The anticipated over-confidence did not appear, the model was, if anything, more conservative than human raters, but the conflict of interest is acknowledged.":
   "The anticipated over-confidence did not appear; the model was, if anything, more conservative than human raters. The conflict of interest is nonetheless acknowledged.",
 "the index is best read as a *conservative lower bound* on current exposure, a newer model would, if anything, raise scores, never lower them, and the ranking is more stable still.":
   "the index is best read as a *conservative lower bound* on current exposure: a newer model would, if anything, raise scores, never lower them, and the ranking is more stable still.",
 "For the *discriminant* comparators this heterogeneity is the design, their pre-LLM character is precisely what the discriminant test exploits.":
   "For the *discriminant* comparators this heterogeneity is the design; their pre-LLM character is precisely what the discriminant test exploits.",
 # Section 9
 "corroborated by human raters at the composite level, and, most distinctively, discriminant-valid against methodologically independent measures of prior automation.":
   "corroborated by human raters at the composite level, and (most distinctively) discriminant-valid against methodologically independent measures of prior automation.",
}
miss = 0
for a, b in FIX.items():
    if a in t:
        t = t.replace(a, b)
    else:
        miss += 1
        print("NOT FOUND:", a[:70])
P.write_text(t, encoding="utf-8")
print(f"applied {len(FIX)-miss}/{len(FIX)} fixes; remaining em dashes {t.count(chr(8212))}; commas-then-cap heuristic left to manual review")
