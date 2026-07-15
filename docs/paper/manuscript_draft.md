# Forecasting Occupational Exposure in the Age of Generative AI: a four-criterion, externally validated index of occupational task substitutability

*Working master (single file), assembled by build_master.py from the verified parts in `submission/parts/`. Mirrors the sent version exactly (no em dashes; "Section" spelled out; source-verified references). Edit the parts, not this file.*

## Author details

**(1st / Corresponding author)**

Aaryan Mehta

Independent Researcher, FLAME University, Pune, India

Address: FLAME University, Gat No. 1270, Lavale, Off. Pune Bengaluru Highway, Pune – 412115, Maharashtra, India.

E-mail: aaryan.mehta@flame.edu.in

**(2nd author)**

Prof. Manoranjan Dash

Professor, School of Computing and Data Science, FLAME University, Pune, India

Address: FLAME University, Gat No. 1270, Lavale, Off. Pune Bengaluru Highway, Pune – 412115, Maharashtra, India.

E-mail: manoranjan.dash@flame.edu.in

**(3rd author)**

Dr. Shreya Mukherjee

Assistant Professor, School of Business, FLAME University

Address: FLAME University, Gat No. 1270, Lavale, Off. Pune Bengaluru Highway, Pune – 412115, Maharashtra, India.

ORCID iD: 0000-0002-2173-0956

E-mail: shreya.mukherjee@flame.edu.in

**Biography.** Dr. Shreya Mukherjee is an Assistant Professor of Human Resource Management at FLAME University, Pune, India. She holds a Ph.D. in HR/OB from the Faculty of Management Studies, University of Delhi. Her research focuses on employee well-being, career management, and sustainable employment, with particular emphasis on contemporary organizational challenges in service-intensive sectors. Her work has been published in leading peer-reviewed journals, including the Journal of Employment Counseling, Tourism and Hospitality Research, and Basic and Applied Social Psychology.

## Abstract
Artificial intelligence (AI) is reshaping expectations about the future of work, yet existing occupational exposure measures primarily rank occupations using a single score, offering limited insight into the mechanisms that determine AI substitutability. We develop an interpretable framework that explains occupational exposure by decomposing it into four theoretically grounded barriers: information sufficiency, objective verifiability, contextual independence, and current foundation-model capability. Using a frontier large language model as a structured evaluator, we assess 18,796 task statements across 923 U.S. O*NET occupations and aggregate task-level assessments into an occupation-level exposure index. The proposed framework demonstrates strong agreement with an established generative-AI exposure measure while remaining distinct from pre-generative-AI automation measures, indicating that generative AI represents a different technological frontier rather than an extension of earlier automation. Decomposition reveals that physical embodiment is the dominant constraint on AI substitution, whereas the relational and contextual barrier is the least measurable dimension, which we argue coincides with the most durable frontier of human work. The four-dimensional framework also predicts external exposure measures more accurately than a single composite score, demonstrating that the decomposition captures meaningful variation rather than merely redistributing an overall index. By shifting the focus from ranking occupations to explaining the mechanisms underlying occupational susceptibility, this study provides a transparent framework for technology forecasting and for anticipating how future advances in foundation models may reshape labour markets.

**Keywords:** generative artificial intelligence; future of work; occupational exposure; large language models; task-based automation; technology forecasting

**Research question.** How can occupational exposure to generative AI be explained and forecast through the underlying mechanisms that enable or constrain AI substitution?

## Highlights

- An occupation-level generative-AI substitution index for 923 US occupations.
- Four pre-registered barriers decompose why a task is exposed, not just how much.
- Exposure rises with wages (ρ = +0.42), inverting the skill-bias of past automation.
- Discriminant-validated: negative correlation with pre-LLM automation measures.
- Hardest-to-measure barrier, relational and tacit, is the most durable to automate.

## 1. Introduction

Forecasting the labour market consequences of artificial intelligence (AI) has become increasingly important as advances in foundation models extend automation beyond routine work to encompass increasingly complex cognitive activities (Gruetzemacher et al., 2020). While considerable attention has focused on identifying occupations that may be affected by generative AI, an equally important challenge is to explain why occupations differ in their susceptibility to technological substitution. Understanding the mechanisms that protect some forms of work while exposing others is essential for anticipating how occupational change will unfold as AI capabilities continue to evolve.

Recent research has addressed this challenge by developing occupation-level measures of exposure to generative AI. Building on the task-based view of technological change, these measures assess the substitutability of individual tasks and aggregate the results into a single exposure score for each occupation (Eloundou et al., 2024; Felten et al., 2021). Such measures have substantially advanced understanding of occupational exposure and have become influential tools for analysing the potential labour market consequences of generative AI. However, by reducing each occupation to a single composite score, they offer limited explanatory power regarding which protective barriers to AI substitution are likely to erode as foundation-model capabilities advance, and at what pace.

A single exposure score is informative for ranking, but it has two important limitations for technology forecasting and scientific inference. First, it lacks interpretability. It cannot distinguish whether an occupation is protected because its work requires physical presence and interaction with the real world, because successful performance cannot be objectively verified, because it depends on human relationships or undocumented contextual knowledge, or because it currently exceeds the capabilities of frontier foundation models. These represent economically distinct barriers to AI substitution, each likely to evolve differently as AI and robotics technologies advance: physical barriers may diminish through progress in robotics, capability barriers through improvements in foundation models, whereas relational and contextual barriers may prove more persistent. Collapsing these distinct mechanisms into a single score therefore limits the ability to explain and anticipate how occupational exposure is likely to change over time.

A second limitation concerns validation. Existing generative-AI exposure measures are typically evaluated by how closely they agree with other exposure measures or with human assessments, but are rarely tested against measures of earlier automation technologies. Consequently, it remains unclear whether these measures capture a phenomenon specific to generative AI or simply reflect broader patterns of computerisation. This distinction is particularly important for technology forecasting because the labour market consequences of generative AI differ from those associated with earlier waves of automation (Bone et al., 2025); forecasting models that fail to distinguish between these phenomena risk producing systematically biased projections of occupational change.

Recent labour market evidence further reinforces the need for more interpretable and discriminating measures of AI exposure. Analysing around eleven million UK online job vacancies, Bone et al. (2025) show that employer demand is increasingly restructuring at the level of skills rather than occupations: demand for AI-related skills has grown substantially, reliance on formal educational credentials has declined, and AI skills command significant wage premiums that increasingly substitute for traditional degree requirements. This shift towards skill- and task-specific hiring suggests that occupation-level averages conceal important heterogeneity in AI exposure, limiting their ability to forecast both the pace and distribution of labour market adjustment. Similarly, research on AI adoption in human resource management demonstrates that implementation outcomes depend not only on what AI can technically perform, but also on the managerial and organisational capabilities required to integrate AI effectively (Prikshat et al., 2023; Deepa et al., 2024). Together, these findings reinforce the need to move beyond composite occupation-level measures towards frameworks that explain the task-level barriers governing AI substitution.

This paper addresses both limitations by developing an interpretable framework for measuring occupational exposure to generative AI. We construct an occupation-level generative-AI substitution index by evaluating each task against four theoretically grounded barriers to AI substitution: Information Sufficiency, Objective Verifiability, Contextual Independence, and Capability Match. Rather than allowing strengths on one dimension to compensate for weaknesses on another, these barriers are combined using a non-compensatory aggregation rule that distinguishes categorical impossibility from graded difficulty. The resulting index is evaluated using pre-registered validation thresholds, including comparison with measures of pre-LLM automation, and its forecasting value is assessed through cross-validated out-of-sample prediction.

Applying this framework to 18,796 O*NET task statements spanning 923 occupations yields three principal findings. First, occupational exposure to generative AI increases with wages, reversing the skill-biased pattern associated with earlier automation technologies. Second, physical embodiment emerges as the dominant protective barrier to AI substitution across occupations. Third, contextual and relational dependence proves to be the least reliably measurable dimension, highlighting an important boundary in the current ability to measure the automation frontier.

