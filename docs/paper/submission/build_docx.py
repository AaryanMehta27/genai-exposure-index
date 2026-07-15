"""Render the submission parts to .docx. References are forced one-per-paragraph
with a hanging indent (TFSC requirement). Figures are NOT embedded in the
manuscript (separate image files + in-text placeholders + a caption list)."""
import re
from pathlib import Path
import pypandoc

HERE = Path(__file__).resolve().parent
PARTS = HERE / "parts"

# --- 1. make each reference its own paragraph (blank line between) -----------
mp = PARTS / "Manuscript.md"
t = mp.read_text(encoding="utf-8")
m = re.search(r"(## References\n)(.*?)(\n---\n)", t, re.S)
if m and "\n\n" not in m.group(2).strip():
    refs = [l for l in m.group(2).strip("\n").split("\n") if l.strip()]
    t = t[:m.start(2)] + "\n" + "\n\n".join(refs) + "\n" + t[m.end(2):]
    mp.write_text(t, encoding="utf-8")
    print(f"separated {len(refs)} references into paragraphs")

# --- 2. pandoc -> docx for every part ---------------------------------------
for name in ["Manuscript", "Title_Page", "Highlights", "Appendix_A1", "Appendix_A2", "Appendix_A3", "Cover_Letter", "Supplementary_Materials"]:
    pypandoc.convert_file(str(PARTS / f"{name}.md"), "docx",
                          outputfile=str(HERE / f"{name}.docx"),
                          extra_args=["--standalone"])
print("rendered:", *[f"{n}.docx" for n in ["Manuscript", "Title_Page", "Highlights", "Appendix_A1", "Appendix_A2", "Appendix_A3", "Cover_Letter", "Supplementary_Materials"]])

# --- 3. hanging indent on the Manuscript reference paragraphs -----------------
try:
    from docx import Document
    from docx.shared import Pt
except ImportError:
    import subprocess, sys
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "python-docx"], check=True)
    from docx import Document
    from docx.shared import Pt

doc = Document(str(HERE / "Manuscript.docx"))
in_refs = False
n = 0
for p in doc.paragraphs:
    st = p.style.name
    if st.startswith("Heading") and p.text.strip() == "References":
        in_refs = True
        continue
    if in_refs and st.startswith("Heading"):
        in_refs = False
    if in_refs and p.text.strip():
        pf = p.paragraph_format
        pf.left_indent = Pt(18)
        pf.first_line_indent = Pt(-18)
        n += 1
doc.save(str(HERE / "Manuscript.docx"))
print(f"applied hanging indent to {n} reference paragraphs")
