# Workflow Prompts for Cursor Agent

Paste these into Cursor Agent when you want to drive development in phases.  
Always run `./tools/build.sh` or `npm run build` in `world/` after significant changes.

---

## Meta: How to work

> Follow this workflow:
> 1. Propose a minimal implementation plan
> 2. Ask for approval (or proceed if minor)
> 3. Implement in small commits
> 4. Run the build script in `world/`
> 5. Fix any errors

---

## Phase 1 — Core loop ✓

> Implement camera + player movement around a small spherical planet. No networking.

*(Done: renderer, camera, OrbitControls → replaced in Phase 2.)*

---

## Phase 2 — Planet illusion ✓

> Implement spherical gravity and player orientation relative to planet center. Explain the math first.

*(Done: sphere, tangent-plane movement, camera.up=normal, getTangentBasis in world/planet.ts.)*

---

## Phase 3 — Style layer ✓

> Implement stylized lighting and fog inspired by lo-fi WebGL games. No postprocessing.

*(Done: flatShading, low-poly sphere, Fog, soft clear color and lights.)*

---

## Phase 4 — Interaction ✓

> Add pickups, NPCs, and simple UI overlays. Propose structure first.

*(Done: 3 pickups (octahedra), updatePickups; 1 NPC cylinder; HUD “Letters: N”.)*
