#!/usr/bin/env bash
# Render every sheet in sheets/ to pdf/ with headless Chrome, then assemble
# duplex sets (technical front, executive back), one combined PDF and the
# technical and executive reader packages.
set -euo pipefail
python3 "$(dirname "$0")/tools/make_index.py"         # regenerate the index sheet
python3 "$(dirname "$0")/tools/make_exec_cover.py"    # and the executive package cover
cd "$(dirname "$0")"; mkdir -p pdf/duplex pdf/advanced
# Chrome: $CHROME, else google-chrome on PATH, else the macOS app.
CHROME="${CHROME:-$(command -v google-chrome || echo "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")}"
render() {  # render <html> <pdf>; headless Chrome on macOS crashes now and then, so retry
  for try in 1 2 3; do
    "$CHROME" --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
      --virtual-time-budget=8000 --print-to-pdf="$2" "file://$PWD/$1" 2>/dev/null && return
    echo "render $1 failed (try $try)" >&2
  done
  return 1
}
for f in sheets/*.html; do render "$f" "pdf/$(basename "$f" .html).pdf"; done
# The advanced category lives in its own folders.
for f in sheets/advanced/*.html; do render "$f" "pdf/advanced/$(basename "$f" .html).pdf"; done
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
adv = pdf / "advanced"
for folder in (pdf, adv):
    for tech in sorted(folder.glob("*-technical.pdf")):
        topic = tech.name.removesuffix("-technical.pdf")
        execv = folder / f"{topic}-executive.pdf"
        if execv.exists():
            merge([tech, execv], pdf / "duplex" / f"{topic}-duplex.pdf")
# Everything, in reading order.
order = ["revl", "git", "python", "sql", "agentic", "agile", "sdlc"]
parts = [pdf / f"{t}-{e}.pdf" for t in order for e in ("technical", "executive")]
parts += [pdf / "revl-technical-2p.pdf"]
parts += [pdf / f"{t}-{e}.pdf" for t in ("claude-code", "regex", "command-line", "agents-md", "notebooks-vs-scripts")
          for e in ("technical", "executive")]

# Reader packages, ordered like an inverted pyramid: AI first, then how the
# work moves through a team, then the tools. A blank page is added where
# needed so every two-page sheet starts on the front of a leaf.
def package(names, out):
    w = PdfWriter()
    for n in names:
        part = pdf / f"{n}.pdf"
        if not part.exists():
            part = adv / f"{n}.pdf"
        pages = len(PdfReader(str(part)).pages)
        if pages == 2 and len(w.pages) % 2 == 1:
            w.add_blank_page(width=612, height=792)
        w.append(str(part))
    (pdf / "packages").mkdir(exist_ok=True)
    w.write(str(pdf / "packages" / out))
package(["package-technical-cover", "agentic-technical", "revl-technical-2p",
         "claude-code-technical", "agents-md-technical", "notebooks-vs-scripts-technical", "agile-technical",
         "sdlc-technical", "git-technical", "python-technical", "sql-technical",
         "command-line-technical", "regex-technical"], "signal-sheets-technical.pdf")
# Advanced: craft, machine learning, AI engineering, data platforms, other languages.
ADV = ["coding-practices", "type-hints", "data-structures", "big-o",
       "ml-python", "feature-selection", "mcp", "langchain",
       "databases", "snowflake", "aws", "graph-databases",
       "languages", "typescript", "java", "kotlin", "rust"]
package(["package-advanced-cover"] + [f"{t}-technical" for t in ADV],
        "signal-sheets-advanced.pdf")
# Executive: the order lives in tools/make_exec_cover.py, so the cover's
# page numbers always match.
import sys; sys.path.insert(0, "tools")
from make_exec_cover import order as exec_order
package(["package-executive-cover"] + exec_order(), "signal-sheets-executive.pdf")
n = len(PdfReader(str(pdf / "packages" / "signal-sheets-executive.pdf")).pages)
assert n == 1 + len(exec_order()), f"executive package is {n} pages; the cover numbers one page per sheet"
# The combined PDF gets the advanced sheets too.
extra = [adv / f"{t}-{e}.pdf" for t in ADV for e in ("technical", "executive")]
# The index goes first. It's built from every sheet's headline.
merge([pdf / "signal-sheets-index.pdf"] + [p for p in parts if p.exists()]
      + [p for p in extra if p.exists()],
      pdf / "signal-sheets-all.pdf")
PY
