"""
SpongeBob Characters - Simplified stylized versions
"""
import bpy
import math
import os

def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for mat in bpy.data.materials:
        bpy.data.materials.remove(mat)

def create_mat(name, rgb, roughness=0.6):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*[c/255 for c in rgb], 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat

def export_char(name, path):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format='GLB',
        use_selection=True,
        export_materials='EXPORT'
    )
    print(f"✅ Exported {name}")

# ============================================
# SPONGEBOB
# ============================================
def make_spongebob():
    clear_scene()
    mat_yellow = create_mat("Yellow", (255, 230, 50))
    mat_brown = create_mat("Brown", (139, 90, 43))
    mat_white = create_mat("White", (255, 255, 255))
    mat_blue = create_mat("Blue", (60, 120, 200))
    mat_red = create_mat("Red", (200, 50, 50))
    mat_black = create_mat("Black", (20, 20, 20))
    
    # Body (rectangle sponge)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.6))
    body = bpy.context.active_object
    body.name = "Body"
    body.scale = (0.35, 0.2, 0.45)
    body.data.materials.append(mat_yellow)
    
    # Pants (brown)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.22))
    pants = bpy.context.active_object
    pants.scale = (0.36, 0.21, 0.12)
    pants.data.materials.append(mat_brown)
    
    # Shirt (white)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.38))
    shirt = bpy.context.active_object
    shirt.scale = (0.36, 0.21, 0.06)
    shirt.data.materials.append(mat_white)
    
    # Tie (red)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0.18, 0.4))
    tie = bpy.context.active_object
    tie.scale = (0.05, 0.03, 0.1)
    tie.data.materials.append(mat_red)
    
    # Eyes (two white spheres)
    for x in [-0.1, 0.1]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(x, 0.2, 0.75))
        eye = bpy.context.active_object
        eye.data.materials.append(mat_white)
        # Pupil
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(x, 0.28, 0.75))
        pupil = bpy.context.active_object
        pupil.data.materials.append(mat_blue)
    
    # Nose (yellow cylinder)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.15, location=(0, 0.25, 0.6))
    nose = bpy.context.active_object
    nose.rotation_euler = (math.radians(90), 0, 0)
    nose.data.materials.append(mat_yellow)
    
    # Legs (2 yellow cylinders)
    for x in [-0.12, 0.12]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.2, location=(x, 0, 0.05))
        leg = bpy.context.active_object
        leg.data.materials.append(mat_yellow)
    
    # Shoes (black)
    for x in [-0.12, 0.12]:
        bpy.ops.mesh.primitive_cube_add(location=(x, 0.02, -0.02))
        shoe = bpy.context.active_object
        shoe.scale = (0.06, 0.1, 0.04)
        shoe.data.materials.append(mat_black)
    
    export_char("SpongeBob", "/home/ubuntu/kashmot2.github.io/models/char_spongebob.glb")

# ============================================
# PATRICK
# ============================================
def make_patrick():
    clear_scene()
    mat_pink = create_mat("Pink", (255, 150, 180))
    mat_green = create_mat("Green", (100, 180, 100))
    mat_white = create_mat("White", (255, 255, 255))
    mat_black = create_mat("Black", (20, 20, 20))
    
    # Body (cone/star shape - simplified as cone)
    bpy.ops.mesh.primitive_cone_add(radius1=0.4, radius2=0.15, depth=0.9, location=(0, 0, 0.45))
    body = bpy.context.active_object
    body.data.materials.append(mat_pink)
    
    # Shorts (green)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.35, depth=0.25, location=(0, 0, 0.2))
    shorts = bpy.context.active_object
    shorts.data.materials.append(mat_green)
    
    # Eyes
    for x in [-0.1, 0.1]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, 0.12, 0.7))
        eye = bpy.context.active_object
        eye.data.materials.append(mat_white)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(x, 0.16, 0.7))
        pupil = bpy.context.active_object
        pupil.data.materials.append(mat_black)
    
    # Legs
    for x in [-0.15, 0.15]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.2, location=(x, 0, 0.05))
        leg = bpy.context.active_object
        leg.data.materials.append(mat_pink)
    
    export_char("Patrick", "/home/ubuntu/kashmot2.github.io/models/char_patrick.glb")

