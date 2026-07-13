#!/usr/bin/env bash
# Start the AI/ML kata platform locally.
#
#   ./dev.sh            # serve on http://localhost:8000
#   ./dev.sh 8145       # serve on a custom port
#   PORT=9000 ./dev.sh  # or via env var
#
# The app is 100% static — this just serves app/ over HTTP so fetch() and
# Pyodide work (they don't from file://).

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$ROOT/app"
PORT="${1:-${PORT:-8000}}"

if [[ ! -f "$APP_DIR/index.html" ]]; then
  echo "error: $APP_DIR/index.html not found." >&2
  exit 1
fi

# Regenerate kata content if any per-kata file in content/ is newer than katas.json.
CONTENT="$ROOT/content"
JSON="$APP_DIR/katas.json"
if [[ -d "$CONTENT" ]]; then
  if [[ ! -f "$JSON" ]] || [[ -n "$(find "$CONTENT" -name '*.md' -newer "$JSON" -print -quit 2>/dev/null)" ]]; then
    echo "• content/ changed → regenerating katas.json"
    python3 "$ROOT/scripts/extract_katas.py" "$CONTENT" "$JSON" >/dev/null && echo "  done"
  fi
fi

# Fail early with a clear message if the port is taken.
if command -v curl >/dev/null 2>&1 && curl -s -o /dev/null --max-time 1 "http://localhost:$PORT"; then
  echo "error: port $PORT is already in use. Try: ./dev.sh <other-port>" >&2
  exit 1
fi

URL="http://localhost:$PORT"
echo "• Serving $APP_DIR"
echo "• Open $URL   (Ctrl+C to stop)"

# Best-effort: open a browser without blocking the server.
( sleep 1; (command -v xdg-open >/dev/null && xdg-open "$URL" || command -v open >/dev/null && open "$URL") >/dev/null 2>&1 || true ) &

exec python3 -m http.server "$PORT" --directory "$APP_DIR"
