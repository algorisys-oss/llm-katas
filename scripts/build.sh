#!/usr/bin/env bash
# Regenerate every artifact from content/ (the canonical per-kata source):
#   • app/katas.json          (kata app content)
#   • build/tutorial.md       (assembled single Markdown)
#   • docs/ai-ml-using-socratic-teaching.pdf
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
mkdir -p build docs

# Render any new/changed ```yappy diagrams to app/diagrams/*.svg — but only if a
# yappy server is reachable. SVGs are named per chapter and committed, so a normal
# build doesn't need yappy; this just refreshes them after authoring.
YAPPY_URL="${YAPPY_URL:-http://localhost:5173}"
if curl -s -o /dev/null --max-time 2 "$YAPPY_URL" 2>/dev/null; then
  echo "• diagrams (yappy up at $YAPPY_URL)"
  node scripts/render_diagrams.mjs || echo "  (diagram render skipped/failed — using committed SVGs)"
else
  echo "• diagrams: yappy not running — using committed app/diagrams/*.svg"
fi

echo "• app/katas.json"
python3 scripts/extract_katas.py content app/katas.json

echo "• build/tutorial.md (assembled)"
python3 scripts/assemble.py content build/tutorial.md

CHROME="$(command -v google-chrome-stable || command -v google-chrome || command -v chromium || command -v chromium-browser || true)"
if [[ -z "$CHROME" ]]; then
  echo "! Chrome not found — skipping PDF. (katas.json + tutorial.md are up to date.)"
  exit 0
fi

echo "• PDF (via $CHROME)"
python3 scripts/build_pdf.py build/tutorial.md build/tutorial.html
"$CHROME" --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=45000 --run-all-compositor-stages-before-draw \
  --print-to-pdf="docs/ai-ml-using-socratic-teaching.pdf" "file://$ROOT/build/tutorial.html" 2>/dev/null

echo "• wrote docs/ai-ml-using-socratic-teaching.pdf"
