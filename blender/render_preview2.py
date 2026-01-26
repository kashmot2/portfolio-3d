"""
Render a better preview of the Bikini Bottom scene
"""
import bpy
import math

# Clear and reload
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

bpy.ops.import_scene.gltf(filepath="/home/ubuntu/kashmot2.github.io/models/bikini_bottom_scene.glb")

# Set up render
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 1400
scene.render.resolution_y = 800
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'

# Better camera position - front view, elevated
bpy.ops.object.camera_add(location=(0, -9, 4.5))
cam = bpy.context.active_object
cam.name = "PreviewCam"
cam.rotation_euler = (math.radians(75), 0, 0)
cam.data.lens = 35
scene.camera = cam

# World background - turquoise
world = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs["Color"].default_value = (0.18, 0.72, 0.80, 1.0)  # Turquoise

# Add better lighting
bpy.ops.object.light_add(type='SUN', location=(5, -5, 10))
sun = bpy.context.active_object
sun.data.energy = 4
sun.data.color = (1.0, 0.95, 0.85)
sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(20))

# Ambient fill
bpy.ops.object.light_add(type='AREA', location=(0, 0, 8))
area = bpy.context.active_object
area.data.energy = 200
area.data.color = (0.7, 0.9, 1.0)
area.data.size = 20

# Render
scene.render.filepath = "/tmp/bikini_preview_better.png"
bpy.ops.render.render(write_still=True)

print("✅ Rendered better preview!")
