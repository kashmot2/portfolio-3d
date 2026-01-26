"""
Bikini Bottom Scene V2 - More vibrant colors, better details
"""
import bpy
import math
import os

# Clear everything
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
for mat in bpy.data.materials:
    bpy.data.materials.remove(mat)

def create_material(name, color_rgb, roughness=0.7, metallic=0.0):
    """Create material with sRGB-correct colors"""
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    # Convert to linear for Blender (sRGB input)
    r, g, b = [c/255 for c in color_rgb]
    bsdf.inputs["Base Color"].default_value = (r, g, b, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat

# ============================================
# VIBRANT MATERIALS
# ============================================
# Ground
mat_sand = create_material("Sand", (244, 211, 94), 0.95)  # Bright yellow sand
mat_road = create_material("Road", (61, 74, 77), 0.9)

# Patrick's Rock - Deep burgundy/red-brown
mat_rock = create_material("Rock", (139, 69, 69), 0.85)  # More saturated brown-red

# Squidward's Moai - Blue-gray stone  
mat_moai = create_material("Moai", (106, 142, 158), 0.75)
mat_moai_window = create_material("MoaiWindow", (42, 74, 90), 0.3)
mat_wood = create_material("Wood", (160, 120, 80), 0.7)

# SpongeBob's Pineapple - Vibrant orange
mat_pineapple = create_material("Pineapple", (255, 140, 0), 0.65)  # Bright orange
mat_leaves = create_material("Leaves", (34, 139, 34), 0.6)  # Forest green
mat_pine_window = create_material("PineWindow", (64, 164, 180), 0.2)
mat_pine_door = create_material("PineDoor", (32, 100, 120), 0.4)
mat_frame = create_material("Frame", (180, 130, 40), 0.5)

# Decorations
mat_coral_pink = create_material("CoralPink", (255, 105, 180), 0.65)
mat_coral_purple = create_material("CoralPurple", (148, 87, 180), 0.65)
mat_flower_yellow = create_material("FlowerYellow", (255, 255, 102), 0.5)
mat_flower_pink = create_material("FlowerPink", (255, 182, 193), 0.5)
mat_flower_blue = create_material("FlowerBlue", (135, 206, 250), 0.5)

# Sky flowers
mat_sky_flower = create_material("SkyFlower", (135, 206, 235), 0.4)

# ============================================
# GROUND AND ROAD
# ============================================
bpy.ops.mesh.primitive_plane_add(size=25, location=(0, 0, 0))
ground = bpy.context.active_object
ground.name = "Ground"
ground.data.materials.append(mat_sand)

bpy.ops.mesh.primitive_cube_add(location=(0, 1.5, 0.06))
road = bpy.context.active_object
road.name = "Road"
road.scale = (10, 0.7, 0.06)
bpy.ops.object.transform_apply(scale=True)
road.data.materials.append(mat_road)

# Stepping stones
for i, (x, y) in enumerate([(-0.2, 2.3), (0, 2.7), (-0.1, 3.1), (0.05, 3.5)]):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.06, location=(x, y, 0.09))
    stone = bpy.context.active_object
    stone.name = f"Stone_{i}"
    stone.scale = (1.3, 0.9, 1)
    stone.data.materials.append(mat_road)

# ============================================
# PATRICK'S ROCK
# ============================================
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.4, location=(-4.5, 3.5, 0.7))
rock = bpy.context.active_object
rock.name = "PatrickRock"
rock.scale = (1.0, 0.85, 0.55)
bpy.ops.object.transform_apply(scale=True)
rock.data.materials.append(mat_rock)

# Weathervane
bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.7, location=(-4.5, 3.5, 1.15))
pole = bpy.context.active_object
pole.data.materials.append(mat_rock)

bpy.ops.mesh.primitive_cone_add(radius1=0.12, depth=0.25, location=(-4.5, 3.5, 1.55))
arrow = bpy.context.active_object
arrow.rotation_euler = (0, math.radians(-90), math.radians(45))
arrow.data.materials.append(mat_rock)

# ============================================
# SQUIDWARD'S MOAI
# ============================================
# Main head
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=1.1, location=(0, 4, 2.2))
moai = bpy.context.active_object
moai.name = "MoaiHead"
moai.scale = (0.6, 0.5, 1.6)
bpy.ops.object.transform_apply(scale=True)
moai.data.materials.append(mat_moai)

# Nose
bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.3, location=(0, 4.6, 1.9))
nose = bpy.context.active_object
nose.scale = (0.45, 0.7, 1.6)
bpy.ops.object.transform_apply(scale=True)
nose.data.materials.append(mat_moai)

# Brow
bpy.ops.mesh.primitive_cube_add(location=(0, 4.4, 2.9))
brow = bpy.context.active_object
brow.scale = (0.55, 0.12, 0.12)
bpy.ops.object.transform_apply(scale=True)
brow.data.materials.append(mat_moai)

# Eyes (windows)
for x in [-0.25, 0.25]:
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.12, location=(x, 4.5, 2.6))
    eye = bpy.context.active_object
    eye.rotation_euler = (math.radians(90), 0, 0)
    eye.data.materials.append(mat_moai_window)

