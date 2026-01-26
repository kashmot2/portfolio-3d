"""
Blender Python script to create Squidward's Easter Island Head House
Run with: blender --background --python squidward_house.py
"""
import bpy
import math

# Clear existing objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# ============================================
# MAIN HEAD SHAPE
# ============================================
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=32, 
    ring_count=16, 
    radius=1.0, 
    location=(0, 0, 1.5)
)
head = bpy.context.active_object
head.name = "MoaiHead"
head.scale = (0.7, 0.6, 1.4)
bpy.ops.object.transform_apply(scale=True)

# Head material (blue-gray stone)
mat_stone = bpy.data.materials.new(name="StoneMaterial")
mat_stone.use_nodes = True
bsdf = mat_stone.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.4, 0.5, 0.55, 1.0)  # Blue-gray
bsdf.inputs["Roughness"].default_value = 0.85
head.data.materials.append(mat_stone)

# ============================================
# NOSE (elongated)
# ============================================
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=16, 
    ring_count=8, 
    radius=0.2, 
    location=(0, 0.55, 1.3)
)
nose = bpy.context.active_object
nose.name = "Nose"
nose.scale = (0.6, 0.8, 1.8)
bpy.ops.object.transform_apply(scale=True)
nose.data.materials.append(mat_stone)

# ============================================
# EYEBROWS (brow ridge)
# ============================================
bpy.ops.mesh.primitive_cube_add(location=(0, 0.5, 2.0))
brow = bpy.context.active_object
brow.name = "Brow"
brow.scale = (0.55, 0.15, 0.1)
bpy.ops.object.transform_apply(scale=True)
brow.data.materials.append(mat_stone)

# ============================================
# EYES (windows - two circles)
# ============================================
mat_window = bpy.data.materials.new(name="WindowMaterial")
mat_window.use_nodes = True
bsdf_w = mat_window.node_tree.nodes["Principled BSDF"]
bsdf_w.inputs["Base Color"].default_value = (0.15, 0.25, 0.35, 1.0)  # Dark blue
bsdf_w.inputs["Roughness"].default_value = 0.2

# Left eye
bpy.ops.mesh.primitive_cylinder_add(
    radius=0.15, 
    depth=0.15, 
    location=(-0.25, 0.55, 1.85)
)
eye_l = bpy.context.active_object
eye_l.name = "EyeLeft"
eye_l.rotation_euler = (math.radians(90), 0, 0)
eye_l.data.materials.append(mat_window)

# Right eye
bpy.ops.mesh.primitive_cylinder_add(
    radius=0.15, 
    depth=0.15, 
    location=(0.25, 0.55, 1.85)
)
eye_r = bpy.context.active_object
eye_r.name = "EyeRight"
eye_r.rotation_euler = (math.radians(90), 0, 0)
eye_r.data.materials.append(mat_window)

# ============================================
# DOOR
# ============================================
mat_door = bpy.data.materials.new(name="DoorMaterial")
mat_door.use_nodes = True
bsdf_d = mat_door.node_tree.nodes["Principled BSDF"]
bsdf_d.inputs["Base Color"].default_value = (0.5, 0.35, 0.2, 1.0)  # Wood brown
bsdf_d.inputs["Roughness"].default_value = 0.7

bpy.ops.mesh.primitive_cube_add(location=(0, 0.5, 0.35))
door = bpy.context.active_object
door.name = "Door"
door.scale = (0.2, 0.08, 0.35)
bpy.ops.object.transform_apply(scale=True)
door.data.materials.append(mat_door)

# ============================================
# GROUND/BASE
# ============================================
mat_sand = bpy.data.materials.new(name="SandMaterial")
mat_sand.use_nodes = True
bsdf_s = mat_sand.node_tree.nodes["Principled BSDF"]
bsdf_s.inputs["Base Color"].default_value = (0.9, 0.8, 0.5, 1.0)
bsdf_s.inputs["Roughness"].default_value = 0.9

bpy.ops.mesh.primitive_cylinder_add(
    radius=1.0, 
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

export_path = "/home/ubuntu/kashmot2.github.io/models/squidward_house.glb"
bpy.ops.export_scene.gltf(
    filepath=export_path,
    export_format='GLB',
    use_selection=True,
    export_materials='EXPORT'
)

print(f"✅ Exported Squidward's house to: {export_path}")