This study makes three contributions to technology forecasting research. First, it introduces an interpretable framework that explains occupational exposure through four theoretically distinct barriers to AI substitution rather than a single composite score, shifting the focus from ranking occupations to understanding the mechanisms that shape occupational susceptibility. Second, it strengthens the methodological foundations of occupational exposure measurement through a more rigorous validation strategy: beyond demonstrating strong agreement with an established generative-AI exposure measure, the framework is shown to be empirically distinct from earlier measures of robotic and software automation while providing greater out-of-sample predictive performance than a single composite index, indicating that it captures a phenomenon specific to generative AI while improving forecasting accuracy. Third, the study provides a mechanism-level understanding of occupational susceptibility to generative AI that cannot be obtained from a single exposure score: by decomposing exposure into distinct barriers to AI substitution, it identifies which protective barrier constrains substitution across different tasks and occupations, showing that physical embodiment, rather than cognitive capability, is the dominant and most temporally stable source of protection. The analysis further reveals that the apparent "capability frontier" is largely a relational one in disguise: foundation models are often unable to substitute for digitally accessible tasks because the work depends on live human interaction or creative originality rather than on limitations in model capability alone. Finally, the analysis shows that the relational and tacit barrier is both the most difficult to measure consistently and the most persistent, indicating that the barriers hardest to measure may also be the most resistant to automation.

Alongside this mechanism-level characterisation, the study documents the reversal of the traditional wage–exposure gradient and shows that different barriers are likely to erode at different rates as foundation models and robotics advance. To our knowledge no prior work opens up the barriers to AI substitution in this way, because collapsing exposure into one number discards exactly the structure these findings inhabit.

The remainder of the paper is organised as follows. Section 2 reviews the literature on task-based automation, occupational exposure to generative AI, and the use of large language models as evaluators. Section 3 describes the data and Section 4 the methodological framework and construction of the substitution index. Section 5 presents the index and its structure; Section 6 reports the validation, reproducibility, and robustness analyses. Sections 7 to 9 discuss implications, limitations, and conclusions.

## 2. Literature Review

### 2.1 Task-based automation and barriers to technological substitution

The task-based framework provides the theoretical foundation for contemporary research on technological substitution. Rather than treating occupations as indivisible units, it conceptualises them as bundles of heterogeneous tasks that differ in their susceptibility to automation (Autor et al., 2003; Autor, 2013). Under this perspective, technological change substitutes for, and can also create, particular tasks rather than entire occupations, implying that the impact of new technologies depends on the characteristics of individual work activities rather than occupational titles alone (Acemoglu and Restrepo, 2019).

Building on this framework, research has sought to identify the characteristics that make some tasks more resistant to automation than others. Frey and Osborne (2017), in this journal, proposed three engineering bottlenecks, perception and manipulation, creative intelligence, and social intelligence, that constrain technological substitution. Autor (2015) further emphasised the importance of Polanyi's Paradox, arguing that many tasks rely on tacit knowledge that humans possess but cannot easily articulate or codify, making them inherently difficult to automate. Complementing these theoretical arguments, Deming (2017) showed empirically that occupations intensive in social skills have expanded over time and remain comparatively resilient to automation. These findings build on a broader body of work showing how routine-biased technological change polarised employment and wages by automating middle-skill routine tasks (Autor and Dorn, 2013); task-based estimates of automation risk are, moreover, considerably lower than occupation-based ones, because most occupations retain a substantial share of tasks that resist automation (Arntz et al., 2016). Collectively, these studies suggest that occupational substitutability is shaped by multiple, distinct barriers rather than a single underlying dimension, providing the conceptual basis for multidimensional approaches to measuring AI exposure.

### 2.2 Measuring occupational exposure to artificial intelligence

The emergence of generative AI has shifted attention from identifying automation bottlenecks to measuring occupational exposure empirically. Existing approaches generally estimate the extent to which AI can substitute for occupational tasks and aggregate these assessments into occupation-level exposure measures.

The most directly comparable framework is that of Eloundou et al. (2024), who combined GPT-4 assessments with human annotations to evaluate whether large language models, either independently or with complementary tools, could reduce the time required to complete O*NET tasks by at least 50%. Task-level judgements were subsequently aggregated to produce occupation-level exposure scores. Felten et al. (2021) adopted a related strategy by linking advances in AI capabilities to occupational abilities to construct the AI Occupational Exposure (AIOE) index. Earlier measures developed for previous waves of automation include Webb's (2020) patent-based indicators of exposure to robots, software, and artificial intelligence, and Brynjolfsson et al.'s (2018) Suitability for Machine Learning (SML) measure, which evaluates the extent to which work activities are amenable to machine learning technologies.

More recent work has extended exposure measurement specifically to generative AI. Felten et al. (2023) applied their occupational-exposure framework to advances in language modelling and found exposure concentrated in higher-wage, cognitively intensive occupations, while large-scale assessments that use GPT-4 as an annotator reach broadly similar conclusions, identifying clerical work as the most exposed category and judging most effects to be augmenting rather than automating (Gmyrek et al., 2023). Macro-level analyses place these task-level estimates in context: Acemoglu (2024) argues that only a fraction of exposed tasks will be profitably automated within a decade, implying modest near-term aggregate effects, and cross-country assessments emphasise that advanced economies and higher-wage cognitive work are the most exposed (Cazzaniga et al., 2024). Field experiments reinforce the augmentation reading, showing that current generative AI often raises productivity and compresses skill gaps rather than replacing workers outright (Noy and Zhang, 2023; Brynjolfsson et al., 2025).

These measures have substantially advanced understanding of occupational exposure and provided valuable tools for analysing the potential labour market consequences of emerging technologies. However, they share a common methodological characteristic: exposure is ultimately represented by a single occupation-level score. While such measures are well suited for comparing occupations, they provide limited insight into the distinct mechanisms that enable or constrain technological substitution, or into how those mechanisms may evolve differently as AI capabilities continue to advance.

### 2.3 Large language models as evaluators of occupational tasks

Recent advances in foundation models have enabled the use of large language models (LLMs) as structured evaluators of occupational tasks. Rather than generating content, LLMs are prompted to assess tasks against predefined criteria, providing a scalable alternative to expert annotation (Gilardi et al., 2023). Eloundou et al. (2024) demonstrated the feasibility of this approach by validating GPT-4 task assessments against human judgements, an early application of LLM-as-judge methodologies to occupational exposure measurement. More generally, strong language models used as evaluators have been shown to agree with human judgements at rates comparable to the agreement between human coders, although such models can also display their own biases, such as self-preference and verbosity effects (Zheng et al., 2023).

Despite these advances, the approach introduces an important methodological consideration: model-evaluator dependence. Recent evidence indicates that different frontier models can produce materially different assessments when evaluating identical occupational tasks, a 3.6-fold divergence in mean exposure with agreement as low as 57% (Yin et al., 2026). Consequently, exposure measures based on a single evaluator may partially reflect the characteristics of the model performing the assessment rather than the underlying properties of the tasks themselves. This dependence represents an important source of uncertainty in LLM-based measurement and highlights the need for transparent evaluation frameworks and rigorous validation strategies.

### 2.4 Research gap

Taken together, these literatures establish three foundations. First, task-based theories explain why occupations should be analysed at the level of individual tasks rather than treated as homogeneous units. Second, recent generative-AI exposure measures have demonstrated the feasibility of using frontier language models to quantify occupational susceptibility at scale. Third, LLM-as-judge methodologies provide an efficient mechanism for evaluating thousands of occupational tasks, while simultaneously introducing new methodological challenges concerning reliability and model dependence.

However, important gaps remain. Existing generative-AI exposure measures primarily summarise occupational exposure using a single composite score, providing limited insight into the distinct mechanisms that protect tasks from AI substitution or how those mechanisms may evolve as foundation models and robotics continue to advance. Moreover, these measures are typically validated through agreement with other generative-AI exposure measures or with human assessments, but are rarely evaluated against measures of earlier automation technologies to establish that they capture a phenomenon specific to generative AI rather than broader patterns of computerisation. Finally, although multidimensional measures are often assumed to provide richer information than a single score, little evidence exists regarding whether such decomposition improves forecasting performance. To our knowledge, no existing generative-AI exposure measure simultaneously decomposes exposure into separable, theory-grounded barriers, applies a pre-registered discriminant test against pre-LLM automation measures, and quantifies whether the decomposition improves out-of-sample forecasting over a single composite. To address these gaps, this study develops an interpretable framework that decomposes task substitutability into four theoretically grounded barriers, validates the resulting measure using both convergent and discriminant evidence, and evaluates whether the additional information contained in the decomposition improves out-of-sample forecasting relative to a single composite measure.

## 3. Data