# ============================================
# SQUIDWARD
# ============================================
def make_squidward():
    clear_scene()
    mat_teal = create_mat("Teal", (100, 180, 180))
    mat_brown = create_mat("Brown", (139, 90, 60))
    mat_yellow = create_mat("Yellow", (220, 200, 100))
    mat_white = create_mat("White", (255, 255, 255))
    mat_red = create_mat("Red", (180, 60, 60))
    
    # Head (elongated oval)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(0, 0, 0.85))
    head = bpy.context.active_object
    head.scale = (1, 0.8, 1.4)
    head.data.materials.append(mat_teal)
    
    # Nose (long)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.3, location=(0, 0.25, 0.7))
    nose = bpy.context.active_object
    nose.rotation_euler = (math.radians(80), 0, 0)
    nose.data.materials.append(mat_teal)
    
    # Body (shirt)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.35, location=(0, 0, 0.4))
    body = bpy.context.active_object
    body.data.materials.append(mat_brown)
    
    # Eyes
    for x in [-0.08, 0.08]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, 0.18, 0.95))
        eye = bpy.context.active_object
        eye.data.materials.append(mat_yellow)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(x, 0.22, 0.95))
        pupil = bpy.context.active_object
        pupil.data.materials.append(mat_red)
    
    # Legs (4 tentacles)
    for i, x in enumerate([-0.12, -0.04, 0.04, 0.12]):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.3, location=(x, 0, 0.1))
        leg = bpy.context.active_object
        leg.data.materials.append(mat_teal)
    
    export_char("Squidward", "/home/ubuntu/kashmot2.github.io/models/char_squidward.glb")

# ============================================
# SANDY
# ============================================
def make_sandy():
    clear_scene()
    mat_brown = create_mat("Brown", (160, 110, 60))
    mat_white = create_mat("White", (240, 240, 250), 0.3)
    mat_purple = create_mat("Purple", (150, 100, 180))
    mat_black = create_mat("Black", (20, 20, 20))
    
    # Helmet (glass dome)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 0.8))
    helmet = bpy.context.active_object
    helmet.data.materials.append(mat_white)
    
    # Head inside (brown)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(0, 0, 0.8))
    head = bpy.context.active_object
    head.data.materials.append(mat_brown)
    
    # Body (suit - purple)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.4, location=(0, 0, 0.35))
    body = bpy.context.active_object
    body.data.materials.append(mat_purple)
    
    # Eyes
    for x in [-0.08, 0.08]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(x, 0.18, 0.85))
        eye = bpy.context.active_object
        eye.data.materials.append(mat_black)
    
    # Legs
    for x in [-0.1, 0.1]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.2, location=(x, 0, 0.08))
        leg = bpy.context.active_object
        leg.data.materials.append(mat_purple)
    
    # Tail
    bpy.ops.mesh.primitive_cone_add(radius1=0.08, depth=0.25, location=(0, -0.18, 0.35))
    tail = bpy.context.active_object
    tail.rotation_euler = (math.radians(-70), 0, 0)
    tail.data.materials.append(mat_brown)
    
    export_char("Sandy", "/home/ubuntu/kashmot2.github.io/models/char_sandy.glb")

# ============================================
# PLANKTON
# ============================================
def make_plankton():
    clear_scene()
    mat_green = create_mat("Green", (50, 120, 50))
    mat_red = create_mat("Red", (200, 50, 50))
    mat_black = create_mat("Black", (20, 20, 20))
    
    # Body (tiny oval)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15, location=(0, 0, 0.2))
    body = bpy.context.active_object
    body.scale = (0.6, 0.5, 1)
    body.data.materials.append(mat_green)
    
    # Eye (one big red eye)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(0, 0.1, 0.28))
    eye = bpy.context.active_object
    eye.data.materials.append(mat_red)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(0, 0.15, 0.28))
    pupil = bpy.context.active_object
    pupil.data.materials.append(mat_black)
    
    # Antennae
    for x in [-0.04, 0.04]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.01, depth=0.12, location=(x, 0, 0.38))
        ant = bpy.context.active_object
        ant.rotation_euler = (0, math.radians(20 if x > 0 else -20), 0)
        ant.data.materials.append(mat_green)
    
    # Legs
    for x in [-0.05, 0, 0.05]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=0.08, location=(x, 0, 0.06))
        leg = bpy.context.active_object
        leg.data.materials.append(mat_green)
    
    export_char("Plankton", "/home/ubuntu/kashmot2.github.io/models/char_plankton.glb")

