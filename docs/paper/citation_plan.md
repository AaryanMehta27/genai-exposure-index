# Citation Plan — candidate references to strengthen the manuscript

Compiled 30 June 2026. Purpose: raise the reference count from 19 (thin for TFSC) toward ~35 and
deepen the paper's validity/credibility. **These are NOT yet inserted into the manuscript** — this is
a shortlist for the authors to place. Every reference below was verified against its source (real
paper, exact bibliographic details confirmed via web search). For each: the target location in the
paper, the exact claim it supports, and why it helps.

Priority key: **[V]** = validity/credibility (methods we actually use or foundational validation
sources — highest value, some are near-obligatory); **[D]** = literature depth (engagement TFSC
reviewers expect).

---

## A. Methods we actually use but do not yet cite (near-obligatory — a reviewer will ask)

**[V] Sentence-BERT.** We build the reproducibility analysis on sentence-transformer embeddings
(`all-mpnet-base-v2`) but cite no source for the method.
- *Where:* §3.1 (why raw similarity is insufficient), §4.5(ii), §6.5 (BERT reproducibility).
- *Cite:* Reimers, N., Gurevych, I. (2019). Sentence-BERT: sentence embeddings using Siamese BERT-networks. *EMNLP-IJCNLP 2019*, 3982–3992.

**[V] Cohen's kappa.** We report Cohen's κ throughout validation with no source.
- *Where:* §6.1, §6.2 (first use of "Cohen's κ").
- *Cite:* Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement* 20(1), 37–46.

**[V] κ interpretation bands.** We call κ 0.82 "almost perfect" / 0.6 "moderate" — those exact bands are Landis & Koch's.
- *Where:* §6.1 (the "substantial/almost perfect" reading), §6.2.
- *Cite:* Landis, J.R., Koch, G.G. (1977). The measurement of observer agreement for categorical data. *Biometrics* 33(1), 159–174.

**[V] Krippendorff's alpha.** We report inter-rater ordinal α (0.63) with no source.
- *Where:* §6.2 (inter-rater α); Methods §4.4.
- *Cite:* Krippendorff, K. (2019). *Content Analysis: An Introduction to Its Methodology* (4th ed.). SAGE.

**[V] The prevalence/kappa paradox.** We explicitly explain that the prevalent zero-gated category depresses κ — that is a named, citable phenomenon.
- *Where:* §6.2 (why criterion κ is low despite high agreement); Methods §4.4 (why we also report percent agreement/confusion matrix).
- *Cite:* Byrt, T., Bishop, J., Carlin, J.B. (1993). Bias, prevalence and kappa. *Journal of Clinical Epidemiology* 46(5), 423–429.

---

## B. The validation framework's foundational source (single highest-credibility add)

**[V] Convergent & discriminant validity.** Our entire validation design (convergent with same-construct
measures, discriminant from adjacent constructs) is exactly Campbell & Fiske's construct — citing it
grounds our "methodological contribution" claim in the psychometric canon and signals we know the
measurement-validity literature.
- *Where:* §4.4 (validation design; "test for *discriminant* divergence"), §6.3, and the Discussion's
  "template for validating LLM-as-judge measures" (§7).
- *Cite:* Campbell, D.T., Fiske, D.W. (1959). Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin* 56(2), 81–105.

---

## C. LLM-as-judge methodology (§2.3 and §4.2 — currently thin, only Eloundou + Yin et al.)

**[V] LLM annotation reliability.** Supports "LLMs … provide a scalable alternative to expert annotation."
- *Where:* §2.3 (opening); §4.2 (justifying the LLM-as-judge choice).
- *Cite:* Gilardi, F., Alizadeh, M., Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *PNAS* 120(30), e2305016120.

**[V] LLM-as-judge validity *and* its biases.** GPT-4 judges match human preferences >80%, but the paper
also documents self-enhancement/position/verbosity biases — which directly motivates our bias-aware
prompt design (two-field Capability Match, anti-anchoring).
- *Where:* §2.3 (LLM-as-judge feasibility); §4.2 (self-assessment-bias mitigation).
- *Cite:* Zheng, L., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *NeurIPS 2023 Datasets and Benchmarks Track* (arXiv:2306.05685).

---

## D. Task-based framework & the automation-risk debate (§2.1 — deepen, add balance)

