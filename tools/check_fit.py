# Checks that every page of a sheet fits: .page clips overflow, so a sheet that
# runs long still prints one page and silently loses its bottom rows.
#
#   uv run python tools/check_fit.py                      # every sheet
#   uv run python tools/check_fit.py sheets/advanced/mcp-executive.html
#
# Prints each page's spare room in pixels (96 per inch). Negative means content
# runs past the footer; content past the right edge is flagged too. Exits 1 if any
# page overflows.
import json, logging, os, re, shutil, subprocess, sys, uuid
from pathlib import Path

log = logging.getLogger("check_fit")
ROOT = Path(__file__).resolve().parent.parent
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PROBE = """<script>
window.addEventListener('load', () => document.fonts.ready.then(() => {
  const out = [...document.querySelectorAll('.page')].map((p, i) => {
    const m = p.querySelector('main');
    if (!m) return {page: i + 1, spare: null};
    const bottom = m.getBoundingClientRect().bottom;
    let low = m.getBoundingClientRect().top;
    for (const el of m.querySelectorAll('*')) low = Math.max(low, el.getBoundingClientRect().bottom);
    // main is a flex item: long content grows it and pushes the footer past the
    // clipped page edge, so measure that first.
    const f = p.querySelector('footer');
    const past = f ? f.getBoundingClientRect().bottom - p.getBoundingClientRect().bottom : 0;
    // .page clips the right edge too: a nowrap cell or wide table can run off it.
    let right = 0;
    for (const el of p.querySelectorAll('main *, footer *')) right = Math.max(right, el.getBoundingClientRect().right);
    const wide = right - p.getBoundingClientRect().right;
    return {page: i + 1, spare: Math.round(past > 0.5 ? -past : bottom - low), wide: Math.round(wide)};
  });
  const pre = document.createElement('pre'); pre.id = 'fit-result';
  pre.textContent = JSON.stringify(out); document.body.appendChild(pre);
}));
</script>"""


def measure(sheet: Path) -> list[dict]:
    # The probe copy sits beside the sheet so its relative CSS and image paths resolve.
    probe = sheet.with_name(f".fit-{uuid.uuid4().hex[:8]}-{sheet.name}")
    probe.write_text(sheet.read_text().replace("</body>", PROBE + "</body>"))
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--virtual-time-budget=8000",
           "--window-size=816,1056", "--dump-dom", probe.as_uri()]
    try:
        # Headless Chrome on macOS crashes now and then; retry like build.sh does.
        for attempt in range(1, 4):
            run = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if run.returncode == 0:
                break
            log.warning("%s: Chrome exited %d (try %d)", sheet.name, run.returncode, attempt)
        run.check_returncode()
        dom = run.stdout
    finally:
        probe.unlink()
    m = re.search(r'<pre id="fit-result">(.*?)</pre>', dom, re.S)
    if not m:
        raise RuntimeError(f"{sheet}: probe produced no result (fonts never loaded?)")
    return json.loads(m.group(1))


def main(args: list[str]) -> int:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    sheets = [Path(a).resolve() for a in args] or sorted(
        p for p in (ROOT / "sheets").rglob("*.html") if not p.name.startswith(".fit-"))
    bad = 0
    for s in sheets:
        for r in measure(s):
            if r["spare"] is None:
                continue
            over = r["spare"] < 0 or r["wide"] > 0
            flag = "OVERFLOW" if over else "ok"
            bad += over
            note = f"  ({r['wide']}px past the right edge)" if r["wide"] > 0 else ""
            log.info("%-9s %5spx  %s p%d%s", flag, r["spare"], s.relative_to(ROOT), r["page"], note)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