# ============================================
# MR. KRABS
# ============================================
def make_mrkrabs():
    clear_scene()
    mat_red = create_mat("Red", (200, 50, 50))
    mat_white = create_mat("White", (255, 255, 255))
    mat_blue = create_mat("Blue", (60, 100, 180))
    mat_yellow = create_mat("Yellow", (255, 220, 100))
    mat_black = create_mat("Black", (20, 20, 20))
    
    # Body (wide oval)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 0.5))
    body = bpy.context.active_object
    body.scale = (1.2, 0.8, 1)
    body.data.materials.append(mat_red)
    
    # Belt
    bpy.ops.mesh.primitive_cylinder_add(radius=0.32, depth=0.08, location=(0, 0, 0.35))
    belt = bpy.context.active_object
    belt.data.materials.append(mat_black)
    
    # Eyes on stalks
    for x in [-0.15, 0.15]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=0.15, location=(x, 0.1, 0.75))
        stalk = bpy.context.active_object
        stalk.data.materials.append(mat_red)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, 0.1, 0.85))
        eye = bpy.context.active_object
        eye.data.materials.append(mat_yellow)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(x, 0.14, 0.85))
        pupil = bpy.context.active_object
        pupil.data.materials.append(mat_black)
    
    # Claws
    for x in [-0.4, 0.4]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(x, 0, 0.5))
        claw = bpy.context.active_object
        claw.scale = (1.3, 0.6, 0.8)
        claw.data.materials.append(mat_red)
    
    # Legs
    for x in [-0.15, 0, 0.15]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.25, location=(x, 0, 0.1))
        leg = bpy.context.active_object
        leg.data.materials.append(mat_red)
    
    export_char("MrKrabs", "/home/ubuntu/kashmot2.github.io/models/char_mrkrabs.glb")

# ============================================
# PEARL
# ============================================
def make_pearl():
    clear_scene()
    mat_pink = create_mat("Pink", (255, 180, 200))
    mat_white = create_mat("White", (255, 255, 255))
    mat_black = create_mat("Black", (20, 20, 20))
    mat_red = create_mat("Red", (220, 80, 100))
    
    # Body (large whale shape)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.4, location=(0, 0, 0.5))
    body = bpy.context.active_object
    body.scale = (0.8, 0.6, 1.2)
    body.data.materials.append(mat_pink)
    
    # Hair/bow (red)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.95))
    bow = bpy.context.active_object
    bow.scale = (0.2, 0.1, 0.08)
    bow.data.materials.append(mat_red)
    
    # Eyes
    for x in [-0.12, 0.12]:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(x, 0.25, 0.6))
        eye = bpy.context.active_object
        eye.data.materials.append(mat_white)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(x, 0.3, 0.6))
        pupil = bpy.context.active_object
        pupil.data.materials.append(mat_black)
    
    # Tail
    bpy.ops.mesh.primitive_cone_add(radius1=0.2, depth=0.3, location=(0, -0.3, 0.3))
    tail = bpy.context.active_object
    tail.rotation_euler = (math.radians(-90), 0, 0)
    tail.data.materials.append(mat_pink)
    
    export_char("Pearl", "/home/ubuntu/kashmot2.github.io/models/char_pearl.glb")

# Generate all characters
os.makedirs("/home/ubuntu/kashmot2.github.io/models", exist_ok=True)
make_spongebob()
make_patrick()
make_squidward()
make_sandy()
make_plankton()
make_mrkrabs()
make_pearl()
print("\n🎮 All 7 characters exported!")
