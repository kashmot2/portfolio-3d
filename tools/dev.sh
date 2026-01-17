#!/usr/bin/env bash
cd "$(dirname "$0")/.."
echo "[tools] Starting dev server for world/ on http://localhost:5173"
cd world && npm run dev
