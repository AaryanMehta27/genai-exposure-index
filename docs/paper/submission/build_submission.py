"""
build_submission.py — assemble the TFSC submission package from manuscript_draft.md.
Applies the supervisors' pre-submission requirements:
  - anonymise (drop author line + draft note)
  - move Highlights, Declarations, Appendices OUT of the main manuscript
  - replace the section symbol § with the word "Section" (ranges handled)
  - replace em dashes (—) with commas / restructure for readability (done in a
    curated map so the result reads naturally, not comma-stuffed)
  - figures -> "-- Insert Figure N here --" placeholders + a caption list; images
    exported separately as Figure_1..6
  - Table 1 kept in place, isolated by page breaks so it cannot split
  - add an "Implications" subsection placeholder in the Discussion (Dr. Mukherjee)
  - remove the AI-in-writing declaration (AI declared for analysis only)
Outputs markdown parts under submission/parts/ ; a second script renders the docx.
"""
import re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "manuscript_draft.md"
PARTS = HERE / "parts"; PARTS.mkdir(exist_ok=True)
FIGSRC = HERE.parent / "figures"
FIGOUT = HERE / "figures"; FIGOUT.mkdir(exist_ok=True)
text = SRC.read_text(encoding="utf-8")


def section_symbol(s):
    s = re.sub(r"§\s*(\d+(?:\.\d+)?)\s*[–-]\s*§\s*(\d+(?:\.\d+)?)", r"Sections \1 and \2", s)
    s = re.sub(r"§§\s*(\d+(?:\.\d+)?)", r"Sections \1", s)
    s = re.sub(r"§\s*(\d+(?:\.\d+)?)", r"Section \1", s)
    s = s.replace("§", "Section")
    return s


# ---- em dash removal: default is comma, but a curated list restructures the
# ---- sentences where a plain comma would read poorly (semicolon / parentheses
# ---- / rephrase). Applied to the whole text; anything unmatched falls back to
# ---- the generic " — " -> ", " and "—" -> ", " rules.
CURATED = {
    "the least measurable dimension — a boundary that, we argue, coincides with the most durable frontier of human work.":
        "the least measurable dimension, which we argue coincides with the most durable frontier of human work.",
    "physical embodiment — not cognitive capability — is the dominant and most temporally stable protection":
        "physical embodiment (not cognitive capability) is the dominant and most temporally stable protection",
    "the least measurable dimension — by human, model, and cross-model agreement alike — and the most durable":
        "the least measurable dimension (by human, model, and cross-model agreement alike) and the most durable",
    "which erodes as robotics and tele-operation advance — not a durable cognitive-capability gap":
        "which erodes as robotics and tele-operation advance, rather than a durable cognitive-capability gap",
}
for a, b in CURATED.items():
    text = text.replace(a, b)
# generic fallbacks
text = text.replace(" — ", ", ")
text = text.replace("—", ", ")


# ---- split the document into blocks by level-2 headings ----------------------
def cut(src, start, end=None):
    i = src.index(start)
    j = src.index(end, i) if end else len(src)
    return src[i:j], src[:i] + src[j:]


highlights_blk, text = cut(text, "## Highlights", "## Abstract")
appendix_blk, text = cut(text, "## Appendix")           # to EOF
figures_blk, text = cut(text, "## Figures")             # now runs to end of remaining text
declarations_blk, text = cut(text, "## Declarations", "## References")

# drop the author line and the italic draft note (anonymise)
text = re.sub(r"\n\*\*Authors:\*\*[^\n]*\n", "\n", text)
text = re.sub(r"\n\*Draft for Technological Forecasting[^\n]*\n", "\n", text)
text = text.replace("*(elsarticle-num on conversion; listed here author-year for drafting.)*\n", "")

text = section_symbol(text)

# ---- figures: build a caption list, and insert placeholders at first mention -
fig_caps = re.findall(r"(\*\*Figure \d+\.\*\* [^\n]+)", figures_blk)
fig_caps = [section_symbol(c.replace(" — ", ", ").replace("—", ", ")) for c in fig_caps]
# change "Fig. N" -> "Figure N" in body, and drop stray "(Figure N; Appendix AX)" stays intact
text = re.sub(r"\bFig\.\s*(\d+)", r"Figure \1", text)
# insert "-- Insert Figure N here --" right after the paragraph that first cites it
for n in range(1, 7):
    m = re.search(r"(?m)^(.*\bFigure %d\b[^\n]*)$" % n, text)
    if m:
        text = text[:m.end()] + ("\n\n-- Insert Figure %d here --" % n) + text[m.end():]

# ---- Table 1: isolate with page breaks so it does not split -----------------
PB = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
text = text.replace("\n**Table 1. Worked examples",
                    PB + "**Table 1. Worked examples")
text = text.replace("distinguishing a task AI cannot attempt from one it can attempt imperfectly.\n",
                    "distinguishing a task AI cannot attempt from one it can attempt imperfectly." + PB)

# ---- Implications placeholder in the Discussion ------------------------------
text = text.replace(
    "## 8. Limitations",
    "### Implications\n\n*[Theoretical and practical implications: to be written by the author team (Dr. Mukherjee).]*\n\n## 8. Limitations")

# ---- append References (kept) then a Figure caption list ---------------------
manuscript = text.rstrip() + "\n\n---\n\n## Figure captions\n\n" + "\n\n".join(fig_caps) + "\n"
(PARTS / "Manuscript.md").write_text(manuscript, encoding="utf-8")

# ---- Highlights part ---------------------------------------------------------
hl = section_symbol(highlights_blk.replace(" — ", ", ").replace("—", ", ")).replace("## Highlights", "# Highlights")
(PARTS / "Highlights.md").write_text(hl, encoding="utf-8")

# ---- Appendices split into A1 / A2 / A3 --------------------------------------
appendix_blk = section_symbol(appendix_blk.replace(" — ", ", ").replace("—", ", "))
for tag, title in [("### Appendix A1", "Appendix A1"), ("### Appendix A2", "Appendix A2"), ("### Appendix A3", "Appendix A3")]:
    i = appendix_blk.index(tag)
    j = min([appendix_blk.index(t) for t in ["### Appendix A1", "### Appendix A2", "### Appendix A3"] if appendix_blk.find(t) > i] + [len(appendix_blk)])
    body = appendix_blk[i:j].replace(tag, "# " + title, 1)
    (PARTS / (title.replace(" ", "_") + ".md")).write_text(body.strip() + "\n", encoding="utf-8")

# ---- export figures as Figure_1..6 ------------------------------------------
figmap = {1: "fig1_distribution", 2: "fig2_by_sector", 3: "fig3_wage_inversion",
          4: "fig5_footprint", 5: "fig4_validation", 6: "fig6_criterion_corr"}
for n, base in figmap.items():
    for ext in ("png", "pdf"):
        s = FIGSRC / f"{base}.{ext}"
        if s.exists():
            shutil.copy(s, FIGOUT / f"Figure_{n}.{ext}")

print("built parts:", *[p.name for p in PARTS.glob("*.md")])
print("remaining em dashes in Manuscript:", manuscript.count("—"))
print("remaining § in Manuscript:", manuscript.count("§"))
print("figure placeholders:", manuscript.count("-- Insert Figure"))
print("figures exported:", len(list(FIGOUT.glob("Figure_*.png"))))
