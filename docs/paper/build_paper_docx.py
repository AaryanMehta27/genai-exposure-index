"""
build_paper_docx.py
===================
Assemble the full paper Word document for the supervisors:
  page 1 = submission-readiness checklist (_checklist.md)
  page break
  the paper (manuscript_draft.md, with figures embedded from figures/)

Run from this directory (docs/paper/) so the figure paths resolve:
    python build_paper_docx.py
Requires pypandoc with a bundled pandoc:  pip install pypandoc_binary
Output: GenAI_Exposure_Index_Paper.docx
"""
import pypandoc
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE_BREAK = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'

checklist = (HERE / "_checklist.md").read_text(encoding="utf-8")
manuscript = (HERE / "manuscript_draft.md").read_text(encoding="utf-8")
combined = HERE / "_combined.md"
combined.write_text(checklist + PAGE_BREAK + manuscript, encoding="utf-8")

pypandoc.convert_file(str(combined), "docx",
                      outputfile=str(HERE / "GenAI_Exposure_Index_Paper.docx"),
                      extra_args=["--resource-path=.", "--standalone"])
combined.unlink(missing_ok=True)
print("Wrote GenAI_Exposure_Index_Paper.docx")
