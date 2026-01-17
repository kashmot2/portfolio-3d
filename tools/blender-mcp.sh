#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v uvx >/dev/null 2>&1; then
  cat 1>&2 <<'EOF'
[blender-mcp] ERROR: 'uvx' not found on PATH.

Install uv (includes uvx), then restart your shell:

  curl -LsSf https://astral.sh/uv/install.sh | sh

Then verify:

  uvx --version

EOF
  exit 127
fi

# Runs the Blender MCP stdio server (Cursor connects via stdio).
exec uvx blender-mcp "$@"