We use O*NET 30.2 (US Department of Labor), the standard task taxonomy for this literature. After applying the inclusion criteria documented in our supplementary materials, the corpus comprises **18,796 task statements across 923 occupations** (median 20 tasks per occupation; minimum 4). Each task carries O*NET metadata used in aggregation: an occupation code, an importance rating (used as the aggregation weight), a task type (Core/Supplemental/analyst-coded), and survey provenance. Analyst-coded tasks (845; 4.5%) lack incumbent importance ratings and are treated as of within-occupation average importance, an assumption we test (Section 4.3). The scoring input for each task is its task statement together with its occupation title (the same task verb can mean different things across occupations); no other O*NET fields, and no demographic, wage, or employment data, enter the scoring or the index; the latter are used only for external analysis in Sections 5 and 6.

## 4. Methods

### 4.1 Four barriers to substitution

We score each task on four criteria, each on a {0,1,2} scale, each capturing a distinct, theory-grounded reason a task may resist generative-AI substitution. The criteria are defined to be mutually exclusive in what they measure; each definition states explicitly what it is *not* about, to prevent the criteria from collapsing onto a single underlying axis.

1. **Information Sufficiency** (the physical/embodiment barrier): can the task be completed using only digitally conveyable information, with no requirement for real-time physical presence, manipulation of objects, or embodied sensing? (Frey and Osborne, 2017, perception/manipulation; Autor, Levy and Murnane, 2003.)
2. **Objective Verifiability** (the checkable-success barrier): does the task have an objective standard of success, or is success a matter of subjective judgement or taste? (Brynjolfsson, Mitchell and Rock, 2018; Frey and Osborne, 2017, creative intelligence.)
3. **Contextual Independence** (the relational/tacit barrier): can the task be done from its description, any supplied documents, and general knowledge, or does it require real-time human interaction (negotiating, persuading, counselling) or genuinely tacit, undocumented insider knowledge? Documentable organisation-specific context (procedures, files, policies) is explicitly *not* a barrier, because it can be supplied to the model; only the relational and tacit components count. (Autor, 2015, Polanyi's Paradox; Frey and Osborne, 2017, social intelligence; Deming, 2017.)
4. **Capability Match** (the current-capability barrier): setting aside the other three, can a current frontier model produce the task's core output at or above the quality of an average human worker in the role? (Eloundou et al., 2024.)

Table 1 makes the rubric concrete with seven representative scored tasks spanning the full composite range. It shows how the four criterion scores map to a composite under the aggregation rule of Section 4.3 (composite = 0 if IS = 0 or CM = 0; otherwise the mean of the four scores divided by two) and which barrier binds in each case.

**Table 1. Worked examples of the four-criterion rubric** (actual scores from the production run).

| Task (occupation) | IS | OV | CtxI | CM | Composite | Binding barrier |
|---|:--:|:--:|:--:|:--:|:--:|---|
| Transcribe and enter claims data into the computer *(Insurance Claims Clerk)* | 2 | 2 | 2 | 2 | 1.00 | none, fully substitutable |
| Evaluate genetic data with statistical calculations *(Geneticist)* | 2 | 2 | 2 | 1 | 0.875 | capability (useful but not yet at-or-above average human) |
| Build databases for geospatial projects *(Remote Sensing Scientist)* | 2 | 2 | 1 | 1 | 0.75 | mild context dependence + capability |
| Research new product-design concepts *(Graphic Designer)* | 2 | 0 | 2 | 1 | 0.625 | objective verifiability (success is subjective) |
| Communicate with clients to determine event details *(Disc Jockey)* | 2 | 0 | 0 | 1 | 0.375 | verifiability + relational dependence |
| Disassemble timepieces for repair *(Timing Device Assembler)* | 0 | 2 | 0 | 0 | 0.00 | physical embodiment (**gate**) |
| Develop new mathematical principles *(Mathematician)* | 2 | 1 | 0 | 0 | 0.00 | current capability (**gate**) |

The two gates produce a composite of 0 by different routes: physical work the model cannot embody, and digital work beyond current capability. The two modulators (Objective Verifiability, Contextual Independence) instead pull the composite down without zeroing it, distinguishing a task AI cannot attempt from one it can attempt imperfectly.

### 4.2 Scoring procedure (research use of an LLM)

Each task was scored by GPT-4o (fixed version `gpt-4o-2024-11-20`) acting as a structured judge. Every request paired one fixed system prompt (the role, scope, and four criterion definitions) with a per-task user message containing only the task statement and occupation title. Decoding was deterministic to the extent the API permits: temperature 0 (greedy) with a fixed random seed (20260603) and an output cap of 600 tokens, using OpenAI's structured-output mode with a strict JSON schema, so each response is a well-formed object of nine fields by construction: a one-sentence justification and an integer score in {0,1,2} for each of the four criteria, except Capability Match, which has two justification fields (what is tractable, what might fail) that the model must complete before scoring. The two-field structure is a prompt-level mitigation of self-assessment over-confidence: it forces balanced reasoning without listing failure modes, which would itself anchor the score downward (Wei et al., 2022; Suri et al., 2024). Because O*NET statements often omit implementation context, a disambiguation rule instructs the model to evaluate the most plausible *digital* implementation when one exists; per the locked prompt this rule governs Information Sufficiency only and does not alter the other three criteria. The full system prompt and schema are reproduced verbatim in the supplementary materials. (This use of an LLM is a research instrument and is reported here as part of the study's methodology.)

Requests were issued synchronously and paced under the account rate limit, with per-task checkpointing so the multi-hour run is resumable. Failures are handled in two layers: transient infrastructure errors (rate-limit, 5xx, network) are retried with exponential backoff, while a content failure (a refusal or an unparseable or invalid response, near-impossible under strict schema mode) triggers up to two further attempts, the second prepending a clarifying instruction; a task that still fails is logged as a terminal failure and excluded from the index. In the event, the complete production run scored all **18,796 tasks with zero terminal failures and zero content retries**.

The prompt was developed on a curated 75-task pilot and revised over a documented sequence of versions, the last three driven by pilot results: an early version was found to collapse three of the four criteria onto a single physical/digital axis (inter-criterion correlations 0.95–0.99) and was redesigned so each criterion carries independent signal, with a final one-sentence refinement to Contextual Independence. The prompt was then frozen (any change would re-trigger the pilot), and all validation thresholds (Section 4.4) were committed before the full run.

### 4.3 Aggregation

The four criterion scores combine by a non-compensatory rule we term Design Y, following the conjunctive (non-compensatory) decision model of Einhorn (1971): a task's composite is 0 if Information Sufficiency = 0 *or* Capability Match = 0 (the two conditions representing categorical impossibility: no physical embodiment, or performance beyond current capability); otherwise it is the mean of all four criteria divided by two, in [0,1]. Objective Verifiability and Contextual Independence therefore *modulate* the composite downward without zeroing it. This distinguishes a task that AI cannot attempt from one it can attempt imperfectly, a distinction that a simple mean would erase.

Occupation scores are the importance-weighted mean of task composites. Analyst-coded tasks in mixed occupations are imputed the within-occupation mean importance; the 29 occupations composed entirely of analyst-coded tasks receive the corpus-mean importance on every task, which makes their weighted mean equal to a simple mean (these are flagged); the six tasks O*NET flags for low data precision are excluded from weighting, and there are no scoring failures to exclude. Because the imputation is an unverifiable assumption, we recompute the index dropping all analyst-coded tasks: the two rankings correlate at Spearman ρ = 0.9995 (mean absolute difference 0.002; ten occupations move by more than 0.05), so the assumption is empirically inconsequential. We also report, per occupation, the importance-weighted dispersion of task composites and a barrier decomposition (Section 5.3).

### 4.4 Validation design (pre-registered)

Three validation fronts, with thresholds fixed in advance, follow the logic of convergent and discriminant validation (Campbell and Fiske, 1959). Agreement is quantified with Cohen's κ (Cohen, 1960) and, for the ordinal criterion scores, its linear-weighted form; inter-rater consistency uses Krippendorff's α (Krippendorff, 2019); κ is interpreted against the conventional benchmarks of Landis and Koch (1977) and read alongside raw percent agreement, since a highly prevalent category can depress κ even when observed agreement is high (Byrt et al., 1993). The three fronts are:
- **Human validity:** a simple random sample of 100 tasks rated independently and blind by the research team using a guide whose criterion definitions are reproduced verbatim from the model's prompt; the pre-registered threshold is Cohen's κ ≥ 0.60 between the model and the averaged human rating.
- **Convergent validity:** Spearman correlation with Eloundou et al.'s (2024) occupation exposure; threshold ρ ≥ 0.55.
- **Discriminant validity:** the index should agree *less* with pre-LLM automation measures than with the generative-AI measure; threshold ρ(Eloundou) − ρ(Webb-AI) ≥ 0.15.

