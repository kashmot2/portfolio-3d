#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
echo "[tools] Lint (typecheck) in world/..."
cd world && npm run lint 2>&1
echo "[tools] Lint/build check done."
