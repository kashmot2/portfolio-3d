"""
Bikini Bottom Scene - Detailed Recreation
Based on the iconic SpongeBob neighborhood artwork
Run with: blender --background --python bikini_bottom_scene.py
"""
import bpy
import math
import os

# Clear everything
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
for material in bpy.data.materials:
    bpy.data.materials.remove(material)

# ============================================
# UTILITY FUNCTIONS
# ============================================
def create_material(name, color, roughness=0.8, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*[c/255 for c in color], 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple (0-255)"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

# ============================================
# MATERIALS
# ============================================
# Ground/Sand
mat_sand = create_material("Sand", hex_to_rgb("#E8D9A0"), roughness=0.95)
mat_sand_dark = create_material("SandDark", hex_to_rgb("#D4C78F"), roughness=0.95)

# Road
mat_road = create_material("Road", hex_to_rgb("#3D4A4D"), roughness=0.9)
mat_stepping_stone = create_material("SteppingStone", hex_to_rgb("#4A4F52"), roughness=0.85)
mat_green_spot = create_material("GreenSpot", hex_to_rgb("#4A5D3A"), roughness=0.9)

# Patrick's Rock
mat_rock_main = create_material("RockMain", hex_to_rgb("#5D2E2E"), roughness=0.9)
mat_rock_dark = create_material("RockDark", hex_to_rgb("#4A2424"), roughness=0.9)

# Squidward's House (Moai)
mat_moai = create_material("Moai", hex_to_rgb("#5A7A8A"), roughness=0.8)
mat_moai_dark = create_material("MoaiDark", hex_to_rgb("#4A6A7A"), roughness=0.8)
mat_moai_window = create_material("MoaiWindow", hex_to_rgb("#2A4A5A"), roughness=0.3)
mat_wood_door = create_material("WoodDoor", hex_to_rgb("#8A6A4A"), roughness=0.7)

# Pineapple House
mat_pineapple = create_material("Pineapple", hex_to_rgb("#E87A22"), roughness=0.7)
mat_pineapple_highlight = create_material("PineappleHighlight", hex_to_rgb("#FF9933"), roughness=0.7)
mat_leaves = create_material("Leaves", hex_to_rgb("#2A7A2A"), roughness=0.6)
mat_leaves_light = create_material("LeavesLight", hex_to_rgb("#4A9A4A"), roughness=0.6)
mat_pineapple_window = create_material("PineappleWindow", hex_to_rgb("#4A9AAA"), roughness=0.2)
mat_pineapple_door = create_material("PineappleDoor", hex_to_rgb("#2A5A6A"), roughness=0.5)
mat_window_frame = create_material("WindowFrame", hex_to_rgb("#AA7722"), roughness=0.6)

# Decorations
mat_coral_pink = create_material("CoralPink", hex_to_rgb("#CC4477"), roughness=0.7)
mat_coral_purple = create_material("CoralPurple", hex_to_rgb("#8844AA"), roughness=0.7)
mat_coral_teal = create_material("CoralTeal", hex_to_rgb("#44AA88"), roughness=0.7)
mat_flower_yellow = create_material("FlowerYellow", hex_to_rgb("#FFEE44"), roughness=0.5)
mat_flower_pink = create_material("FlowerPink", hex_to_rgb("#FF88AA"), roughness=0.5)
mat_flower_blue = create_material("FlowerBlue", hex_to_rgb("#88CCFF"), roughness=0.5)

# Sky flowers
mat_sky_blue = create_material("SkyFlowerBlue", hex_to_rgb("#5AC8D8"), roughness=0.3)
mat_sky_green = create_material("SkyFlowerGreen", hex_to_rgb("#8ABA6A"), roughness=0.3)
mat_sky_yellow = create_material("SkyFlowerYellow", hex_to_rgb("#C8BA5A"), roughness=0.3)

# Chimney/pipe
mat_pipe = create_material("Pipe", hex_to_rgb("#6A7AAA"), roughness=0.5, metallic=0.3)

# ============================================
# GROUND AND ROAD
# ============================================
# Main sandy ground
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
ground = bpy.context.active_object
ground.name = "Ground"
ground.data.materials.append(mat_sand)

# Road
bpy.ops.mesh.primitive_cube_add(location=(0, 1.5, 0.05))
road = bpy.context.active_object
road.name = "Road"
road.scale = (8, 0.6, 0.05)
bpy.ops.object.transform_apply(scale=True)
road.data.materials.append(mat_road)

# Stepping stones to Squidward's house
for i, (x, y) in enumerate([(-0.3, 2.2), (-0.1, 2.5), (0.1, 2.8), (-0.05, 3.1)]):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.15, depth=0.05, location=(x, y, 0.08))
    stone = bpy.context.active_object
    stone.name = f"SteppingStone_{i}"
    stone.scale = (1.2, 0.8, 1)
    stone.data.materials.append(mat_stepping_stone)

