"""
Blender Python script to create Patrick's Rock House
Run with: blender --background --python patrick_rock.py
"""
import bpy
import math

# Clear existing objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# ============================================
# MAIN ROCK DOME
# ============================================
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=24, 
    ring_count=12, 
    radius=1.0, 
    location=(0, 0, 0.5)
)
rock = bpy.context.active_object
rock.name = "RockDome"
rock.scale = (1.0, 0.9, 0.6)
bpy.ops.object.transform_apply(scale=True)

# Cut off bottom half (make it a dome)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='DESELECT')
bpy.ops.object.mode_set(mode='OBJECT')

# Rock material (reddish-brown)
mat_rock = bpy.data.materials.new(name="RockMaterial")
mat_rock.use_nodes = True
bsdf = mat_rock.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.55, 0.35, 0.3, 1.0)  # Reddish brown
bsdf.inputs["Roughness"].default_value = 0.9
rock.data.materials.append(mat_rock)

# ============================================
# WEATHERVANE/ANTENNA
# ============================================
# Pole
bpy.ops.mesh.primitive_cylinder_add(
    radius=0.03, 
    depth=0.5, 
    location=(0, 0, 0.85)
)
pole = bpy.context.active_object
pole.name = "Pole"

mat_metal = bpy.data.materials.new(name="MetalMaterial")
mat_metal.use_nodes = True
bsdf_m = mat_metal.node_tree.nodes["Principled BSDF"]
bsdf_m.inputs["Base Color"].default_value = (0.3, 0.3, 0.35, 1.0)
bsdf_m.inputs["Metallic"].default_value = 0.8
bsdf_m.inputs["Roughness"].default_value = 0.4
pole.data.materials.append(mat_metal)

# Arrow/weathervane
bpy.ops.mesh.primitive_cone_add(
    radius1=0.08, 
    depth=0.15, 
    location=(0, 0, 1.15)
)
arrow = bpy.context.active_object
arrow.name = "Arrow"
arrow.rotation_euler = (0, math.radians(90), 0)
arrow.data.materials.append(mat_metal)

# ============================================
# SMALL ROCKS (decoration)
# ============================================
rock_positions = [
    (0.7, 0.3, 0.15),
    (-0.6, 0.4, 0.12),
    (0.5, -0.5, 0.1),
]

for i, pos in enumerate(rock_positions):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=12, 
        ring_count=8, 
        radius=0.15, 
        location=pos
    )
    small_rock = bpy.context.active_object
    small_rock.name = f"SmallRock{i}"
    small_rock.scale = (1.0, 0.8, 0.5)
    small_rock.data.materials.append(mat_rock)

# ============================================
# GROUND/SAND
# ============================================
mat_sand = bpy.data.materials.new(name="SandMaterial")
mat_sand.use_nodes = True
bsdf_s = mat_sand.node_tree.nodes["Principled BSDF"]
bsdf_s.inputs["Base Color"].default_value = (0.9, 0.8, 0.5, 1.0)
bsdf_s.inputs["Roughness"].default_value = 0.9

bpy.ops.mesh.primitive_cylinder_add(
    radius=1.3, 
    depth=0.15, 
    location=(0, 0, 0)
)
ground = bpy.context.active_object
ground.name = "Ground"
ground.data.materials.append(mat_sand)

# ============================================
# EXPORT
# ============================================
bpy.ops.object.select_all(action='SELECT')

export_path = "/home/ubuntu/kashmot2.github.io/models/patrick_rock.glb"
bpy.ops.export_scene.gltf(
    filepath=export_path,
    export_format='GLB',
    use_selection=True,
    export_materials='EXPORT'
)

print(f"✅ Exported Patrick's rock to: {export_path}")
