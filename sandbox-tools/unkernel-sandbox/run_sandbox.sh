#!/bin/bash
# unkernel disposable-sandbox launcher
# Usage: run_sandbox.sh [extra unkernel options...]
# Safe defaults:
#   --no-net                              networking disabled (for trying untrusted code)
#   --mount ~/unkernel-sandbox/work:/work  host exchange only through this folder
#   no data disk (--data)                 guest changes are discarded on exit
# Quit interactive mode with Ctrl-] , or run `sudo poweroff` inside the guest.
set -uo pipefail
# Node.js 24+ is required (for JSPI). If Node lives in ~/opt/node24/bin,
# prepend it; otherwise whatever `node` is on PATH is used.
if [ -d "$HOME/opt/node24/bin" ]; then
  export PATH="$HOME/opt/node24/bin:$PATH"
fi
CLI=$(ls -d "$HOME"/.npm/_npx/*/node_modules/unkernel/dist/cli.mjs 2>/dev/null | head -1 || true)
if [ -z "${CLI:-}" ]; then
  # Fetch once via npx so the cache exists, then resolve again
  npx -y unkernel --help >/dev/null 2>&1 || true
  CLI=$(ls -d "$HOME"/.npm/_npx/*/node_modules/unkernel/dist/cli.mjs 2>/dev/null | head -1 || true)
fi
if [ -z "${CLI:-}" ]; then
  echo "unkernel CLI not found (check the npx cache)" >&2
  exit 1
fi
# On Node 24, JSPI (WebAssembly.Suspending) is behind --experimental-wasm-jspi.
# Plain `npx -y unkernel` fails with a BootError, so always launch via this wrapper.
exec node --experimental-wasm-jspi "$CLI" \
  --no-net \
  --mount "$HOME/unkernel-sandbox/work:/work" \
  "$@"