# Green spots leading to pineapple
for i, (x, y) in enumerate([(2.5, 2.0), (2.8, 2.3), (3.2, 2.1), (3.0, 2.5), (3.4, 2.4)]):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.03, location=(x, y, 0.07))
    spot = bpy.context.active_object
    spot.name = f"GreenSpot_{i}"
    spot.scale = (1 + i*0.1, 0.7, 1)
    spot.data.materials.append(mat_green_spot)

# ============================================
# PATRICK'S ROCK (Left side)
# ============================================
# Main dome
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.2, location=(-4, 3, 0.6))
rock = bpy.context.active_object
rock.name = "PatrickRock"
rock.scale = (1.0, 0.8, 0.55)
bpy.ops.object.transform_apply(scale=True)
rock.data.materials.append(mat_rock_main)

# Rock weathervane pole
bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=0.6, location=(-4, 3, 1.0))
pole = bpy.context.active_object
pole.name = "RockPole"
pole.data.materials.append(mat_rock_dark)

# Weathervane arrow
bpy.ops.mesh.primitive_cone_add(radius1=0.1, depth=0.2, location=(-4, 3, 1.35))
arrow = bpy.context.active_object
arrow.name = "RockArrow"
arrow.rotation_euler = (0, math.radians(-90), math.radians(45))
arrow.data.materials.append(mat_rock_dark)

# ============================================
# SQUIDWARD'S MOAI HOUSE (Center)
# ============================================
# Main head shape
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=1.0, location=(0, 3.5, 2.0))
moai_head = bpy.context.active_object
moai_head.name = "MoaiHead"
moai_head.scale = (0.65, 0.55, 1.5)
bpy.ops.object.transform_apply(scale=True)
moai_head.data.materials.append(mat_moai)

# Nose
bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.25, location=(0, 4.1, 1.7))
nose = bpy.context.active_object
nose.name = "MoaiNose"
nose.scale = (0.5, 0.8, 1.5)
bpy.ops.object.transform_apply(scale=True)
nose.data.materials.append(mat_moai)

# Brow ridge
bpy.ops.mesh.primitive_cube_add(location=(0, 3.9, 2.6))
brow = bpy.context.active_object
brow.name = "MoaiBrow"
brow.scale = (0.5, 0.15, 0.12)
bpy.ops.object.transform_apply(scale=True)
brow.data.materials.append(mat_moai_dark)

# Left eye (window)
bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.15, location=(-0.22, 3.95, 2.35))
eye_l = bpy.context.active_object
eye_l.name = "MoaiEyeL"
eye_l.rotation_euler = (math.radians(90), 0, 0)
eye_l.data.materials.append(mat_moai_window)

# Right eye (window)
bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.15, location=(0.22, 3.95, 2.35))
eye_r = bpy.context.active_object
eye_r.name = "MoaiEyeR"
eye_r.rotation_euler = (math.radians(90), 0, 0)
eye_r.data.materials.append(mat_moai_window)

# Door
bpy.ops.mesh.primitive_cube_add(location=(0, 3.55, 0.55))
door = bpy.context.active_object
door.name = "MoaiDoor"
door.scale = (0.22, 0.08, 0.45)
bpy.ops.object.transform_apply(scale=True)
door.data.materials.append(mat_wood_door)

