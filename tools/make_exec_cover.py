# Builds sheets/package-executive-cover.html: the executive package's cover and
# contents. Entries are each sheet's topic (from its <title>, before " — ") and a
# one-line description; page numbers follow the order
# below, which must match the executive package list in build.sh.
import re, html
from pathlib import Path
S=Path(__file__).resolve().parent.parent / 'sheets'
def title(f):
    t=re.search(r'<title>(.*?) — ',(S/f).read_text()).group(1)
    return html.escape(html.unescape(t))
# (group, [(sheet, one-line description)])
GROUPS=[("Working with AI",[
  ("agentic-executive.html","What changed, where the value and risk are"),
  ("revl-executive.html","A method for using AI responsibly"),
  ("claude-code-executive.html","A coding agent, and the guardrails it needs"),
  ("agents-md-executive.html","The standing brief every agent reads"),
  ("notebooks-vs-scripts-executive.html","Where agent-written work should live")]),
 ("How the work gets done",[
  ("agile-executive.html","What you'll see, and your role in it"),
  ("sdlc-executive.html","The seven phases, and why they pay off")]),
 ("The toolkit",[
  ("git-executive.html","Git, and what to require of it"),
  ("python-executive.html","What it changes for an analytics team"),
  ("sql-executive.html","SQL, and why live queries beat extracts"),
  ("command-line-executive.html","Why analysts type commands"),
  ("regex-executive.html","Pattern matching for messy text")]),
 ("Advanced",[
  ("advanced/coding-practices-executive.html","Practices and delivery measures"),
  ("advanced/type-hints-executive.html","Labels that catch mistakes early"),
  ("advanced/data-structures-executive.html","Why the right container saves hours"),
  ("advanced/big-o-executive.html","How work grows with the data"),
  ("advanced/ml-python-executive.html","Five questions for any model"),
  ("advanced/feature-selection-executive.html","Choosing what a model learns from"),
  ("advanced/mcp-executive.html","Connecting AI to your systems, safely"),
  ("advanced/langchain-executive.html","Frameworks for building AI apps"),
  ("advanced/databases-executive.html","Matching the database to the job"),
  ("advanced/snowflake-executive.html","Cost controls and governance"),
  ("advanced/aws-executive.html","Services, costs and shared responsibility"),
  ("advanced/graph-databases-executive.html","When the connections are the data"),
  ("advanced/languages-executive.html","What each language is for"),
  ("advanced/typescript-executive.html","Typed JavaScript for web apps"),
  ("advanced/java-executive.html","The enterprise workhorse"),
  ("advanced/kotlin-executive.html","Modern Java, adopted gradually"),
  ("advanced/rust-executive.html","Speed and safety, at a cost")])]
def order():
    """Sheet names in package order, without .html or folder: what build.sh packages."""
    return [Path(f).stem for _,items in GROUPS for f,_ in items]
def build():
    page=2; out=[]
    for i,(g,items) in enumerate(GROUPS,1):
        cells=[]
        cols=' style="grid-template-columns:repeat(3,minmax(0,1fr))"' if len(items)>2 else ''
        for f,desc in items:
            cells.append(f'<div class="toc-i"><span class="toc-n"><small>p.</small>{page}</span><div><b>{title(f)}</b><span>{desc}</span></div></div>')
            page+=1
        out.append(f'<div class="toc-g"><h2><span class="n">{i}</span>{g}</h2><div class="toc2"{cols}>{"".join(cells)}</div></div>')
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Signal Sheets — Executive package</title><link rel="stylesheet" href="sheet.css"><style>.toc-i{{padding:2px 0;grid-template-columns:34px minmax(0,1fr)}}.toc-i b{{font-size:9.4pt;line-height:1.15}}.toc-i span{{font-size:8pt;line-height:1.25}}.toc-i .toc-n{{font-size:12pt}}.toc-g h2{{font-size:12pt;margin-bottom:2px}}</style></head>
<body class="exec"><div class="page">
<header style="padding:.34in .5in .24in">
<div class="kicker"><b>Executive</b><span>Signal Sheets · The executive package</span></div>
<h1 style="font-size:30pt;max-width:none">Signal Sheets<br><em>for executive readers</em></h1>
<p class="dek" style="font-size:11pt;max-width:6.4in">Plain-language one-pagers for the people who fund, prioritize and answer for analytics work. No code required.</p>
<img class="badge" src="../brand/revl-badge-draft.svg" alt="REVL badge">
</header>
<main style="gap:.08in;padding-top:.16in">
<div class="panel" style="display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:center;padding:8px 12px"><h2 style="margin:0">How it's<br>ordered</h2><p>Like a newspaper story, the most important comes first: AI, then how work moves through a team, the tools that make it reliable, and advanced topics. Stop when you have what you need.</p></div>
{"".join(out)}
</main>
<footer><span>Printable on US Letter, single- or double-sided.</span><span>Signal Sheets · Evan W. Appel · v0.1</span></footer>
</div></body></html>
'''
if __name__=='__main__':
    (S/'package-executive-cover.html').write_text(build())
