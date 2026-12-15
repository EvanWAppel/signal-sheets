#!/usr/bin/env bash
# Render every sheet in sheets/ to pdf/ with headless Chrome, then assemble
# duplex sets (technical front, executive back) and one combined PDF.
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
from pypdf import PdfWriter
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
PY