A fourth front, a multi-model reliability check that re-scores a sample with a second frontier model to bound single-evaluator dependence (κ ≥ 0.70), was executed by re-scoring 643 tasks with a second vendor's frontier model (Claude Sonnet 4.5) under the identical rubric (Section 6.1). Locking these thresholds before computing them is itself a contribution: the literature commits to no such criteria, which permits post-hoc interpretation.

### 4.5 Reproducibility and interpretability analyses

We characterise the index in three further ways. (i) *Cross-account reproducibility*: a pre-run subset had been scored on the development account, and the full production run was later executed on a separate institutional account; we report criterion-score agreement between the two runs on the 100 tasks common to both. (ii) *Text-reproducibility*: we embed every task text with a sentence-transformer (Reimers and Gurevych, 2019) and regress the LLM composite on the embeddings, asking how much of the scoring is recoverable from surface text versus context-sensitive judgement. (iii) *Interpretability*: we test whether the four-criterion decomposition carries information beyond the composite, using (a) a gate-corrected barrier-contribution decomposition, (b) within-occupation criterion heterogeneity, and (c) a cross-validated comparison of the four criteria versus the single composite at predicting an external exposure target. Throughout, the categorical gates (Information Sufficiency = 0, Capability Match = 0) are held fixed when isolating the *continuous* contribution of the criteria, since treating a gate as a low continuous value inflates apparent contributions and inter-criterion correlations.

## 5. Results

### 5.1 The index and its structure

The occupation index ranges from 0 to 0.978 (mean 0.320, median 0.277, SD 0.236); no occupation is fully exposed, and 54.8% of individual tasks are gated to 0, overwhelmingly physical work (Figure 1). The ranking is face-valid (full lists in Appendix A1). The most exposed occupations are routine-cognitive and clerical: Bookkeeping, Accounting and Auditing Clerks (0.98), Payroll and Timekeeping Clerks (0.92), Insurance Claims and Policy Processing Clerks (0.92), Data Entry Keyers (0.90), and Medical Records Specialists (0.87). The least exposed (0.00) are physically embodied: stonemasons, orderlies, surgical assistants, agricultural-equipment operators, and painters. A reader may be surprised to find skilled analytical roles such as Business Intelligence Analysts (0.83) and Statisticians (0.80) ranked among the most exposed; this reflects what the index measures, namely task-level substitutability, not whole-occupation displacement. The bulk of these occupations' codified tasks (data preparation, computation, routine reporting) are genuinely model-tractable, and the binding-constraint decomposition (Section 5.3) shows their residual protection lies in the Objective-Verifiability and Contextual-Independence *modulators* (study design, interpretation, stakeholder judgement) rather than in a physical or capability gate. High exposure here therefore denotes substitutable task content, not an imminent vanishing of the occupation.

-- Insert Figure 1 here --

By major occupational group (Figure 2; Appendix A2), exposure is highest in Computer and Mathematical occupations (0.70), notably the single most-exposed group and a reversal of earlier automation that largely spared analytical and programming work. This is followed by Office and Administrative Support (0.66), Business and Financial Operations (0.58), and Architecture and Engineering (0.56); it is lowest in Construction and Extraction (0.08), Food Preparation (0.13), Farming (0.13), and Production (0.14). Two groups (Office/Administrative Support; Healthcare Practitioners) show the widest internal dispersion, indicating occupations split between highly exposed and fully protected work (e.g., medical-records specialists vs. surgeons).

-- Insert Figure 2 here --

### 5.2 The wage inversion and the labour-market footprint

The index shows a *moderate* positive association with occupational wages: across the 767 six-digit SOC occupations matched to current wage data (US Bureau of Labor Statistics OEWS, May 2025), Spearman ρ = +0.42 (95% bootstrap CI [0.35, 0.48]), rising across wage quintiles (lowest 0.19 → highest 0.42). We are deliberate about what this does and does not show. The magnitude is moderate (the association explains under a fifth of the rank variance), so we do not treat wages as a *determinant* of exposure; the robust, load-bearing fact is the *direction*. On the same occupations, Webb's (2020) robot-exposure measure correlates ρ = −0.44 (95% CI [−0.50, −0.38]) with wage, the opposite sign; the paired reversal gap is +0.86 (95% CI [0.74, 0.96]), comfortably excluding zero. Generative AI thus *reverses* the wage gradient of robotic automation (Figure 3), pressing on higher-wage cognitive work that earlier automation left comparatively untouched (consistent with Eloundou et al., 2024; Webb, 2020). We report this as a corroborating, directional finding; the paper's validity rests on the discriminant test (Section 6.3), not on the wage magnitude.

-- Insert Figure 3 here --

Linking the index to current employment and wage data (BLS OEWS, May 2025; 767 six-digit SOC occupations, formed by collapsing O*NET sub-occupations to the BLS occupation level so employment is not double-counted, and covering ≈144 million workers and a ≈$10.3 trillion annual wage bill) quantifies the *scale* of exposure. This is a descriptive cross-sectional footprint, not a displacement forecast (the index measures technical capability, not labour-market outcomes; Section 8). Exposure concentrates in the higher-paid half of the labour market: the wage-bill-weighted mean exposure (0.38) exceeds the employment-weighted mean (0.34), and the **most-exposed half of occupations accounts for 54% of employment but 64% of the wage bill** (Figure 4). Work at exposure ≥ 0.6 is 21% of employment and 23% of the wage bill (30.6 million workers, ≈$2.4 trillion in annual wages); lowering the cut to ≥ 0.5 raises this to 29% of employment and 35% of the wage bill. The single largest exposed block is Office and Administrative Support (17.4 million workers, 86% of them in high-exposure occupations); strikingly, comparably large groups diverge completely: Office/Administrative Support is heavily exposed, while Food Preparation and Serving (13.6 million) and Transportation and Material Moving (13.0 million) have essentially none of their employment in high-exposure work. We note one nuance against a simple "exposure rises with pay" reading: the *employment-weighted* exposure profile across wage deciles is not monotonic but twin-peaked: a large lower-middle-wage clerical mass and an upper-middle professional mass are both highly exposed, with a trough between. Generative-AI exposure is therefore best described as broad across the middle-to-upper wage range rather than strictly increasing in wage.

-- Insert Figure 4 here --

### 5.3 Barrier decomposition: the embodiment moat

Decomposing why occupations are not fully exposed (with the categorical gates held fixed; Section 4.5) yields two findings. First, the **gate dominates**: on average **55% of an occupation's importance-weight is gated by Information Sufficiency and 54% by Capability Match** (95% bootstrap CI for the former [54, 57]), and these are nearly the same tasks (96% of Information-Sufficiency-gated weight is also Capability-Match-gated). Physical embodiment is therefore the dominant protective barrier across the labour market; the purely *capability*-gated set (digital tasks the model judges itself unable to do) is negligible (93 tasks, 0.5% of the corpus; 0.2% are fully digital). The clear implication for forecasting is that the dominant moat is embodiment, which is likely to erode as robotics and tele-operation advance, rather than a durable cognitive-capability gap. Examining that small capability-gated set directly is instructive, because it is the only set whose scores could rise as models improve: classifying each by the model's own stated reason shows ≈83% are gated for *durable* barriers it articulates as real-time human interaction (72%) or creative originality (8%), the social- and creative-intelligence bottlenecks, rather than transient capability limits, leaving only a handful of genuinely capability-limited tasks. The "capability frontier" is thus largely a relational and creative frontier in disguise: what protects digital cognitive work is human relationships and originality, not a cognitive gap that improving models are about to close.

Second, **among non-gated work, Objective Verifiability and Contextual Independence carry the differentiation**: holding the gate fixed, their mean contribution shares to the continuous variation are 35% and 35% respectively, versus 21% for Capability Match and 9% for Information Sufficiency; the mean Herfindahl concentration of contributions is 0.36 (uniform = 0.25; CI [0.359, 0.367]), i.e., no single criterion dominates on average but the *identity* of the dominant barrier varies across occupations: the primary continuous barrier is Objective Verifiability for 347 occupations, Contextual Independence for 334, and Capability Match for 159. The barrier that differentiates capable digital work is thus not capability but the verifiability and relational character of the work.

### 5.4 The relational barrier is the least measurable dimension

