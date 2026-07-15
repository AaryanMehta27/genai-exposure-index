"""Wire the 16 verified depth-citations into the submission manuscript
(parts/Manuscript.md), in the paper's tone and the clean style (no em dashes,
'Section' spelled out). In-text insertions + alphabetical reference-list entries.
Idempotent-ish: prints any anchor NOT FOUND."""
from pathlib import Path
P = Path(__file__).resolve().parent / "parts" / "Manuscript.md"
t = P.read_text(encoding="utf-8")

NEW22 = ("More recent work has extended exposure measurement specifically to generative AI. "
 "Felten et al. (2023) applied their occupational-exposure framework to advances in language "
 "modelling and found exposure concentrated in higher-wage, cognitively intensive occupations, "
 "while large-scale assessments that use GPT-4 as an annotator reach broadly similar conclusions, "
 "identifying clerical work as the most exposed category and judging most effects to be augmenting "
 "rather than automating (Gmyrek et al., 2023). Macro-level analyses place these task-level "
 "estimates in context: Acemoglu (2024) argues that only a fraction of exposed tasks will be "
 "profitably automated within a decade, implying modest near-term aggregate effects, and "
 "cross-country assessments emphasise that advanced economies and higher-wage cognitive work are "
 "the most exposed (Cazzaniga et al., 2024). Field experiments reinforce the augmentation reading, "
 "showing that current generative AI often raises productivity and compresses skill gaps rather "
 "than replacing workers outright (Noy and Zhang, 2023; Brynjolfsson et al., 2025).")

INTEXT = {
 # 2.1 — Autor & Dorn 2013, Arntz et al. 2016
 "remain comparatively resilient to automation. Collectively, these studies suggest that occupational substitutability":
   "remain comparatively resilient to automation. These findings build on a broader body of work showing how "
   "routine-biased technological change polarised employment and wages by automating middle-skill routine tasks "
   "(Autor and Dorn, 2013); task-based estimates of automation risk are, moreover, considerably lower than "
   "occupation-based ones, because most occupations retain a substantial share of tasks that resist automation "
   "(Arntz et al., 2016). Collectively, these studies suggest that occupational substitutability",
 # 2.2 — new paragraph (Felten 2023, Gmyrek 2023, Acemoglu 2024, Cazzaniga 2024, Noy-Zhang 2023, Brynjolfsson 2025)
 "amenable to machine learning technologies.\n\nThese measures have substantially advanced understanding":
   "amenable to machine learning technologies.\n\n" + NEW22 + "\n\nThese measures have substantially advanced understanding",
 # 2.3 — Gilardi 2023, Zheng 2023
 "providing a scalable alternative to expert annotation.":
   "providing a scalable alternative to expert annotation (Gilardi et al., 2023).",
 "establishing LLM-as-judge methodologies as a practical tool for occupational exposure measurement.":
   "establishing LLM-as-judge methodologies as a practical tool for occupational exposure measurement. More "
   "generally, strong language models used as evaluators have been shown to agree with human judgements at rates "
   "comparable to the agreement between human coders, although such models can also display their own biases, "
   "such as self-preference and verbosity effects (Zheng et al., 2023).",
 # 4.4 — Campbell & Fiske 1959, Cohen 1960, Krippendorff 2019, Landis & Koch 1977, Byrt et al. 1993
 "Three validation fronts, with thresholds fixed in advance:":
   "Three validation fronts, with thresholds fixed in advance, follow the logic of convergent and discriminant "
   "validation (Campbell and Fiske, 1959). Agreement is quantified with Cohen's κ (Cohen, 1960) and, for the "
   "ordinal criterion scores, its linear-weighted form; inter-rater consistency uses Krippendorff's α "
   "(Krippendorff, 2019); κ is interpreted against the conventional benchmarks of Landis and Koch (1977) and read "
   "alongside raw percent agreement, since a highly prevalent category can depress κ even when observed agreement "
   "is high (Byrt et al., 1993). The three fronts are:",
 # 4.5 — Reimers & Gurevych 2019
 "we embed every task text with a sentence-transformer and regress the LLM composite on the embeddings":
   "we embed every task text with a sentence-transformer (Reimers and Gurevych, 2019) and regress the LLM composite on the embeddings",
}

