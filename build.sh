#!/usr/bin/env bash
# Render every sheet in sheets/ to pdf/ with headless Chrome.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p pdf
for f in sheets/*.html; do
  n=$(basename "$f" .html)
  google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
    --virtual-time-budget=8000 --print-to-pdf="pdf/$n.pdf" "file://$PWD/$f" 2>/dev/null
done
