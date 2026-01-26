"""
Render a preview of the Bikini Bottom scene
"""
import bpy
import os

# Load the GLB file
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

bpy.ops.import_scene.gltf(filepath="/home/ubuntu/kashmot2.github.io/models/bikini_bottom_scene.glb")

# Set up render settings
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 1200
scene.render.resolution_y = 675
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'

# Set up camera if not present
if not scene.camera:
    bpy.ops.object.camera_add(location=(0, -10, 5))
    cam = bpy.context.active_object
    cam.rotation_euler = (1.2, 0, 0)
    scene.camera = cam

# Adjust camera
scene.camera.location = (0, -12, 6)
scene.camera.rotation_euler = (1.1, 0, 0)

# World background
world = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs["Color"].default_value = (0.18, 0.65, 0.77, 1.0)

# Render
output_path = "/tmp/bikini_bottom_preview.png"
scene.render.filepath = output_path
bpy.ops.render.render(write_still=True)

print(f"✅ Rendered preview to: {output_path}")
