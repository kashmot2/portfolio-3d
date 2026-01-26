"""
Blender Python script to create SpongeBob's Pineapple House
Run with: blender --background --python pineapple_house.py
"""
import bpy
import math

# Clear existing objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# ============================================
# PINEAPPLE BODY
# ============================================
# Create the main pineapple shape (elongated sphere)
bpy.ops.mesh.primitive_uv_sphere_add(
    segments=32, 
    ring_count=16, 
    radius=1.0, 
    location=(0, 0, 1.2)
)
pineapple = bpy.context.active_object
pineapple.name = "PineappleBody"

# Scale to make it pineapple-shaped (taller, slightly tapered)
pineapple.scale = (0.8, 0.8, 1.3)
bpy.ops.object.transform_apply(scale=True)

# Create pineapple material (orange)
mat_pineapple = bpy.data.materials.new(name="PineappleMaterial")
mat_pineapple.use_nodes = True
bsdf = mat_pineapple.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.5, 0.1, 1.0)  # Orange
bsdf.inputs["Roughness"].default_value = 0.7
pineapple.data.materials.append(mat_pineapple)

# ============================================
# PINEAPPLE LEAVES (TOP)
# ============================================
def create_leaf(location, rotation, scale=(0.15, 0.08, 0.5)):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=8, 
        ring_count=6, 
        radius=1.0, 
        location=location
    )
    leaf = bpy.context.active_object
    leaf.scale = scale
    leaf.rotation_euler = rotation
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    return leaf

# Create green material for leaves
mat_leaves = bpy.data.materials.new(name="LeavesMaterial")
mat_leaves.use_nodes = True
bsdf_leaves = mat_leaves.node_tree.nodes["Principled BSDF"]
bsdf_leaves.inputs["Base Color"].default_value = (0.1, 0.6, 0.15, 1.0)  # Green
bsdf_leaves.inputs["Roughness"].default_value = 0.6

# Create several leaves at the top
leaves = []
leaf_positions = [
    ((0, 0, 2.8), (0, 0.3, 0)),           # Center
    ((0.15, 0, 2.7), (0, 0.5, 0.3)),      # Right
    ((-0.15, 0, 2.7), (0, 0.5, -0.3)),    # Left
    ((0, 0.15, 2.7), (0.5, 0.3, 0)),      # Front
    ((0, -0.15, 2.7), (-0.5, 0.3, 0)),    # Back
]

for pos, rot in leaf_positions:
    leaf = create_leaf(pos, rot)
    leaf.data.materials.append(mat_leaves)
    leaves.append(leaf)

# ============================================
# DOOR
# ============================================
bpy.ops.mesh.primitive_cylinder_add(
    radius=0.18, 
    depth=0.1, 
    location=(0, 0.75, 0.5)
)
door = bpy.context.active_object
door.name = "Door"
door.scale = (1, 1, 1.4)
door.rotation_euler = (math.radians(90), 0, 0)

# Door material (blue-teal)
mat_door = bpy.data.materials.new(name="DoorMaterial")
mat_door.use_nodes = True
bsdf_door = mat_door.node_tree.nodes["Principled BSDF"]
bsdf_door.inputs["Base Color"].default_value = (0.15, 0.5, 0.6, 1.0)  # Teal
bsdf_door.inputs["Metallic"].default_value = 0.3
door.data.materials.append(mat_door)

# ============================================
# WINDOWS (2 round windows)
# ============================================
def create_window(location):
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.12, 
        depth=0.1, 
        location=location
    )
    window = bpy.context.active_object
    window.rotation_euler = (math.radians(90), 0, 0)
    return window

# Window material (light blue/glass)
mat_window = bpy.data.materials.new(name="WindowMaterial")
mat_window.use_nodes = True
bsdf_window = mat_window.node_tree.nodes["Principled BSDF"]
bsdf_window.inputs["Base Color"].default_value = (0.4, 0.7, 0.9, 1.0)  # Light blue
bsdf_window.inputs["Roughness"].default_value = 0.1
bsdf_window.inputs["Metallic"].default_value = 0.1

# Create two windows
window1 = create_window((0.4, 0.65, 1.4))
window1.name = "Window1"
window1.data.materials.append(mat_window)

window2 = create_window((-0.4, 0.65, 1.4))
window2.name = "Window2"
window2.data.materials.append(mat_window)

# ============================================
# WINDOW FRAMES
# ============================================
def create_window_frame(location):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.14, 
        minor_radius=0.02, 
        location=location
    )
    frame = bpy.context.active_object
    frame.rotation_euler = (math.radians(90), 0, 0)
    return frame

# Frame material (brown wood)
mat_frame = bpy.data.materials.new(name="FrameMaterial")
mat_frame.use_nodes = True
bsdf_frame = mat_frame.node_tree.nodes["Principled BSDF"]
bsdf_frame.inputs["Base Color"].default_value = (0.4, 0.25, 0.1, 1.0)  # Brown
bsdf_frame.inputs["Roughness"].default_value = 0.8

frame1 = create_window_frame((0.4, 0.7, 1.4))
frame1.name = "WindowFrame1"
frame1.data.materials.append(mat_frame)

frame2 = create_window_frame((-0.4, 0.7, 1.4))
frame2.name = "WindowFrame2"
frame2.data.materials.append(mat_frame)

# ============================================
# CHIMNEY
# ============================================
bpy.ops.mesh.primitive_cylinder_add(
    radius=0.08, 
    depth=0.4, 
    location=(0.3, -0.3, 2.5)
)
chimney = bpy.context.active_object
chimney.name = "Chimney"

# Chimney material (dark blue)
mat_chimney = bpy.data.materials.new(name="ChimneyMaterial")
mat_chimney.use_nodes = True
bsdf_chimney = mat_chimney.node_tree.nodes["Principled BSDF"]
bsdf_chimney.inputs["Base Color"].default_value = (0.2, 0.3, 0.5, 1.0)
chimney.data.materials.append(mat_chimney)

# ============================================
# GROUND/BASE
# ============================================
bpy.ops.mesh.primitive_cylinder_add(
    radius=1.2, 
    depth=0.15, 
    location=(0, 0, 0)
)
ground = bpy.context.active_object
ground.name = "Ground"

# Sand material
mat_sand = bpy.data.materials.new(name="SandMaterial")
mat_sand.use_nodes = True
bsdf_sand = mat_sand.node_tree.nodes["Principled BSDF"]
bsdf_sand.inputs["Base Color"].default_value = (0.9, 0.8, 0.5, 1.0)  # Sandy yellow
bsdf_sand.inputs["Roughness"].default_value = 0.9
ground.data.materials.append(mat_sand)

# ============================================
# JOIN ALL AND EXPORT
# ============================================
# Select all objects
bpy.ops.object.select_all(action='SELECT')

# Export as GLB
export_path = "/home/ubuntu/kashmot2.github.io/models/pineapple_house.glb"
import os
os.makedirs(os.path.dirname(export_path), exist_ok=True)

bpy.ops.export_scene.gltf(
    filepath=export_path,
    export_format='GLB',
    use_selection=True,
    export_materials='EXPORT'
)

print(f"✅ Exported pineapple house to: {export_path}")