# Door arch top
bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.08, location=(0, 3.55, 1.0))
door_arch = bpy.context.active_object
door_arch.name = "MoaiDoorArch"
door_arch.rotation_euler = (math.radians(90), 0, 0)
door_arch.scale = (1, 1, 0.5)
door_arch.data.materials.append(mat_wood_door)

# ============================================
# SPONGEBOB'S PINEAPPLE HOUSE (Right side)
# ============================================
# Main pineapple body
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=1.3, location=(3.5, 3, 1.8))
pineapple = bpy.context.active_object
pineapple.name = "PineappleBody"
pineapple.scale = (0.75, 0.7, 1.1)
bpy.ops.object.transform_apply(scale=True)
pineapple.data.materials.append(mat_pineapple)

# Pineapple leaves (multiple)
leaf_configs = [
    (0, 0, 0.4, (0.12, 0.08, 0.55)),      # Center tall
    (0.15, 0.05, 0.35, (0.1, 0.06, 0.45)),  # Right
    (-0.15, 0.05, 0.35, (0.1, 0.06, 0.45)), # Left
    (0.08, 0.12, 0.3, (0.08, 0.05, 0.4)),   # Front right
    (-0.08, 0.12, 0.3, (0.08, 0.05, 0.4)),  # Front left
    (0, -0.1, 0.32, (0.09, 0.06, 0.42)),    # Back
]

for i, (x, y, z, scale) in enumerate(leaf_configs):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=1, location=(3.5 + x, 3 + y, 3.2 + z))
    leaf = bpy.context.active_object
    leaf.name = f"PineappleLeaf_{i}"
    leaf.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    if i % 2 == 0:
        leaf.data.materials.append(mat_leaves)
    else:
        leaf.data.materials.append(mat_leaves_light)

# Main window (porthole)
bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=0.1, location=(3.5, 3.75, 2.2))
main_window = bpy.context.active_object
main_window.name = "PineappleWindow"
main_window.rotation_euler = (math.radians(90), 0, 0)
main_window.data.materials.append(mat_pineapple_window)

# Window frame
bpy.ops.mesh.primitive_torus_add(major_radius=0.28, minor_radius=0.04, location=(3.5, 3.8, 2.2))
window_frame = bpy.context.active_object
window_frame.name = "PineappleWindowFrame"
window_frame.rotation_euler = (math.radians(90), 0, 0)
window_frame.data.materials.append(mat_window_frame)

# Door (oval/round)
bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.1, location=(3.5, 3.75, 0.9))
pine_door = bpy.context.active_object
pine_door.name = "PineappleDoor"
pine_door.rotation_euler = (math.radians(90), 0, 0)
pine_door.scale = (1, 1.3, 1)
pine_door.data.materials.append(mat_pineapple_door)

# Door frame
bpy.ops.mesh.primitive_torus_add(major_radius=0.25, minor_radius=0.035, location=(3.5, 3.8, 0.9))
door_frame = bpy.context.active_object
door_frame.name = "PineappleDoorFrame"
door_frame.rotation_euler = (math.radians(90), 0, 0)
door_frame.scale = (1, 1.3, 1)
door_frame.data.materials.append(mat_window_frame)

# Chimney/pipe
bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.5, location=(4.0, 2.7, 2.8))
chimney = bpy.context.active_object
chimney.name = "PineappleChimney"
chimney.rotation_euler = (math.radians(15), math.radians(-10), 0)
chimney.data.materials.append(mat_pipe)

# ============================================
# CORAL AND FLOWERS
# ============================================
# Coral decorations
coral_configs = [
    ((-4.8, 2.5, 0.3), mat_coral_pink, (0.15, 0.12, 0.35)),
    ((-3.2, 2.8, 0.25), mat_coral_purple, (0.12, 0.1, 0.28)),
    ((4.2, 2.3, 0.3), mat_coral_pink, (0.18, 0.14, 0.4)),
    ((4.5, 2.6, 0.2), mat_coral_teal, (0.1, 0.08, 0.25)),
    ((2.8, 2.7, 0.22), mat_coral_purple, (0.11, 0.09, 0.26)),
]

