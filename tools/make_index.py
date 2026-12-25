# Builds sheets/signal-sheets-index.html from the sheets' own <h1> titles.
import re, html
from pathlib import Path
S=Path(__file__).resolve().parent.parent / 'sheets'
def title(f):
    t=re.search(r'<h1[^>]*>(.*?)</h1>',(S/f).read_text(),re.S).group(1)
    return html.unescape(re.sub(r'<[^>]+>','',t.replace('<br>',' '))).strip()
core=[("Agentic AI","agentic"),("REVL","revl"),("Agile","agile"),("SDLC","sdlc"),("Git","git"),("Python: getting started","python"),("SQL","sql")]
# Two-pagers: (label, technical sheet, executive sheet or None). REVL's executive is in core.
two=[("REVL, worked example","revl-technical-2p",None),("Claude Code, first steps","claude-code-technical","claude-code-executive"),("AGENTS.md","agents-md-technical","agents-md-executive"),("Notebooks vs. scripts","notebooks-vs-scripts-technical","notebooks-vs-scripts-executive"),("Command line","command-line-technical","command-line-executive"),("Regex","regex-technical","regex-executive")]
adv=[("Good coding practices","coding-practices"),("Type hints","type-hints"),("Data structures","data-structures"),("Big-O notation","big-o"),
("Machine learning","ml-python"),("Feature selection","feature-selection"),("MCP","mcp"),("LangChain","langchain"),
("Databases compared","databases"),("Snowflake","snowflake"),("AWS for analysts","aws"),("Graph databases","graph-databases"),
("Languages compared","languages"),("TypeScript","typescript"),("Java","java"),("Kotlin","kotlin"),("Rust","rust")]
rows=[]
def row(topic,tech,execv,pages):
    e=f'{html.escape(execv)}' if execv else '<span class="note">—</span>'
    rows.append(f'<tr><td><b>{html.escape(topic)}</b></td><td>{html.escape(tech)}</td><td>{e}</td><td style="text-align:center">{pages}</td></tr>')
rows.append('<tr><th colspan="4">Core · technical and executive editions</th></tr>')
for t,k in core: row(t,title(f'{k}-technical.html'),title(f'{k}-executive.html'),1)
rows.append('<tr><th colspan="4">Two-page technical sheets · print front and back</th></tr>')
for t,k,e in two: row(t,title(f'{k}.html'),title(f'{e}.html') if e else '',2)
rows.append('<tr><th colspan="4">Advanced</th></tr>')
for t,k in adv:
    ex=S/'advanced'/f'{k}-executive.html'
    row(t,title(f'advanced/{k}-technical.html'),title(f'advanced/{k}-executive.html') if ex.exists() else '',1)
n_t=len(core)+len(two)+len(adv); n_e=len(core)+sum(e is not None for _,_,e in two)+sum((S/'advanced'/f'{k}-executive.html').exists() for _,k in adv)
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Signal Sheets — Index</title><link rel="stylesheet" href="sheet.css">
<style>.idx td,.idx th{{padding:1.5px 5px;line-height:1.25}}.idx{{font-size:7.9pt}}.idx td:first-child{{white-space:nowrap}}</style></head>
<body><div class="page">
<header class="slim">
<div class="kicker"><b>Index</b><span>Signal Sheets · Every sheet, every edition</span></div>
<h1>Signal Sheets: <em>the index</em></h1>
<img class="badge" src="../brand/revl-badge-draft.svg" alt="REVL badge">
</header>
<main>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px" class="figs">
<div class="fig"><b>{n_t} topics</b>Each with a technical edition</div>
<div class="fig"><b>{n_e} executive editions</b>Plain language, on the back</div>
<div class="fig"><b>3 packages</b>Technical, executive, advanced</div>
<div class="fig"><b>US Letter</b>Print double-sided</div></div>
<table class="idx"><tr><th style="width:18%">Topic</th><th style="width:38%">Technical edition</th><th>Executive edition</th><th style="width:6%;text-align:center">Pages</th></tr>
{"".join(rows)}</table>
<div class="panel" style="font-size:8.4pt"><b>Where to find them:</b> single sheets in <code>pdf/</code> and <code>pdf/advanced/</code>, technical-plus-executive pairs in <code>pdf/duplex/</code>, the three packages in <code>pdf/packages/</code>, and everything in <code>pdf/signal-sheets-all.pdf</code>.</div>
</main>
<footer><span>Titles are each sheet's headline. Sheets are listed in package order.</span><span>Signal Sheets · Evan W. Appel · v0.1</span></footer>
</div></body></html>
'''
(S/'signal-sheets-index.html').write_text(page)
