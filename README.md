# Generative AI Exposure Index

Replication materials for the paper:

> **Forecasting Occupational Exposure in the Age of Generative AI: a four-criterion, externally validated index of occupational task substitutability**
> Aaryan Mehta, Manoranjan Dash, Shreya Mukherjee — FLAME University, Pune, India.
> Manuscript submitted to *Technological Forecasting and Social Change*.

## What this is

An interpretable, occupation-level index of how substitutable US occupational tasks are by current generative AI. Each of 18,796 O\*NET task statements (923 occupations) is scored by a frontier large language model (GPT-4o) acting as a structured judge against four pre-registered barriers to substitution — Information Sufficiency, Objective Verifiability, Contextual Independence, and Capability Match — and aggregated to the occupation level under a non-compensatory ("Design Y") rule.

## Key outputs

| File | What it contains |
|---|---|
| `data/processed/occupation_exposure_index.csv` | The occupation-level exposure index (923 occupations). |
| `data/processed/scored_master_tasks_shuffled.csv` | Task-level criterion scores and model justifications (18,796 tasks). |
| `data/processed/occupation_wage_employment.csv` | The index linked to BLS OEWS (May 2025) employment and wages. |
| `data/processed/validation/` | The 100-task human-validation sample and rating keys. |
| `docs/paper/submission/` | Manuscript, title page, highlights, appendices, figures, and supplementary materials. |
| `docs/data_documentation.md` | Full methodology, data provenance, and decision history. |

## Repository layout

- `src/` — the analysis pipeline (`01_…` through `20_…`) and the frozen scoring instrument `rubric_prompt.py` (system prompt + strict JSON schema).
- `docs/` — methodology documentation and the paper (Markdown source and built files).
- `data/processed/` — derived datasets and results.

## Data sources (not redistributed here)

- **O\*NET 30.2** — US Department of Labor (CC BY 4.0): https://www.onetcenter.org/database.html
- **BLS OEWS**, May 2025 — US Bureau of Labor Statistics: https://www.bls.gov/oes/
- **Comparator measures** — Eloundou et al. (2024), Webb (2020), Felten et al. (AIOE), Brynjolfsson et al. (SML), Frey and Osborne (2017), from the authors' public replication materials.

Raw O\*NET/BLS files and the 55 MB sentence-embedding matrix are not included; both are large and reproducible from the sources above and the scripts in `src/`.

## Reproducing the study

Run the scripts in `src/` in numerical order. Scoring (`03_score_tasks.py`) calls the OpenAI API; set `OPENAI_API_KEY` in your environment. **No API key is stored in this repository.** The complete scoring configuration and the verbatim prompt are in `src/rubric_prompt.py` and `docs/paper/submission/parts/Supplementary_Materials.md`.

## Citation

Mehta, A., Dash, M., & Mukherjee, S. (2026). *Forecasting Occupational Exposure in the Age of Generative AI: a four-criterion, externally validated index of occupational task substitutability.* Manuscript submitted for publication.

## License

Code is released under the MIT License (see `LICENSE`). O\*NET-derived data are subject to O\*NET's CC BY 4.0 terms, with attribution to O\*NET (US Department of Labor).