Contextual Independence, the relational/tacit barrier, is, on three independent measures, the least measurable of the four criteria: it has the lowest agreement between human raters (Krippendorff's α = 0.40), the lowest agreement between humans and the model (Cohen's κ ≈ 0.18), and the lowest predictability from task text (embedding R² = 0.46, versus ≈ 0.60 for the others). We interpret this not as a defect of the criterion's wording but as a substantive result: Contextual Independence operationalises the social-intelligence/tacit-knowledge bottleneck (Autor, 2015; Frey and Osborne, 2017; Deming, 2017), and whether a task "truly requires a human relationship" is a question without ground truth, on which reasonable raters, and a model, disagree. A criterion measuring an intrinsically immeasurable construct should look immeasurable. Crucially, decomposing the criteria rather than collapsing them into one number is what renders this immeasurability *legible* and reportable: the frontier of non-automatability coincides with a frontier of non-measurability.

## 6. Validation and reproducibility

### 6.1 Reproducibility across runs and across models

*Across runs (same model).* The production run (executed by a supervisor on an institutional account) was checked against an earlier pre-run pool that had been scored on a different account during development. On the 100 re-scored validation tasks, only 3.8% of the 400 criterion scores differed (consistent with the temperature-0 stochastic floor; the OpenAI API does not guarantee bit-exact output even at temperature 0 with a fixed seed) and none of the 100 gate decisions changed. The index is thus a property of the tasks and rubric, not of a single run or account.

*Across models (the model-evaluator dependence test).* Because a single-evaluator index is partly a measurement of the evaluator (Yin et al., 2026), we re-scored a large sample of **643 tasks (≈3.4% of the corpus)** with a second vendor's frontier model, **Claude Sonnet 4.5**, using the byte-identical system prompt, response schema, temperature, and aggregation rule. Agreement with the GPT-4o production scores is strong at the level the index publishes: the **composite correlates at Spearman ρ = 0.85**, and the **gate (exposed vs. not) at Cohen's κ = 0.82**, comparable to the index's agreement with the existing generative-AI measure (Section 6.3) and with the human raters (Section 6.2). At the individual-criterion level (read with linear weights, the appropriate metric for ordinal {0,1,2} scores, which credit a one-point near-miss rather than scoring it as full disagreement), three of the four criteria agree substantially (Capability Match κ_w = 0.73, Information Sufficiency 0.70, Objective Verifiability 0.63) and only Contextual Independence is weak (0.33); the pooled criterion κ is 0.62 weighted (0.60 unweighted, moderate). Against the pre-registered threshold (κ ≥ 0.70), the gate and composite clear it comfortably, while the pooled criterion agreement is moderate, driven almost entirely by Contextual Independence. This is the *same* pattern seen with the human raters, so across three methodologically distinct evaluators (GPT-4o, human raters, and Claude), the relational/tacit criterion is consistently the least reproducible, triangulating the immeasurability result of Section 5.4. Two caveats: the second model post-dates the production model (a harder test of family dependence, in that a capability-era difference is folded in, yet Capability Match still agreed at κ = 0.70), and no seed control is available across vendors. The composite and gate reproduce across model families; the single-evaluator concern is thereby bounded rather than eliminated.

### 6.2 Human validity

On the 100-task blind sample, agreement at the level the index publishes, the composite, is strong: the index composite correlates ρ = 0.85 with the more-independent supervisor rater's composite and ρ = 0.71 with the researcher rater's (the gate, exposed vs. not, agrees on 77–87% of tasks). Agreement at the level of individual criteria is weaker (pooled κ 0.30–0.44 per rater). This gap is largely intrinsic: the criteria that pose contestable questions show low agreement even *between* the two human raters (inter-rater ordinal α = 0.63), so the ceiling on human–model agreement is itself low. We report this transparently and treat the composite, not the individual criteria, as the validated object. The sample was rated by two of the three originally intended raters (one supervisor was unavailable), one of them the researcher; we finalise the check with these two raters and report the resulting uncertainty transparently rather than overstating the agreement.

### 6.3 Convergent and discriminant validity

The index correlates **ρ = 0.858** with Eloundou et al.'s (2024) human-labelled exposure across all 923 occupations (pre-registered threshold 0.55), rising to 0.873 against their with-tools measure and 0.911 against their model-labelled measure. Because both measures use O*NET text and an LLM rubric, we interpret this convergence as *consistency*, not independent confirmation.

The discriminant test is the stronger evidence. Against methodologically independent measures of earlier automation, the index correlates **negatively**: ρ = −0.64 with Webb's (2020) robot exposure, −0.17 with his software exposure, and −0.24 with Frey and Osborne's (2017) computerisation probability; it is weakly positive with Webb's pre-LLM "AI" patent measure (0.18) and with the AIOE (0.21). The pre-registered discriminant gap, computed on the 750 occupations common to both comparators (where ρ(Eloundou) = 0.86 and ρ(Webb-AI) = 0.18), is 0.69, far exceeding the 0.15 threshold (Figure 5; Appendix A3). Because the discriminant comparators are built from patents and expert surveys, sharing none of our method, the negative associations are genuine external evidence that the index captures generative-AI substitution rather than generic automatability. (The SML index (Brynjolfsson et al., 2018) correlated −0.16, behaving as a discriminant rather than the moderate convergent we had anticipated; supervised-ML suitability includes perceptual/physical work the index gates out. We report this as observed.)

-- Insert Figure 5 here --

### 6.4 Is the decomposition redundant with the composite? (a defensibility check)

A natural objection to any decomposed measure is that four criterion numbers may fit a target better than one composite *merely* through additional degrees of freedom, apparent interpretability that is really overfitting. We address this not as a headline result but as a defensibility check, using out-of-sample prediction, where redundant parameters are penalised rather than rewarded. Predicting Eloundou's human exposure (n = 923 occupations) by five-fold cross-validation, the single composite achieves R² = 0.68 and the four criterion means R² = 0.82; a leakage-free out-of-bag bootstrap puts the gain at **+0.14 (95% CI [0.11, 0.17]; positive in 100% of resamples)**. Because out-of-sample R² *falls* when useless parameters are added, this establishes that the decomposition is not redundant with the composite.

Two caveats temper the interpretation, and we state them rather than let a reviewer find them. First, part of the gain is mechanical: the composite is a non-linear, gated quantity, so a linear model reconstructs the target more flexibly from the four raw criteria than from one gated number; the test shows the criteria are non-redundant, not that each is an independently validated construct. Second, the strong gain is measured against the Eloundou target, which shares our method family (O*NET text scored by an LLM rubric); against the fully method-independent human-rated target (n = 100 tasks), the gain is small and **not statistically distinguishable from zero (+0.03, 95% CI [−0.06, +0.07])**. We therefore read this test narrowly, as a rebuttal to the overfitting objection and as evidence of non-redundancy, not as proof that all four criteria carry independent external signal. The discriminant test (Section 6.3) remains the paper's principal validity evidence.

One further note on within-occupation structure. Whether the four criteria vary independently *across an occupation's own tasks* is sensitive to low within-occupation variance: Information Sufficiency is near-constant within 45% of occupations once gated tasks are removed, so a naïve correlation overstates independence. We therefore compute, for each occupation with at least four non-gated tasks (n = 620 occupations), the mean of the absolute pairwise Spearman correlations among the four criterion scores across that occupation's tasks, dropping any criterion that is constant within the occupation (a constant criterion is undefined for correlation and, if scored as zero correlation, spuriously inflates apparent independence). An occupation is classed as having *independent* criteria when this mean absolute correlation is ≤ 0.40 (the conventional weak-correlation boundary), *moderate* for 0.40–0.65, and *redundant* above 0.65. On this measure the within-occupation mean absolute correlation is 0.52 (moderate) and **≈28% of occupations fall in the independent class**, consistent with the corpus-level structure (mean absolute Spearman correlation 0.39, with a single elevated pair, Objective Verifiability–Contextual Independence, at 0.75; Figure 6). The criteria are thus partially related but not redundant; we rely on the out-of-sample test above, not on within-occupation correlation, for the non-redundancy claim.

-- Insert Figure 6 here --

### 6.5 What the model adds over surface text

