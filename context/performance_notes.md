# Performance Notes

- `world/` uses Three.js + Vite. No postprocessing yet.
- `setPixelRatio(Math.min(devicePixelRatio, 2))` to avoid overdraw on high-DPI.
- Phase 2: custom spherical controls; no OrbitControls. `delta` capped at 0.1s to avoid big jumps after tab blur.
- Planet: SphereGeometry(5, 20, 12), flatShading. Fog 8–28. Pickups/NPC: small meshes.
- Reserve: draw distance, LOD, mobile throttling, postprocessing.
