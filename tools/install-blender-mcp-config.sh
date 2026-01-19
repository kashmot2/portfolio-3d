#!/usr/bin/env bash
set -euo pipefail

# Copies this repo's Blender MCP config into the location Cursor reads for *project* MCP config.
# Run from bash (WSL/Linux/macOS).

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE="$REPO_ROOT/tools/cursor-mcp-blender.json"
DEST_DIR="$REPO_ROOT/.cursor"
DEST="$DEST_DIR/mcp.json"

if [[ ! -f "$SOURCE" ]]; then
  echo "Source config not found: $SOURCE" 1>&2
  exit 1
fi

mkdir -p "$DEST_DIR"
cp -f "$SOURCE" "$DEST"

echo "Installed Blender MCP config to: $DEST"
echo "Restart Cursor to pick up MCP config changes."