Predicting the composite from task-text embeddings alone yields R² = 0.62 (five-fold CV 0.62 ± 0.01), a "mixed" result: roughly 60% of the per-task scoring is recoverable from surface semantics, and ~40% reflects context-sensitive judgement. The residuals locate that 40% concretely in the model's resolution of physical/digital ambiguity that the wording disguises: it scores "monitor gauges" or "mark frames" as exposed (digital despite physical-sounding words) and "scan records into electronic format" as gated (an embodied action behind clerical words). At the occupation level the embedding model reaches ρ = 0.96 with the index; we stress that this is *distillation* (the regression is trained on the index's own labels) and not evidence the LLM is unnecessary: it shows the index, once built, can be cheaply extended to new tasks. Consistent with Section 5.4, Contextual Independence is the least text-predictable criterion (R² 0.46).

## 7. Discussion

The paper's central contribution is not the exposure ranking itself (several such rankings already exist) but a mechanism-level *anatomy* of what makes work substitutable by generative AI, which the four-barrier decomposition makes visible for the first time. Read together, the criteria tell a coherent and, in places, counter-intuitive story. **Information Sufficiency** (physical embodiment) is the dominant barrier and the model resolves it almost binarily, so more than half the labour market is protected by the body rather than by cognition. **Capability Match** almost never binds among digital work (only about 0.5% of tasks are digital yet judged beyond the model), and where it does, the model's *own* stated reasons are overwhelmingly relational or creative (Section 5.3), so the apparent "capability frontier" is largely a relational frontier in disguise: raw model capability is rarely the operative constraint on digital work. What actually differentiates capable digital work is therefore not capability but **Objective Verifiability** and **Contextual Independence**: whether success can be objectively checked, and whether it depends on a live human relationship or on tacit, undocumented context. And of these, Contextual Independence is the least measurable dimension by every route we can test (between human raters, between humans and the model, between two model families, and in decodability from task text alike), which yields the paper's sharpest inference: *the barriers hardest to measure are precisely the barriers hardest to automate*. Measurability is thus diagnostic of durability. None of this is visible to a single-score measure, because collapsing exposure into one number discards exactly the barrier-level structure in which these findings live.

Three implications follow for technology forecasting. **First**, the wage inversion (Section 5.2) reframes the distributional stakes: generative AI's exposure profile is the mirror image of robotic automation's, concentrating on higher-wage cognitive work. Forecasts and policy designed around the historical (low-wage, manual) incidence of automation will mis-target generative AI. **Second**, the embodiment-moat finding (Section 5.3) implies that the *temporal* structure of exposure is dominated by progress in robotics and embodiment, not in cognition: the model already judges itself able to attempt almost all digital work, so the protective barrier for most occupations is the human body. A band of "embodiment-only-protected" work, cognitively tractable tasks shielded only by an in-person convention, is the leading edge of further exposure. **Third**, the immeasurability of the relational barrier (Section 5.4) is itself a forecasting result: the most durable protection is the dimension that is hardest to measure, and decomposition is what makes that visible. These three results are available *because* the measure decomposes exposure rather than collapsing it, and the cross-validated test (Section 6.4) shows the decomposition is not cosmetic.

Methodologically, the paper offers a template for validating LLM-as-judge measures: pre-register thresholds, and, beyond convergent agreement with same-method measures, to test for *discriminant* divergence from independent measures of adjacent constructs. The discriminant result is what licenses the claim that the index measures generative-AI substitution specifically.

Finally, as a transparency check we looked for an early labour-market signal. Matching the index to BLS OEWS data on a consistent SOC-2018 basis from a pre-ChatGPT baseline (May 2022) to the present (May 2025). Pre-2021 baselines are excluded because OEWS changed its occupational classification then, and crossing that boundary would inject matching error. Over this window, exposure is essentially uncorrelated with employment growth (ρ = +0.02, 95% CI [−0.06, +0.09]) and weakly negatively associated with nominal wage growth (ρ = −0.18, [−0.24, −0.12]); real wage growth was near zero across the exposure distribution. We make no causal claim: the window is short and confounded by the post-2021 cooling of the technology- and finance-sector wage boom and the 2023 layoffs, which fell on the same high-exposure occupations for reasons unrelated to AI. The absence of an employment-displacement signal is consistent with the index's construct (technical capability, not realised displacement; Section 8) and with the broader finding that near-term generative-AI labour effects are so far small. It is reported as a check the paper does not rest on, not as a forecast.

### Theoretical and practical implications

This study extends the task-based theory of technological change (Autor et al., 2003; Autor, 2013) by demonstrating that occupational susceptibility to generative AI is better understood as the interaction of multiple barriers to substitution rather than as a single latent characteristic. Earlier research established that technologies automate tasks rather than occupations and identified broad bottlenecks to automation, including perception, creativity, and social intelligence (Frey and Osborne, 2017). More recent studies have operationalised these ideas through occupation-level exposure measures (Felten et al., 2021; Eloundou et al., 2024). Our findings build on this literature by showing that decomposing exposure into distinct barriers provides explanatory and predictive information beyond a single exposure score, shifting the focus from ranking occupations towards understanding the mechanisms through which occupational susceptibility evolves as AI capabilities advance.

For organisations, the framework complements emerging evidence that successful AI adoption depends not only on technological capability but also on organisational redesign and complementary human capabilities (Prikshat et al., 2023; Deepa et al., 2024). Rather than interpreting occupational exposure as an indicator of which jobs should be automated, managers can use the proposed framework to identify the specific barriers limiting AI substitution within jobs. This enables more targeted decisions regarding job redesign, human-AI collaboration, workforce planning, and reskilling, while recognising that different barriers are likely to evolve at different rates.

For policymakers, the findings support calls for more nuanced labour-market intelligence to anticipate the effects of emerging AI technologies. Previous work has highlighted that understanding AI's labour-market impact requires richer task-level data (Frank et al., 2019). Recent methodological critiques have similarly argued that more robust and transparent approaches are needed to estimate AI's workforce impacts reliably (Evans, 2025). Building on this literature, the proposed framework offers an interpretable tool that can support workforce planning, skills policy, and technology foresight by distinguishing between barriers that are likely to diminish rapidly and those that may prove comparatively persistent.

## 8. Limitations

We state the principal limitations plainly; most are shared by the entire task-based exposure literature.

**Single evaluating model.** The index is built from one frontier model's judgement, and frontier models can diverge on identical tasks (Yin et al., 2026). We bound this directly: re-scoring 643 tasks with a second vendor's frontier model (Claude Sonnet 4.5) reproduces the composite at ρ = 0.85 and the gate at κ = 0.82 (Section 6.1), so the published quantities are substantially reproducible across model families rather than artefacts of one evaluator. The concern is bounded, not eliminated: both evaluators are RLHF-trained transformer models, and a broader multi-model study would strengthen the bound further. Criterion-level agreement (especially on the relational criterion) remains lower, consistent with that construct's intrinsic contestability.

**Criterion-level validity.** The composite is validated; the individual criteria are not strongly corroborated by human raters, in part because the constructs (objective verifiability; relational dependence) are contestable even between humans (Section 6.2). We therefore report the barrier decomposition as *constraint pressure*, not as certified causal attribution.

**Capability Match is a self-assessment.** The criterion asks a model to judge model capability. The anticipated over-confidence did not appear; the model was, if anything, more conservative than human raters. The conflict of interest is nonetheless acknowledged.

**Substitution, not augmentation.** By construction the index scores full substitutability; tasks that AI substantially assists without replacing score 0. The index thus understates the broader economic footprint of generative AI and should not be read as a measure of "affectedness" (cf. Massenkoff and McCrory, 2026).

**Task interdependence.** Occupation scores are importance-weighted task means, ignoring that tasks within a job are interdependent; no published exposure index corrects for this (Autor, 2013).

**Geographic and temporal scope.** The index, O*NET, the BLS employment/wage data, and all comparators are US-based, so the results do not transfer directly to other labour markets. The index reflects model capability as of the evaluating model's training cutoff (October 2023), not the calendar date of any later analysis. Crucially, this temporal error is *one-directional and bounded*, not symmetric: the dominant gate is physical embodiment (54% of tasks), which no disembodied model can overcome regardless of vintage; only 0.5% of tasks are digital yet capability-gated, and a classification of the model's own stated reasons shows ≈83% of even those are gated for *durable* relational or creative reasons (real-time human interaction, creative originality) rather than transient capability gaps, so the genuinely revisable set is a small fraction of 0.5% (Section 5.3); and the other three criteria are fixed properties of the task rather than capability claims. Because capability judgements can revise only upward, and the evaluating model was already more conservative about model capability than the human raters (Section 6.2), the index is best read as a *conservative lower bound* on current exposure: a newer model would, if anything, raise scores, never lower them, and the ranking is more stable still.

