# Project Context for Agent

## Goal

Browser-based 3D interactive world inspired by [messenger.abeto.co](https://messenger.abeto.co/) — a small spherical world you explore, with future potential for pickups, NPCs, and multiplayer.

## Stack

- **Vite** — build tool, fast HMR
- **Three.js** — WebGL 3D rendering
- **TypeScript** — types, better DX
- **WebSockets** — future multiplayer (not yet implemented)

## Constraints

- Must run fully in the browser (no native app, no Unity/Unreal)
- Mobile-friendly (responsive, touch, performance)
- Modular architecture — small files, clear boundaries
- The 3D app lives in `world/`; root `index.html` is the static personal site

## Folder Conventions

| Folder | Purpose |
|--------|---------|
| `world/` | Vite + Three.js app root |
| `world/src/core/` | Rendering, scene, camera, animation loop |
| `world/src/world/` | Terrain, planet, props, environment |
| `world/src/player/` | Controls, movement, camera behavior |
| `world/src/net/` | Networking (WebSockets) — future |
| `world/src/shaders/` | GLSL vertex/fragment shaders |
| `tools/` | Scripts the agent can run (build, dev, lint) |
| `context/` | Scene state, bugs, performance notes — agent reads/updates |

## Style

- Small files, single responsibility
- Explicit types (avoid `any`)
- No magic globals; pass dependencies explicitly where practical
- Prefer composition over deep inheritance

## How to Help

- **Always propose architecture or a minimal plan** before writing large blocks of code
- **Prefer incremental commits** — one logical change per commit when possible
- **Run `tools/build.sh`** (or `npm run build` in `world/`) after significant changes to validate
- **Update `context/bugs.md`** when you discover or fix issues
- **Read `context/`** before modifying core/world/player code

## Phases

1. **Phase 1 — Core Loop** ✓
2. **Phase 2 — Planet** ✓ (spherical gravity, tangent-plane movement, camera.up=normal)
3. **Phase 3 — Style** ✓ (flat shading, fog, low-poly)
4. **Phase 4 — Interaction** ✓ (pickups, one NPC, HUD “Letters”)

Workflow: propose → implement in small steps → run build → fix errors.
