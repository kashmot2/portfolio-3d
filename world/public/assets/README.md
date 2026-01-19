# Assets (Blender exports)

Put exported runtime assets here (recommended: **`.glb`**). Vite serves everything in `public/` at the site root.

## Blender → GLB

- In Blender: **File → Export → glTF 2.0**
- Format: **glTF Binary (`.glb`)**
- Save into this folder: `world/public/assets/`

## Use in Three.js

At runtime, reference files by URL path:

- Example: `world/public/assets/tree.glb` → `"/assets/tree.glb"`