for i, (pos, mat, scale) in enumerate(coral_configs):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=1, location=pos)
    coral = bpy.context.active_object
    coral.name = f"Coral_{i}"
    coral.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    coral.data.materials.append(mat)

# Flowers at base of pineapple
flower_configs = [
    ((3.0, 2.5, 0.15), mat_flower_yellow),
    ((3.3, 2.3, 0.12), mat_flower_pink),
    ((3.8, 2.4, 0.14), mat_flower_blue),
    ((4.0, 2.2, 0.13), mat_flower_pink),
    ((4.2, 2.5, 0.12), mat_flower_yellow),
]

for i, (pos, mat) in enumerate(flower_configs):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.08, location=pos)
    flower = bpy.context.active_object
    flower.name = f"Flower_{i}"
    flower.data.materials.append(mat)

# ============================================
# SKY FLOWERS (Floating flower-shaped clouds)
# ============================================
def create_sky_flower(name, location, mat, size=0.8):
    # Center
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=size*0.4, location=location)
    center = bpy.context.active_object
    center.name = f"{name}_center"
    center.data.materials.append(mat)
    
    # Petals around
    for j in range(5):
        angle = j * (2 * math.pi / 5)
        px = location[0] + math.cos(angle) * size * 0.5
        py = location[1] + math.sin(angle) * size * 0.2
        pz = location[2]
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=size*0.35, location=(px, py, pz))
        petal = bpy.context.active_object
        petal.name = f"{name}_petal_{j}"
        petal.data.materials.append(mat)

# Sky flowers at different positions
create_sky_flower("SkyFlower1", (-3, 1, 6), mat_sky_blue, 0.7)
create_sky_flower("SkyFlower2", (5, 0.5, 5.5), mat_sky_green, 0.55)
create_sky_flower("SkyFlower3", (1, 2, 7), mat_sky_yellow, 0.5)
create_sky_flower("SkyFlower4", (-5.5, 1.5, 5), mat_sky_blue, 0.45)

# ============================================
# LIGHTING
# ============================================
# Sun light
bpy.ops.object.light_add(type='SUN', location=(5, -5, 10))
sun = bpy.context.active_object
sun.name = "Sun"
sun.data.energy = 3
sun.data.color = (1.0, 0.98, 0.9)
sun.rotation_euler = (math.radians(45), math.radians(15), math.radians(30))

# Fill light (underwater ambient)
bpy.ops.object.light_add(type='SUN', location=(-3, 3, 8))
fill = bpy.context.active_object
fill.name = "FillLight"
fill.data.energy = 1.5
fill.data.color = (0.6, 0.85, 0.95)

# ============================================
# CAMERA
# ============================================
bpy.ops.object.camera_add(location=(0, -8, 4))
camera = bpy.context.active_object
camera.name = "MainCamera"
camera.rotation_euler = (math.radians(70), 0, 0)
bpy.context.scene.camera = camera

# ============================================
# WORLD BACKGROUND (Sky gradient)
# ============================================
world = bpy.data.worlds.new("BikiniBottomWorld")
bpy.context.scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.35, 0.75, 0.82, 1.0)  # Turquoise water
bg.inputs["Strength"].default_value = 1.0

# ============================================
# EXPORT
# ============================================
bpy.ops.object.select_all(action='SELECT')

export_path = "/home/ubuntu/kashmot2.github.io/models/bikini_bottom_scene.glb"
os.makedirs(os.path.dirname(export_path), exist_ok=True)

bpy.ops.export_scene.gltf(
    filepath=export_path,
    export_format='GLB',
    use_selection=True,
    export_materials='EXPORT',
    export_cameras=True,
    export_lights=True
)

print(f"✅ Exported complete Bikini Bottom scene to: {export_path}")
print(f"   - Patrick's Rock")
print(f"   - Squidward's Moai House") 
print(f"   - SpongeBob's Pineapple House")
print(f"   - Road with stepping stones")
print(f"   - Coral and flowers")
print(f"   - Sky flowers")