**[D] Labour-market polarization from routine automation** — the pre-GenAI pattern our wage inversion
reverses (strengthens §5.2's contrast).
- *Where:* §2.1 (task framework), §5.2 (the inversion).
- *Cite:* Autor, D.H., Dorn, D. (2013). The growth of low-skill service jobs and the polarization of the US labor market. *American Economic Review* 103(5), 1553–1597.

**[D] The task-vs-occupation critique of Frey–Osborne** — shows *why* we score at the task level (9% vs
47% automatable); a balance citation reviewers value, and it supports our methodological choice.
- *Where:* §2.1 or §2.2 (task-level rationale); §8 (task interdependence limitation).
- *Cite:* Arntz, M., Gregory, T., Zierahn, U. (2016). The risk of automation for jobs in OECD countries. *OECD Social, Employment and Migration Working Papers* No. 189.

---

## E. Recent generative-AI exposure & impact (§2.2, §5, §7 — currently misses 2023–2025 wave)

**[D] The GenAI-specific AIOE update** — directly comparable, and independently finds a *positive*
wage–exposure correlation (corroborates our wage inversion).
- *Where:* §2.2 (exposure measures); §5.2 (wage inversion corroboration).
- *Cite:* Felten, E., Raj, M., Seamans, R. (2023). How will language modelers like ChatGPT affect occupations and industries? arXiv:2303.01157.

**[D] ILO global GPT-4 exposure** — same LLM-as-judge approach; finds clerical work most exposed and the
effect mostly *augmenting* — corroborates our clerical-top ranking (§5.1) and substitution-only scope (§3.3).
- *Where:* §2.2; §5.1 (clerical at the top); §3.3 / §8 (augmentation vs substitution).
- *Cite:* Gmyrek, P., Berg, J., Bescond, D. (2023). Generative AI and jobs: a global analysis of potential effects on job quantity and quality. *ILO Working Paper* 96.

**[D] Task-based macro of AI** — "only 23% of AI-exposed tasks are profitably automated within a decade"
supports our capability-≠-adoption framing and the *modest near-term* effects (aligns with our null
wage-change result, §7).
- *Where:* §2.2; §7 (early labour-market signal / implications).
- *Cite:* Acemoglu, D. (2024). The simple macroeconomics of AI. *Economic Policy* 40(121), 13–58.

**[D] IMF macro exposure** — recent, policy-facing; higher exposure of cognitive-intensive, higher-wage,
advanced-economy work (corroborates the wage inversion and US-scope framing).
- *Where:* §2.2; §5.2; §7.
- *Cite:* Cazzaniga, M., Jaumotte, F., Li, L., Melina, G., Panton, A.J., Pizzinelli, C., Rockall, E., Tavares, M.M. (2024). Gen-AI: artificial intelligence and the future of work. *IMF Staff Discussion Note* SDN/2024/001.

**[D] Field evidence of GenAI *augmentation*** — supports the substitution-vs-augmentation distinction
(§3.3) and the discussion of why the index measures substitution only.
- *Where:* §2.2; §3.3 (scope); §7.
- *Cite:* Brynjolfsson, E., Li, D., Raymond, L. (2025). Generative AI at work. *Quarterly Journal of Economics* 140(2), 889–942.

**[D] Experimental GenAI productivity** — ChatGPT cuts writing time 40%, compresses skill inequality;
grounds the augmentation/affectedness point.
- *Where:* §2.2; §7.
- *Cite:* Noy, S., Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science* 381(6654), 187–192.

---

## Summary

- **16 verified candidate references** → would take the list from 19 to ~35 (healthy for TFSC).
- **Group A (5) + B (1) + C (2) = 8 are high-value [V]**: methods we already use or foundational
  validation sources. These should be prioritised — a reviewer would flag their absence.
- **Groups D–E (8) are depth [D]**: they engage the 2013 polarization literature, the automation-risk
  debate, and the 2023–2025 GenAI-exposure wave, several of which independently *corroborate* our own
  findings (wage inversion, clerical-top, augmentation, modest near-term effects).
- Separately, three *existing* entries still need the authors to finalise (from the citation audit):
  confirm the **Anthropic (2025)** exact title/URL, the **Bone et al. (2025)** volume (RePEc lists v214,
  our entry says 213), and Dr. Mukherjee's **Gruetzemacher / Prikshat / Deepa** details.
