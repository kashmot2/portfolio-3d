#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
echo "[tools] Running build in world/..."
cd world && npm run build
echo "[tools] Build OK."
