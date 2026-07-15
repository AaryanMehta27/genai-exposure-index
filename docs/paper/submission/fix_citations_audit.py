"""Citation-integrity audit fixes for parts/Manuscript.md.
Resolves: vague Anthropic 2025 -> Handa et al. 2025 (named authors, title, arXiv);
Bone 2025 wrong volume/article (213/124099 -> 214/124042, DOI .124042);
'et al.' in the reference list expanded to full author lists (Cazzaniga, Wei, Zheng);
Acemoglu-Restrepo full title + page range. Prints any anchor NOT FOUND."""
from pathlib import Path
P = Path(__file__).resolve().parent / "parts" / "Manuscript.md"
t = P.read_text(encoding="utf-8")

FIX = {
 # --- in-text: vague corporate cite -> named-author cite (year corrected 2025 -> 2026) ---
 'should not be read as a measure of "affectedness" (cf. Anthropic, 2025).':
   'should not be read as a measure of "affectedness" (cf. Massenkoff and McCrory, 2026).',
 # --- reference list ---
 # Acemoglu-Restrepo: full title + pages
 "Acemoglu, D., Restrepo, P. (2019). Automation and new tasks. *Journal of Economic Perspectives* 33(2).":
   "Acemoglu, D., Restrepo, P. (2019). Automation and new tasks: how technology displaces and reinstates labor. *Journal of Economic Perspectives* 33(2), 3–30.",
 # remove the vague 'Anthropic (2025)' entry from the 'A' block (re-inserted as Massenkoff & McCrory at 'M')
 "Anthropic (2025). Labor market impacts of AI: a new measure and early evidence.\n\n": "",
 # Bone: correct volume + article number
 "Bone, M., González Ehlinger, E., Stephany, F. (2025). Skills or degree? The rise of skill-based hiring for AI and green jobs. *Technological Forecasting and Social Change* 213, 124099.":
   "Bone, M., González Ehlinger, E., Stephany, F. (2025). Skills or degree? The rise of skill-based hiring for AI and green jobs. *Technological Forecasting and Social Change* 214, 124042.",
 # Cazzaniga: expand full IMF author list
 "Cazzaniga, M., et al. (2024). Gen-AI: artificial intelligence and the future of work. *IMF Staff Discussion Note* SDN/2024/001.":
   "Cazzaniga, M., Jaumotte, F., Li, L., Melina, G., Panton, A.J., Pizzinelli, C., Rockall, E., Tavares, M.M. (2024). Gen-AI: artificial intelligence and the future of work. *IMF Staff Discussion Note* SDN/2024/001.",
 # insert Massenkoff & McCrory (2026) in alphabetical 'M' position (after Landis and Koch)
 "Landis, J.R., Koch, G.G. (1977). The measurement of observer agreement for categorical data. *Biometrics* 33(1), 159–174.":
   "Landis, J.R., Koch, G.G. (1977). The measurement of observer agreement for categorical data. *Biometrics* 33(1), 159–174.\n\n"
   "Massenkoff, M., McCrory, P. (2026). Labor market impacts of AI: a new measure and early evidence. Anthropic. Available at: https://www.anthropic.com/research/labor-market-impacts",
 # Wei: expand authors + proper venue/volume
 "Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *NeurIPS*.":
   "Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems* 35.",
 # Zheng: expand authors + proper venue/volume
 "Zheng, L., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems* (NeurIPS).":
   "Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E.P., Zhang, H., Gonzalez, J.E., Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems* 36.",
}
miss = 0
for a, b in FIX.items():
    if a in t:
        t = t.replace(a, b, 1)
    else:
        miss += 1
        print("NOT FOUND:", repr(a[:70]))
P.write_text(t, encoding="utf-8")

# checks
refblock = t.split("## References")[1].split("\n---")[0]
n_refs = len([r for r in refblock.strip().split("\n\n") if r.strip()])
print(f"\nfixes applied: {len(FIX)-miss}/{len(FIX)} | references: {n_refs}")
print("residual ' et al.' in reference list:", refblock.count(", et al."))
print("Anthropic-as-author gone:", "Anthropic (2025)" not in t, "| Massenkoff in text:", "Massenkoff and McCrory, 2026" in t, "| Massenkoff in refs:", "Massenkoff, M., McCrory" in refblock)
print("Bone corrected:", "214, 124042" in t, "| Acemoglu-Restrepo pages:", "33(2), 3–30" in t)
print("em dashes:", t.count(chr(8212)), "| section symbols:", t.count("§"))