# reference-list insertions: replace an existing entry with itself + new entries (alphabetical)
REFS = {
 "Acemoglu, D., Restrepo, P. (2019). Automation and new tasks. *Journal of Economic Perspectives* 33(2).":
   "Acemoglu, D. (2024). The simple macroeconomics of AI. *Economic Policy* 40(121), 13–58.\n\n"
   "Acemoglu, D., Restrepo, P. (2019). Automation and new tasks. *Journal of Economic Perspectives* 33(2).",
 "Anthropic (2025). Labor market impacts of AI: a new measure and early evidence.":
   "Anthropic (2025). Labor market impacts of AI: a new measure and early evidence.\n\n"
   "Arntz, M., Gregory, T., Zierahn, U. (2016). The risk of automation for jobs in OECD countries. *OECD Social, Employment and Migration Working Papers* No. 189.",
 "Autor, D. (2015). Why are there still so many jobs? *Journal of Economic Perspectives* 29(3), 3–30.":
   "Autor, D. (2015). Why are there still so many jobs? *Journal of Economic Perspectives* 29(3), 3–30.\n\n"
   "Autor, D.H., Dorn, D. (2013). The growth of low-skill service jobs and the polarization of the US labor market. *American Economic Review* 103(5), 1553–1597.",
 "Brynjolfsson, E., Mitchell, T., Rock, D. (2018). What can machines learn, and what does it mean for occupations and the economy? *AEA Papers and Proceedings* 108, 43–47.":
   "Brynjolfsson, E., Li, D., Raymond, L. (2025). Generative AI at work. *Quarterly Journal of Economics* 140(2), 889–942.\n\n"
   "Brynjolfsson, E., Mitchell, T., Rock, D. (2018). What can machines learn, and what does it mean for occupations and the economy? *AEA Papers and Proceedings* 108, 43–47.\n\n"
   "Byrt, T., Bishop, J., Carlin, J.B. (1993). Bias, prevalence and kappa. *Journal of Clinical Epidemiology* 46(5), 423–429.\n\n"
   "Campbell, D.T., Fiske, D.W. (1959). Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin* 56(2), 81–105.\n\n"
   "Cazzaniga, M., et al. (2024). Gen-AI: artificial intelligence and the future of work. *IMF Staff Discussion Note* SDN/2024/001.\n\n"
   "Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement* 20(1), 37–46.",
 "Felten, E., Raj, M., Seamans, R. (2021). Occupational, industry, and geographic exposure to artificial intelligence: a novel dataset and its potential uses. *Strategic Management Journal* 42(12), 2195–2217.":
   "Felten, E., Raj, M., Seamans, R. (2021). Occupational, industry, and geographic exposure to artificial intelligence: a novel dataset and its potential uses. *Strategic Management Journal* 42(12), 2195–2217.\n\n"
   "Felten, E., Raj, M., Seamans, R. (2023). How will language modelers like ChatGPT affect occupations and industries? *arXiv* 2303.01157.",
 "Gruetzemacher, R., Paradice, D., Lee, K.B. (2020). Forecasting extreme labor displacement: A survey of AI practitioners. *Technological Forecasting and Social Change* 161, 120323.":
   "Gilardi, F., Alizadeh, M., Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *Proceedings of the National Academy of Sciences* 120(30), e2305016120.\n\n"
   "Gmyrek, P., Berg, J., Bescond, D. (2023). Generative AI and jobs: a global analysis of potential effects on job quantity and quality. *ILO Working Paper* 96.\n\n"
   "Gruetzemacher, R., Paradice, D., Lee, K.B. (2020). Forecasting extreme labor displacement: A survey of AI practitioners. *Technological Forecasting and Social Change* 161, 120323.",
 "Prikshat, V., Islam, M., Patel, P., Malik, A., Budhwar, P., Gupta, S. (2023). AI-augmented HRM: Literature review and a proposed multilevel framework for future research. *Technological Forecasting and Social Change* 193, 122645.":
   "Krippendorff, K. (2019). *Content Analysis: An Introduction to Its Methodology* (4th ed.). SAGE Publications.\n\n"
   "Landis, J.R., Koch, G.G. (1977). The measurement of observer agreement for categorical data. *Biometrics* 33(1), 159–174.\n\n"
   "Noy, S., Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science* 381(6654), 187–192.\n\n"
   "Prikshat, V., Islam, M., Patel, P., Malik, A., Budhwar, P., Gupta, S. (2023). AI-augmented HRM: Literature review and a proposed multilevel framework for future research. *Technological Forecasting and Social Change* 193, 122645.",
 "Webb, M. (2020). The impact of artificial intelligence on the labor market. Working paper, Stanford University (SSRN 3482150).":
   "Reimers, N., Gurevych, I. (2019). Sentence-BERT: sentence embeddings using Siamese BERT-networks. *Proceedings of EMNLP-IJCNLP 2019*, 3982–3992.\n\n"
   "Suri, G., Slater, L.R., Ziaee, A., Nguyen, M. (2024). Do large language models show decision heuristics similar to humans? A case study using GPT-3.5. *Journal of Experimental Psychology: General* 153(4), 1066–1075.\n\n"
   "Webb, M. (2020). The impact of artificial intelligence on the labor market. Working paper, Stanford University (SSRN 3482150).",
 "Yin, M., Vu, H., Persico, C. (2026). How (un)stable are LLM occupational exposure scores? Evidence from multi-model replication. *NBER Working Paper* 35110.":
   "Yin, M., Vu, H., Persico, C. (2026). How (un)stable are LLM occupational exposure scores? Evidence from multi-model replication. *NBER Working Paper* 35110.\n\n"
   "Zheng, L., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems* (NeurIPS).",
}
# note: Suri already present once; the Reimers block re-inserts Suri, so first remove the old standalone Suri
t = t.replace("\nSuri, G., Slater, L.R., Ziaee, A., Nguyen, M. (2024). Do large language models show decision heuristics similar to humans? A case study using GPT-3.5. *Journal of Experimental Psychology: General* 153(4), 1066–1075.\n", "\n")

miss = 0
for a, b in list(INTEXT.items()) + list(REFS.items()):
    if a in t:
        t = t.replace(a, b, 1)
    else:
        miss += 1
        print("NOT FOUND:", repr(a[:65]))
P.write_text(t, encoding="utf-8")

# quick integrity checks
import re
print("\nem dashes:", t.count(chr(8212)), "| section symbols:", t.count("§"))
newcites = ["Autor and Dorn, 2013", "Arntz et al., 2016", "Felten et al. (2023)", "Gmyrek et al., 2023",
            "Acemoglu (2024)", "Cazzaniga et al., 2024", "Noy and Zhang, 2023", "Brynjolfsson et al., 2025",
            "Gilardi et al., 2023", "Zheng et al., 2023", "Campbell and Fiske, 1959", "Cohen, 1960",
            "Krippendorff, 2019", "Landis and Koch, 1977", "Byrt et al., 1993", "Reimers and Gurevych, 2019"]
print("in-text cites present:", sum(c in t for c in newcites), "/ 16")
print("reference entries (lines starting a citation):", len(re.findall(r"(?m)^[A-Z][a-z]+,? ", t.split("## References")[1])))
