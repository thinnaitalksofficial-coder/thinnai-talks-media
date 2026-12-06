"""2.5D parallax shot in Blender: painted background plane far, character cutout plane near, slow camera dolly.
Usage: python3 parallax.py bg.png fg.png out_dir seconds
"""
import sys, math, bpy
bg, fg, out, secs = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
FPS = 30
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "TEXTURE"
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = int(secs * FPS)
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = out + "/f_"

def plane(img, z, height):
    im = bpy.data.images.load(img)
    w = height * im.size[0] / im.size[1]
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, z))
    p = bpy.context.object; p.scale = (w, height, 1)
    m = bpy.data.materials.new("m"); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = im
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    p.data.materials.append(m)
    return p

plane(bg, -0.8, 9.0 * 12.8 / 12.0)  # far layer sized to line up with the near one at the start
plane(fg, 0.0, 9.0)     # cat, near
cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = "VERTICAL"; cam_d.angle = math.radians(40)
cam.rotation_euler = (0, 0, 0)
# slow dolly in and a small sideways drift: near layer moves more than far layer = depth
cam.location = (-0.3, 0.0, 12.0); cam.keyframe_insert("location", frame=sc.frame_start)
cam.location = (0.3, -0.1, 11.0); cam.keyframe_insert("location", frame=sc.frame_end)
for fc in cam.animation_data.action.fcurves if hasattr(cam.animation_data.action, "fcurves") else []:
    for k in fc.keyframe_points: k.interpolation = "BEZIER"
bpy.ops.render.render(animation=True)