**Comparator provenance.** The external comparators differ in vintage, scope, and method, and we disclose this rather than treat them as interchangeable: Eloundou et al. (GPT-4, O*NET 27.2, a ≥50%-time-reduction "speedup" rather than substitution construct), Webb (US patent text, pre-LLM), the AIOE (Felten et al.; ten EFF AI-progress applications linked to 52 O*NET abilities, pre-LLM), Brynjolfsson et al.'s SML (a 23-question supervised-machine-learning rubric over O*NET work activities, 2018), and Frey and Osborne (2017; expert labels for 70 occupations extrapolated to 702). For the *discriminant* comparators this heterogeneity is the design; their pre-LLM character is precisely what the discriminant test exploits. For the *convergent* comparator (Eloundou), the shared method and older O*NET version mean the agreement is consistency rather than independent confirmation, and any inter-version change in task text attenuates it.

None of these undermines the validated composite; each is either bounded, shared by the field, or addressed by a planned step.

## 9. Conclusion

We have built and validated an occupation-level index of generative-AI task substitutability for 923 US occupations that, unlike existing single-score measures, decomposes exposure into four pre-registered, theory-grounded barriers. The index is face-valid, convergent with the existing generative-AI measure, corroborated by human raters at the composite level, and (most distinctively) discriminant-valid against methodologically independent measures of prior automation. Substantively, generative-AI exposure inverts the skill bias of past automation, is gated overwhelmingly by physical embodiment, and exposes the relational/tacit barrier as intrinsically the least measurable and most durable form of protection. A cross-validated test confirms the decomposition carries information beyond a single score. The framework provides a more interpretable and more rigorously validated basis for forecasting the occupational incidence of generative AI, and a foundation for extending exposure to a two-dimensional measure of workforce vulnerability that incorporates individual adaptive capacity.

## References

Acemoglu, D. (2024). The simple macroeconomics of AI. *Economic Policy* 40(121), 13–58.

Acemoglu, D., Restrepo, P. (2019). Automation and new tasks: how technology displaces and reinstates labor. *Journal of Economic Perspectives* 33(2), 3–30.

Arntz, M., Gregory, T., Zierahn, U. (2016). The risk of automation for jobs in OECD countries. *OECD Social, Employment and Migration Working Papers* No. 189.

Autor, D., Levy, F., Murnane, R. (2003). The skill content of recent technological change. *Quarterly Journal of Economics* 118(4), 1279–1333.

Autor, D. (2013). The "task approach" to labor markets. *Journal for Labour Market Research* 46(3), 185–199.

Autor, D. (2015). Why are there still so many jobs? *Journal of Economic Perspectives* 29(3), 3–30.

Autor, D.H., Dorn, D. (2013). The growth of low-skill service jobs and the polarization of the US labor market. *American Economic Review* 103(5), 1553–1597.

Bone, M., González Ehlinger, E., Stephany, F. (2025). Skills or degree? The rise of skill-based hiring for AI and green jobs. *Technological Forecasting and Social Change* 214, 124042.

Brynjolfsson, E., Li, D., Raymond, L. (2025). Generative AI at work. *Quarterly Journal of Economics* 140(2), 889–942.

Brynjolfsson, E., Mitchell, T., Rock, D. (2018). What can machines learn, and what does it mean for occupations and the economy? *AEA Papers and Proceedings* 108, 43–47.

Byrt, T., Bishop, J., Carlin, J.B. (1993). Bias, prevalence and kappa. *Journal of Clinical Epidemiology* 46(5), 423–429.

Campbell, D.T., Fiske, D.W. (1959). Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin* 56(2), 81–105.

Cazzaniga, M., Jaumotte, F., Li, L., Melina, G., Panton, A.J., Pizzinelli, C., Rockall, E., Tavares, M.M. (2024). Gen-AI: artificial intelligence and the future of work. *IMF Staff Discussion Note* SDN/2024/001.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement* 20(1), 37–46.

Deepa, R., Sekar, S., Malik, A., Kumar, J., Attri, R. (2024). Impact of AI-focussed technologies on social and technical competencies for HR managers, A systematic review and research agenda. *Technological Forecasting and Social Change* 201, 123318.

Deming, D. (2017). The growing importance of social skills in the labor market. *Quarterly Journal of Economics* 132(4), 1593–1640.

Einhorn, H. (1971). Use of nonlinear, noncompensatory models as a function of task and amount of information. *Organizational Behavior and Human Performance* 6, 1–27.

Eloundou, T., Manning, S., Mishkin, P., Rock, D. (2024). GPTs are GPTs: labor market impact potential of large language models. *Science* 384(6702), 1306–1308.

Evans, A.J. (2025). Methodological implications of using machine learning to estimate the impact of AI on the workforce. *Technological Forecasting and Social Change* 218, 124197.

Felten, E., Raj, M., Seamans, R. (2021). Occupational, industry, and geographic exposure to artificial intelligence: a novel dataset and its potential uses. *Strategic Management Journal* 42(12), 2195–2217.

Felten, E., Raj, M., Seamans, R. (2023). How will language modelers like ChatGPT affect occupations and industries? *arXiv* 2303.01157.

Frank, M.R., Autor, D., Bessen, J.E., Brynjolfsson, E., Cebrian, M., Deming, D.J., Feldman, M., Groh, M., Lobo, J., Moro, E., Wang, D., Youn, H., Rahwan, I. (2019). Toward understanding the impact of artificial intelligence on labor. *Proceedings of the National Academy of Sciences* 116(14), 6531–6539.

Frey, C.B., Osborne, M. (2017). The future of employment: How susceptible are jobs to computerisation? *Technological Forecasting and Social Change* 114, 254–280.

Gilardi, F., Alizadeh, M., Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *Proceedings of the National Academy of Sciences* 120(30), e2305016120.

Gmyrek, P., Berg, J., Bescond, D. (2023). Generative AI and jobs: a global analysis of potential effects on job quantity and quality. *ILO Working Paper* 96.

Gruetzemacher, R., Paradice, D., Lee, K.B. (2020). Forecasting extreme labor displacement: A survey of AI practitioners. *Technological Forecasting and Social Change* 161, 120323.

Krippendorff, K. (2019). *Content Analysis: An Introduction to Its Methodology* (4th ed.). SAGE Publications.

Landis, J.R., Koch, G.G. (1977). The measurement of observer agreement for categorical data. *Biometrics* 33(1), 159–174.

Massenkoff, M., McCrory, P. (2026). Labor market impacts of AI: a new measure and early evidence. Anthropic. Available at: https://www.anthropic.com/research/labor-market-impacts

Noy, S., Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science* 381(6654), 187–192.

Prikshat, V., Islam, M., Patel, P., Malik, A., Budhwar, P., Gupta, S. (2023). AI-augmented HRM: Literature review and a proposed multilevel framework for future research. *Technological Forecasting and Social Change* 193, 122645.

Reimers, N., Gurevych, I. (2019). Sentence-BERT: sentence embeddings using Siamese BERT-networks. *Proceedings of EMNLP-IJCNLP 2019*, 3982–3992.

Suri, G., Slater, L.R., Ziaee, A., Nguyen, M. (2024). Do large language models show decision heuristics similar to humans? A case study using GPT-3.5. *Journal of Experimental Psychology: General* 153(4), 1066–1075.

Webb, M. (2020). The impact of artificial intelligence on the labor market. Working paper, Stanford University (SSRN 3482150).

Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems* 35.

Yin, M., Vu, H., Persico, C. (2026). How (un)stable are LLM occupational exposure scores? Evidence from multi-model replication. *NBER Working Paper* 35110.

Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E.P., Zhang, H., Gonzalez, J.E., Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems* 36.

## Declarations

**Data availability.** The O\*NET data are public (US Department of Labor). Employment and wage data are from the public BLS Occupational Employment and Wage Statistics (OEWS) national file, May 2025. The comparator data (Eloundou et al., Webb, Felten AIOE, Brynjolfsson SML, Frey and Osborne) are obtained from the authors' public replication materials. The scored index, occupation-level results, and analysis code are available from the authors and in a public repository.

**CRediT author contributions.** Aaryan Mehta: conceptualisation, methodology, software, formal analysis, writing (original draft). Manoranjan Dash: conceptualisation, validation, supervision, writing (review and editing). Shreya Mukherjee: validation, supervision, writing (review and editing).

**Declaration of competing interest.** The authors declare no competing interests.

**Funding.** No funding was provided for the research.

