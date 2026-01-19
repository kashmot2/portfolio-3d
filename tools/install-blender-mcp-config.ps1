$ErrorActionPreference = "Stop"

# Copies this repo's Blender MCP config into the location Cursor reads for *project* MCP config.
# Run from PowerShell on Windows.

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$source = Join-Path $repoRoot "tools\cursor-mcp-blender.json"
$destDir = Join-Path $repoRoot ".cursor"
$dest = Join-Path $destDir "mcp.json"

if (-not (Test-Path $source)) {
  throw "Source config not found: $source"
}

New-Item -ItemType Directory -Force -Path $destDir | Out-Null
Copy-Item -Force -Path $source -Destination $dest

Write-Host "Installed Blender MCP config to: $dest"
Write-Host "Restart Cursor to pick up MCP config changes."

