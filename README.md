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

Two-page technical sheets, printed front and back, each with a one-page executive edition:

| Topic | Technical | Executive |
|---|---|---|
| REVL, with a worked example | `sheets/revl-technical-2p.html` | (see REVL above) |
| Claude Code for beginners, with a first REVL project | `sheets/claude-code-technical.html` | `sheets/claude-code-executive.html` |
| Regex for analysts | `sheets/regex-technical.html` | `sheets/regex-executive.html` |
| The command line (bash front, PowerShell back) | `sheets/command-line-technical.html` | `sheets/command-line-executive.html` |
| AGENTS.md, explained | `sheets/agents-md-technical.html` | `sheets/agents-md-executive.html` |
| Notebooks vs. scripts for agent-assisted coding | `sheets/notebooks-vs-scripts-technical.html` | `sheets/notebooks-vs-scripts-executive.html` |

## Advanced

A third category for analysts past the basics. Sheets live in `sheets/advanced/`, render to `pdf/advanced/`, and are collected in `pdf/packages/signal-sheets-advanced.pdf`. Every topic has an executive edition too, with a duplex print and a place in the executive package.

| Topic | Technical | Executive |
|---|---|---|
| Good coding practices | `coding-practices-technical.html` | `coding-practices-executive.html` |
| Why type hints matter in Python | `type-hints-technical.html` | `type-hints-executive.html` |
| Data structures | `data-structures-technical.html` | `data-structures-executive.html` |
| Machine learning with Python | `ml-python-technical.html` | `ml-python-executive.html` |
| Feature selection | `feature-selection-technical.html` | `feature-selection-executive.html` |
| Snowflake | `snowflake-technical.html` | `snowflake-executive.html` |
| AWS services for data analysts | `aws-technical.html` | `aws-executive.html` |
| Programming languages compared | `languages-technical.html` | `languages-executive.html` |
| TypeScript | `typescript-technical.html` | `typescript-executive.html` |
| Java | `java-technical.html` | `java-executive.html` |
| Kotlin | `kotlin-technical.html` | `kotlin-executive.html` |
| Rust | `rust-technical.html` | `rust-executive.html` |
| Big-O notation | `big-o-technical.html` | `big-o-executive.html` |
| MCP (Model Context Protocol) | `mcp-technical.html` | `mcp-executive.html` |
| LangChain and LangGraph | `langchain-technical.html` | `langchain-executive.html` |
| Databases compared | `databases-technical.html` | `databases-executive.html` |
| Graph databases | `graph-databases-technical.html` | `graph-databases-executive.html` |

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
uv run python tools/check_fit.py   # flags any page whose content runs past the footer
```

`.page` clips whatever doesn't fit, so an overlong sheet still prints one page and quietly loses its last rows. `check_fit.py` measures each page in headless Chrome and prints the spare room in pixels; negative means overflow.

## Adding a sheet

1. Write `sheets/<topic>-technical.html` and `sheets/<topic>-executive.html` (or under `sheets/advanced/`), copying an existing pair. The website reads the `<title>` (`Topic — Technical edition`, plus `, two pages` for a two-pager), the kicker and the `<h1>`, so keep that shape.
2. Add the topic to `build.sh` (the technical or advanced package list and, for core sheets, the combined order), `tools/make_index.py`, `tools/make_exec_cover.py` (the executive package order and contents), and the tables above. The website orders cards by where this README first names each file.
3. Run `uv run python tools/check_fit.py` and `./build.sh`, then commit the HTML and the PDFs together and merge to `main`.
4. The website ([enki](https://github.com/EvanWAppel/enki), `/cheat-sheets`) checks this repo daily and opens a sync PR when a sheet changed. Merge that PR to publish. To skip the wait: `gh workflow run sync-cheat-sheets.yml -R EvanWAppel/enki`.

Palette: charcoal `#22252A`, electric blue `#2D6CDF` (technical accent), light slate `#EEF1F5`, coral `#FF6B5A` (executive accent). Type: Outfit for headings, Inter for body text, JetBrains Mono for code.

REVL is adapted from RECL, the loop Matt Harrison taught in *Professional Python* at PyCon US 2026.
