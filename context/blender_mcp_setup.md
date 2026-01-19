# Blender MCP setup (Cursor → prompt → Blender objects)

This project includes a ready-to-copy Cursor MCP config at `tools/cursor-mcp-blender.json` (Windows-first).

## What you’re setting up

Cursor (agent) will call **MCP tools** exposed by a Blender MCP server (for example: `create_object`, `get_scene_info`, `execute_blender_code`). The MCP server talks to **Blender via a Blender add-on**, which runs Blender Python (`bpy`) to create/modify objects.

## 0) WSL2 note (important)

The Blender add-on and the Blender MCP server need to be able to talk over `localhost`.

- If **Blender is running on Windows** and **Cursor is running in WSL2**, the simplest reliable setup is to **run Cursor on Windows** and let Cursor start the MCP server on Windows too (so it shares `localhost` with Blender).
- If you run **Blender inside Linux** (native Linux or WSLg), then running the server from this repo should work normally.

## 1) Install Blender MCP (add-on + server)

This repo’s MCP launcher expects the upstream `blender-mcp` server.

- Get the project: `Gorav22/blender-mcp` on GitHub.
- Install the Blender add-on:
  - In newer Blender versions, use **Edit → Preferences → Get Extensions → (menu) Install from Disk…**
  - In older Blender versions, use **Edit → Preferences → Add-ons → Install…**
  - Select the add-on `.zip` (or `addon.py` if the project provides it that way)
  - Enable the add-on/extension
- Start Blender and make sure the add-on is enabled (it typically opens a local socket listener).

## 2) Install `uvx` (runner for the server)

The launcher script uses `uvx` to run the MCP server:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uvx --version
```

## 3) Configure Cursor MCP for Blender

Cursor stores MCP configs in `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global).

This repo cannot directly write `.cursor/mcp.json` from the agent environment, so copy the provided config (or run the helper scripts):

- Copy `tools/cursor-mcp-blender.json` → `.cursor/mcp.json`
- Or run:
  - PowerShell (Windows): `tools/install-blender-mcp-config.ps1`
  - Bash (WSL/Linux/macOS): `tools/install-blender-mcp-config.sh`

The config runs:

- `uvx blender-mcp`

### Windows note

If you’re on Windows, install `uv/uvx` using PowerShell (not `sh`):

```powershell
powershell -ExecutionPolicy Bypass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 4) Verify from Cursor

After Cursor reloads MCP servers, you should see Blender tools available. Then try a prompt like:

- “In Blender: create a cube named `TestCube` at (0,0,1), add a plane at z=0, and set a simple material color.”

If you don’t see any Blender tools:

- Confirm `.cursor/mcp.json` exists (project-local) or `~/.cursor/mcp.json` (global).
- Confirm `uvx` is installed in the same environment Cursor is running MCP servers in.
  - Windows: `powershell -ExecutionPolicy Bypass -c "uvx --version"`
  - WSL/Linux: `uvx --version`
- Restart Cursor after changing MCP config files.

If it fails, the usual causes are:

- Blender add-on not installed/enabled
- Server and Blender running in different environments (WSL vs Windows)
- Port/firewall issues (if the add-on uses TCP sockets)