**Declaration of Generative AI and AI-assisted technologies in the writing process.** The use of GPT-4o as the task-scoring instrument is part of the study's methodology and is described in Section 4.2.

# Appendix A1. Most- and least-exposed occupations (of 923)

**Top 25 (most exposed)**

| # | Occupation | Exposure | Tasks |
|---|---|---|---|
| 1 | Bookkeeping, Accounting, and Auditing Clerks | 0.978 | 28 |
| 2 | Payroll and Timekeeping Clerks | 0.917 | 21 |
| 3 | Insurance Claims and Policy Processing Clerks | 0.915 | 25 |
| 4 | Data Entry Keyers | 0.898 | 9 |
| 5 | Logistics Analysts | 0.876 | 31 |
| 6 | Order Clerks | 0.875 | 19 |
| 7 | Correspondence Clerks | 0.870 | 17 |
| 8 | Medical Records Specialists | 0.868 | 17 |
| 9 | Freight Forwarders | 0.862 | 31 |
| 10 | Court, Municipal, and License Clerks | 0.856 | 30 |
| 11 | Data Warehousing Specialists | 0.855 | 18 |
| 12 | Statistical Assistants | 0.842 | 14 |
| 13 | Word Processors and Typists | 0.839 | 19 |
| 14 | Business Intelligence Analysts | 0.834 | 17 |
| 15 | Cartographers and Photogrammetrists | 0.832 | 14 |
| 16 | Proofreaders and Copy Markers | 0.825 | 11 |
| 17 | Travel Agents | 0.824 | 8 |
| 18 | Billing and Posting Clerks | 0.822 | 28 |
| 19 | Tax Preparers | 0.809 | 12 |
| 20 | Procurement Clerks | 0.805 | 19 |
| 21 | Production, Planning, and Expediting Clerks | 0.805 | 17 |
| 22 | Court Reporters and Simultaneous Captioners | 0.801 | 14 |
| 23 | Statisticians | 0.801 | 19 |
| 24 | Dispatchers, Except Police, Fire, and Ambulance | 0.799 | 12 |
| 25 | Medical Transcriptionists | 0.797 | 15 |

**Bottom 25 (least exposed)**

| Rank | Occupation | Exposure | Tasks |
|---|---|---|---|
| 923 | Orderlies | 0.000 | 22 |
| 922 | Ophthalmic Laboratory Technicians | 0.000 | 18 |
| 921 | Packaging and Filling Machine Operators and Tenders | 0.000 | 20 |
| 920 | Painting, Coating, and Decorating Workers | 0.000 | 9 |
| 885 | Tire Builders | 0.000 | 20 |
| 862 | Laundry and Dry-Cleaning Workers | 0.000 | 23 |
| 864 | Roof Bolters, Mining | 0.000 | 14 |
| 863 | Helpers--Extraction Workers | 0.000 | 14 |
| 868 | Bus and Truck Mechanics and Diesel Engine Specialists | 0.000 | 26 |
| 867 | Rock Splitters, Quarry | 0.000 | 9 |
| 866 | Roustabouts, Oil and Gas | 0.000 | 13 |
| 869 | Meat, Poultry, and Fish Cutters and Trimmers | 0.000 | 12 |
| 865 | Continuous Mining Machine Operators | 0.000 | 15 |
| 897 | Highway Maintenance Workers | 0.000 | 19 |
| 896 | Rail-Track Laying and Maintenance Equipment Operators | 0.000 | 26 |
| 899 | Sewers, Hand | 0.000 | 11 |
| 918 | Agricultural Equipment Operators | 0.000 | 17 |
| 919 | Prosthodontists | 0.000 | 12 |
| 886 | Paper Goods Machine Setters, Operators, and Tenders | 0.000 | 14 |
| 887 | Stone Cutters and Carvers, Manufacturing | 0.000 | 16 |
| 889 | Fiberglass Laminators and Fabricators | 0.000 | 16 |
| 888 | Riggers | 0.000 | 14 |
| 890 | Histology Technicians | 0.000 | 8 |
| 895 | Terrazzo Workers and Finishers | 0.000 | 26 |
| 878 | Refractory Materials Repairers, Except Brickmasons | 0.000 | 10 |

# Appendix A2. Exposure by SOC major group

| SOC major group | Occ. | Mean exposure | SD | Employment (M) |
|---|---|---|---|---|
| Computer & Mathematical | 36 | 0.697 | 0.10 | 5.3 |
| Office & Administrative Support | 51 | 0.661 | 0.22 | 17.4 |
| Business & Financial | 48 | 0.584 | 0.14 | 10.0 |
| Architecture & Engineering | 56 | 0.558 | 0.14 | 2.6 |
| Legal | 7 | 0.483 | 0.19 | 1.3 |
| Management | 56 | 0.472 | 0.10 | 11.1 |
| Sales & Related | 22 | 0.459 | 0.16 | 13.3 |
| Life, Physical & Social Science | 60 | 0.453 | 0.17 | 1.5 |
| Arts, Design, Entertainment, Sports & Media | 40 | 0.338 | 0.18 | 1.9 |
| Educational Instruction & Library | 62 | 0.298 | 0.10 | 7.0 |
| Community & Social Service | 14 | 0.275 | 0.11 | 2.0 |
| Healthcare Practitioners & Technical | 89 | 0.217 | 0.15 | 9.5 |
| Protective Service | 26 | 0.213 | 0.12 | 3.8 |
| Transportation & Material Moving | 52 | 0.196 | 0.13 | 13.0 |
| Healthcare Support | 19 | 0.192 | 0.18 | 3.6 |
| Personal Care & Service | 31 | 0.179 | 0.10 | 3.1 |
| Building & Grounds Cleaning & Maintenance | 8 | 0.142 | 0.17 | 4.5 |
| Production | 107 | 0.137 | 0.13 | 6.6 |
| Installation, Maintenance & Repair | 50 | 0.130 | 0.10 | 6.1 |
| Farming, Fishing & Forestry | 12 | 0.129 | 0.09 | 0.4 |
| Food Preparation & Serving | 16 | 0.126 | 0.12 | 13.6 |
| Construction & Extraction | 61 | 0.077 | 0.12 | 6.4 |

# Appendix A3. External validation (Spearman ρ with the index)

| Comparator | ρ | n | Role |
|---|---|---|---|
| Eloundou E1 (human-labelled) | +0.858 | 923 | Tier 3 convergent |
| Eloundou E1 (model-labelled) | +0.911 | 923 | Tier 3 convergent |
| Eloundou E2 with-tools (human) | +0.873 | 923 | Tier 3 convergent |
| Brynjolfsson SML | -0.162 | 750 | Tier 5 mixed |
| Felten AIOE | +0.214 | 750 | reference |
| Frey-Osborne computerisation | -0.235 | 681 | reference |
| Webb AI (patent, pre-LLM) | +0.176 | 750 | Tier 6 discriminant |
| Webb software | -0.171 | 750 | Tier 6 discriminant |
| Webb robots | -0.637 | 750 | Tier 6 discriminant |

## Figure captions

*Figures are attached as separate image files (Figure_1 to Figure_6).*

**Figure 1.** Distribution of occupation-level generative-AI exposure (n = 923). The index is right-skewed (mean 0.32); no occupation is fully exposed.

**Figure 2.** Mean exposure by SOC major group, with ±1 SD across occupations. Cognitive and clerical groups rank highest, physical and manual groups lowest, the generative-AI sectoral signature.

**Figure 3.** The wage inversion. Left: the index versus occupational mean annual wage (Spearman ρ = +0.42). Right: Webb's (2020) robot-exposure measure versus wage (ρ = −0.44). Same 6-digit SOC occupations; wages from BLS OEWS May 2025; log wage axis.

**Figure 4.** Labour-market footprint: share of US employment versus share of the national wage bill, by exposure band (BLS OEWS May 2025, deduplicated to the 6-digit SOC level). Exposed work is a larger share of the wage bill than of employment.

**Figure 5.** Convergent versus discriminant validity: Spearman ρ of the index with each comparator. Teal = generative-AI measures (Eloundou); red = pre-LLM automation measures (Webb robots/software, Frey–Osborne, SML); grey = ambiguous (AIOE, Webb-AI patent). The index agrees with the former and disagrees with the latter.

**Figure 6.** Inter-criterion Spearman correlations on non-gated (PASS) tasks. The four criteria are largely separable; the single elevated pair is Objective Verifiability–Contextual Independence (0.75).
