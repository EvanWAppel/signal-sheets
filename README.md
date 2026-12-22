# Signal Sheets

Printable one-pagers for data analysts. Each topic comes in two editions:

- **Technical:** for someone who needs to start doing it today.
- **Executive:** a plain-language overview for non-technical readers.

| Topic | Technical | Executive |
|---|---|---|
| REVL (Requirements, Execute, Verify, Loop) | `sheets/revl-technical.html` | `sheets/revl-executive.html` |
| Git | `sheets/git-technical.html` | `sheets/git-executive.html` |
| Python: getting started | `sheets/python-technical.html` | `sheets/python-executive.html` |
| SQL | `sheets/sql-technical.html` | `sheets/sql-executive.html` |
| Agentic AI: terms and concepts | `sheets/agentic-technical.html` | `sheets/agentic-executive.html` |
| Agile project management | `sheets/agile-technical.html` | `sheets/agile-executive.html` |
| SDLC | `sheets/sdlc-technical.html` | `sheets/sdlc-executive.html` |

Technical-only two-pagers, printed front and back:

| Topic | Sheet |
|---|---|
| REVL, with a worked example | `sheets/revl-technical-2p.html` |
| Claude Code for beginners, with a first REVL project | `sheets/claude-code-technical.html` |
| Regex for analysts | `sheets/regex-technical.html` |
| The command line (bash front, PowerShell back) | `sheets/command-line-technical.html` |
| AGENTS.md, explained | `sheets/agents-md-technical.html` |
| Notebooks vs. scripts for agent-assisted coding | `sheets/notebooks-vs-scripts-technical.html` |

## Advanced

A third category for analysts past the basics. Sheets live in `sheets/advanced/`, render to `pdf/advanced/`, and are collected in `pdf/packages/signal-sheets-advanced.pdf`. Topics marked with an executive edition also get a duplex print and a place in the executive package.

| Topic | Technical | Executive |
|---|---|---|
| Good coding practices | `coding-practices-technical.html` | `coding-practices-executive.html` |
| Why type hints matter in Python | `type-hints-technical.html` | |
| Data structures | `data-structures-technical.html` | |
| Machine learning with Python | `ml-python-technical.html` | `ml-python-executive.html` |
| Feature selection | `feature-selection-technical.html` | |
| Snowflake | `snowflake-technical.html` | `snowflake-executive.html` |
| AWS services for data analysts | `aws-technical.html` | `aws-executive.html` |
| Programming languages compared | `languages-technical.html` | `languages-executive.html` |
| TypeScript | `typescript-technical.html` | |
| Java | `java-technical.html` | |
| Kotlin | `kotlin-technical.html` | |
| Rust | `rust-technical.html` | |
| Big-O notation | `big-o-technical.html` | |
| MCP (Model Context Protocol) | `mcp-technical.html` | |
| LangChain and LangGraph | `langchain-technical.html` | |
| Databases compared | `databases-technical.html` | |
| Graph databases | `graph-databases-technical.html` | |

## Index

`sheets/signal-sheets-index.html` lists every sheet and edition. `tools/make_index.py` rebuilds it from each sheet's headline on every build, and it is the first page of `pdf/signal-sheets-all.pdf`.

## Layout

- `sheets/`: one HTML file per sheet, sized for US Letter, sharing `sheet.css`.
- `pdf/`: rendered PDFs, ready to print. `pdf/duplex/` pairs each technical sheet with its executive back; `pdf/signal-sheets-all.pdf` has every sheet.
- `pdf/packages/`: a technical package, an executive package and an advanced package, each with a cover and contents. Both are ordered like an inverted pyramid: AI first, then how work moves through a team, then the tools.
- `sources/`: source material the sheets draw on, with company-specific details removed.
- `brand/`: logo drafts.

## Build

```bash
./build.sh   # renders every sheet to pdf/ with headless Chrome, then builds the duplex and combined PDFs (needs pypdf)
```

Palette: charcoal `#22252A`, electric blue `#2D6CDF` (technical accent), light slate `#EEF1F5`, coral `#FF6B5A` (executive accent). Type: Outfit for headings, Inter for body text, JetBrains Mono for code.

REVL is adapted from RECL, the loop Matt Harrison taught in *Professional Python* at PyCon US 2026.