# Door
bpy.ops.mesh.primitive_cube_add(location=(0, 4.05, 0.6))
mdoor = bpy.context.active_object
mdoor.scale = (0.25, 0.08, 0.5)
bpy.ops.object.transform_apply(scale=True)
mdoor.data.materials.append(mat_wood)

# Door arch
bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=0.08, location=(0, 4.05, 1.1))
arch = bpy.context.active_object
arch.rotation_euler = (math.radians(90), 0, 0)
arch.scale = (1, 1, 0.5)
arch.data.materials.append(mat_wood)

# ============================================
# SPONGEBOB'S PINEAPPLE
# ============================================
# Main body
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=1.4, location=(4, 3.5, 2))
pine = bpy.context.active_object
pine.name = "Pineapple"
pine.scale = (0.7, 0.65, 1.15)
bpy.ops.object.transform_apply(scale=True)
pine.data.materials.append(mat_pineapple)

# Leaves
leaf_data = [
    (0, 0, 0.5, (0.14, 0.09, 0.6)),
    (0.18, 0.06, 0.4, (0.11, 0.07, 0.5)),
    (-0.18, 0.06, 0.4, (0.11, 0.07, 0.5)),
    (0.1, 0.14, 0.35, (0.09, 0.06, 0.45)),
    (-0.1, 0.14, 0.35, (0.09, 0.06, 0.45)),
    (0, -0.12, 0.38, (0.1, 0.07, 0.48)),
]
for i, (x, y, z, sc) in enumerate(leaf_data):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=1, location=(4+x, 3.5+y, 3.5+z))
    leaf = bpy.context.active_object
    leaf.scale = sc
    bpy.ops.object.transform_apply(scale=True)
    leaf.data.materials.append(mat_leaves)

# Window
bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.1, location=(4, 4.2, 2.4))
win = bpy.context.active_object
win.rotation_euler = (math.radians(90), 0, 0)
win.data.materials.append(mat_pine_window)

# Window frame
bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.05, location=(4, 4.25, 2.4))
wframe = bpy.context.active_object
wframe.rotation_euler = (math.radians(90), 0, 0)
wframe.data.materials.append(mat_frame)

# Door
bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=0.1, location=(4, 4.2, 1.0))
pdoor = bpy.context.active_object
pdoor.rotation_euler = (math.radians(90), 0, 0)
pdoor.scale = (1, 1.35, 1)
pdoor.data.materials.append(mat_pine_door)

# Door frame
bpy.ops.mesh.primitive_torus_add(major_radius=0.28, minor_radius=0.04, location=(4, 4.25, 1.0))
dframe = bpy.context.active_object
dframe.rotation_euler = (math.radians(90), 0, 0)
dframe.scale = (1, 1.35, 1)
dframe.data.materials.append(mat_frame)

# Chimney
bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.6, location=(4.5, 3.1, 3.0))
chimney = bpy.context.active_object
chimney.rotation_euler = (math.radians(15), math.radians(-12), 0)
chimney.data.materials.append(create_material("Chimney", (100, 120, 160), 0.5, 0.3))

# ============================================
# CORAL AND FLOWERS
# ============================================
corals = [
    ((-5.2, 2.8, 0.35), mat_coral_pink, (0.18, 0.14, 0.45)),
    ((-3.8, 3.0, 0.3), mat_coral_purple, (0.14, 0.11, 0.35)),
    ((4.8, 2.6, 0.35), mat_coral_pink, (0.2, 0.15, 0.5)),
    ((5.1, 2.9, 0.25), mat_coral_purple, (0.12, 0.1, 0.3)),
]
for pos, mat, sc in corals:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=1, location=pos)
    c = bpy.context.active_object
    c.scale = sc
    c.data.materials.append(mat)

flowers = [
    ((3.4, 2.7, 0.18), mat_flower_yellow),
    ((3.7, 2.5, 0.15), mat_flower_pink),
    ((4.2, 2.6, 0.16), mat_flower_blue),
    ((4.5, 2.4, 0.14), mat_flower_pink),
    ((4.8, 2.7, 0.15), mat_flower_yellow),
]
for pos, mat in flowers:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.1, location=pos)
    f = bpy.context.active_object
    f.data.materials.append(mat)

# ============================================
# SKY FLOWERS
# ============================================
def make_sky_flower(loc, size=0.7):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=size*0.35, location=loc)
    center = bpy.context.active_object
    center.data.materials.append(mat_sky_flower)
    for j in range(5):
        angle = j * (2*math.pi/5)
        px = loc[0] + math.cos(angle) * size*0.45
        py = loc[1] + math.sin(angle) * size*0.15
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=5, radius=size*0.3, location=(px, py, loc[2]))
        p = bpy.context.active_object
        p.data.materials.append(mat_sky_flower)

make_sky_flower((-3.5, 1.5, 6.5), 0.8)
make_sky_flower((5.5, 1, 6), 0.6)
make_sky_flower((1.5, 2, 7.5), 0.55)
make_sky_flower((-6, 2, 5.5), 0.5)

# ============================================
# EXPORT
# ============================================
bpy.ops.object.select_all(action='SELECT')
export_path = "/home/ubuntu/kashmot2.github.io/models/bikini_bottom_scene.glb"
bpy.ops.export_scene.gltf(
    filepath=export_path,
    export_format='GLB',
    use_selection=True,
    export_materials='EXPORT'
)
print("✅ Exported vibrant Bikini Bottom scene!")
