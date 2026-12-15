#!/usr/bin/env bash
# Render every sheet in sheets/ to pdf/ with headless Chrome, then assemble
# duplex sets (technical front, executive back), one combined PDF and the
# technical and executive reader packages.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p pdf/duplex
for f in sheets/*.html; do
  n=$(basename "$f" .html)
  google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
    --virtual-time-budget=8000 --print-to-pdf="pdf/$n.pdf" "file://$PWD/$f" 2>/dev/null
done
# Needs pypdf: `uv run --with pypdf ./build.sh` or `pip install pypdf`.
python3 - <<'PY'
from pathlib import Path
from pypdf import PdfReader, PdfWriter
pdf = Path("pdf")
def merge(parts, out):
    w = PdfWriter()
    for p in parts:
        w.append(str(p))
    w.write(str(out))
# Duplex: technical one-pager on the front, executive on the back.
for tech in sorted(pdf.glob("*-technical.pdf")):
    topic = tech.name.removesuffix("-technical.pdf")
    execv = pdf / f"{topic}-executive.pdf"
    if execv.exists():
        merge([tech, execv], pdf / "duplex" / f"{topic}-duplex.pdf")
# Everything, in reading order.
order = ["revl", "git", "python", "sql", "agentic", "agile", "sdlc"]
parts = [pdf / f"{t}-{e}.pdf" for t in order for e in ("technical", "executive")]
parts += [pdf / f"{t}-technical.pdf" for t in ("regex", "command-line", "agents-md", "notebooks-vs-scripts")]
merge([p for p in parts if p.exists()], pdf / "signal-sheets-all.pdf")

# Reader packages, ordered like an inverted pyramid: AI first, then how the
# work moves through a team, then the tools. A blank page is added where
# needed so every two-page sheet starts on the front of a leaf.
def package(names, out):
    w = PdfWriter()
    for n in names:
        part = pdf / f"{n}.pdf"
        pages = len(PdfReader(str(part)).pages)
        if pages == 2 and len(w.pages) % 2 == 1:
            w.add_blank_page(width=612, height=792)
        w.append(str(part))
    (pdf / "packages").mkdir(exist_ok=True)
    w.write(str(pdf / "packages" / out))
package(["package-technical-cover", "agentic-technical", "revl-technical-2p",
         "agents-md-technical", "notebooks-vs-scripts-technical", "agile-technical",
         "sdlc-technical", "git-technical", "python-technical", "sql-technical",
         "command-line-technical", "regex-technical"], "signal-sheets-technical.pdf")
package(["package-executive-cover", "agentic-executive", "revl-executive",
         "agile-executive", "sdlc-executive", "git-executive", "python-executive",
         "sql-executive"], "signal-sheets-executive.pdf")
PY
