"""Assemble the single-file working master (../manuscript_draft.md) from the
verified submission parts. The split parts in parts/ are authoritative; the
master is a convenience mirror. Run this after editing any part so the two
stay in sync. (Do NOT hand-edit manuscript_draft.md.)"""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
base = HERE / "parts"
M = (base/"Manuscript.md").read_text(encoding="utf-8")
T = (base/"Title_Page.md").read_text(encoding="utf-8")
A1 = (base/"Appendix_A1.md").read_text(encoding="utf-8")
A2 = (base/"Appendix_A2.md").read_text(encoding="utf-8")
A3 = (base/"Appendix_A3.md").read_text(encoding="utf-8")

def clean(s):
    lines = s.strip().split("\n")
    while lines and lines[0].strip() in ("", "---"): lines.pop(0)
    while lines and lines[-1].strip() in ("", "---"): lines.pop()
    return "\n".join(lines).strip()

title    = M.split("\n", 1)[0].strip()
abstract = clean("## Abstract" + M.split("## Abstract", 1)[1].split("## 1.", 1)[0])
body     = "## 1." + M.split("## 1.", 1)[1].split("## References", 1)[0]
body     = clean(re.sub(r"```\{=openxml\}.*?```", "", body, flags=re.S))
refs     = clean("## References" + M.split("## References", 1)[1].split("## Figure captions", 1)[0])
figcaps  = clean("## Figure captions" + M.split("## Figure captions", 1)[1])
highlights   = clean("## Highlights" + T.split("## Highlights", 1)[1].split("## Author details", 1)[0])
authors      = clean("## Author details" + T.split("## Author details", 1)[1].split("## Declarations", 1)[0])
declarations = clean("## Declarations" + T.split("## Declarations", 1)[1])

note = ("*Working master (single file), assembled by build_master.py from the verified parts in "
        "`submission/parts/`. Mirrors the sent version exactly (no em dashes; \"Section\" spelled out; "
        "source-verified references). Edit the parts, not this file.*")

master = "\n\n".join([title, note, authors, abstract, highlights, body, refs, declarations,
                      clean(A1), clean(A2), clean(A3), figcaps]) + "\n"
master = re.sub(r"\n{3,}", "\n\n", master)
(HERE.parent / "manuscript_draft.md").write_text(master, encoding="utf-8")
print("master rebuilt:", (HERE.parent / "manuscript_draft.md"),
      "| em dashes:", master.count("—"), "| section symbols:", master.count("§"))
