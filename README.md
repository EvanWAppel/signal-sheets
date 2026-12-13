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

## Layout

- `sheets/`: one HTML file per sheet, sized for US Letter, sharing `sheet.css`.
- `pdf/`: rendered PDFs, ready to print.
- `sources/`: source material the sheets draw on, with company-specific details removed.
- `brand/`: logo drafts.

## Build

```bash
./build.sh   # renders every sheet in sheets/ to pdf/ with headless Chrome
```

Palette: charcoal `#22252A`, electric blue `#2D6CDF` (technical accent), light slate `#EEF1F5`, coral `#FF6B5A` (executive accent). Type: Outfit for headings, Inter for body text, JetBrains Mono for code.

REVL is adapted from RECL, the loop Matt Harrison taught in *Professional Python* at PyCon US 2026.
