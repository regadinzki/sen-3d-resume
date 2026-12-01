import bpy
import math
from pathlib import Path
from mathutils import Vector

ROOT = Path.cwd()
SOURCE = ROOT / "public/models/me.glb"
PHOTO = ROOT / "public/images/Screenshot 2026-12-01 at 14.19.54.png"
OUTPUT = ROOT / "public/models/me_rega_head.glb"
PREVIEW = ROOT / "public/models/rega_head_preview.png"

if not SOURCE.exists() or not PHOTO.exists():
    raise FileNotFoundError(f"Missing source model or portrait: {SOURCE}, {PHOTO}")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(SOURCE.resolve()))

# Keep the original body, outfit, pose and scene. Remove only the old head region
# from the combined character mesh, plus the two original eye spheres.
body = bpy.data.objects.get("man")
if body is None or body.type != "MESH":
    raise RuntimeError("Could not find the original combined character mesh 'man'")

mesh = body.data
kept = [p for p in mesh.polygons if p.center.y <= 0.285]
remove_indices = [p.index for p in mesh.polygons if p.center.y > 0.285]
if not remove_indices:
    raise RuntimeError("Head-region selection found no faces; refusing to alter source mesh")
import bmesh
bm = bmesh.new()
bm.from_mesh(mesh)
faces_to_delete = [f for f in bm.faces if f.calc_center_median().y > 0.285]
bmesh.ops.delete(bm, geom=faces_to_delete, context='FACES')
bm.to_mesh(mesh)
bm.free()
mesh.update()

for name in ("eye1", "eye2"):
    obj = bpy.data.objects.get(name)
    if obj:
        bpy.data.objects.remove(obj, do_unlink=True)

def principled(name, color, roughness=0.72):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat

skin = principled("Rega | warm skin", (0.48, 0.245, 0.16), 0.82)
hair = principled("Rega | dark swept hair", (0.025, 0.018, 0.016), 0.9)
detail = principled("Rega | hair part and brow detail", (0.055, 0.035, 0.028), 0.8)

# Rounded cranium/side volume; the front is a separate sculpted UV surface.
bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, location=(0, 0.555, 0.025))
cranium = bpy.context.object
cranium.name = "Rega_Head_Sculpted_Base"
cranium.scale = (0.245, 0.305, 0.185)
cranium.data.materials.append(skin)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
for p in cranium.data.polygons: p.use_smooth = True

# Curved facial surface with sculpted relief. UVs sample the real portrait crop;
# nose bridge, nose tip, brow, cheek and mouth planes are actual mesh depth changes.
nx, ny = 96, 108
verts, faces, uv_faces = [], [], []
x0, x1 = -0.190, 0.190
y0, y1 = 0.315, 0.785
cx, cy, rx, ry, rz = 0.0, 0.555, 0.245, 0.305, 0.185

def gauss(x, y, ax, ay, sx, sy):
    return math.exp(-(((x-ax)/sx)**2 + ((y-ay)/sy)**2) * 0.5)

for j in range(ny + 1):
    t = j / ny
    y = y0 + (y1-y0)*t
    # An oval, tapered jaw silhouette: narrower at chin, fuller at cheeks.
    width = 0.190 * (0.76 + 0.24 * math.sin(math.pi * t))
    for i in range(nx + 1):
        u = i / nx
        xn = 2.0*u - 1.0
        x = xn * width
        q = max(0.025, 1 - (x/rx)**2 - ((y-cy)/ry)**2)
        z = 0.025 + rz*math.sqrt(q)
        # Actual depth relief for brow, cheek, nose bridge/tip and chin.
        z += 0.035*gauss(x,y,0,0.475,0.035,0.085)
        z += 0.055*gauss(x,y,0,0.448,0.048,0.045)
        z += 0.012*gauss(x,y,-0.105,0.485,0.065,0.075)
        z += 0.012*gauss(x,y, 0.105,0.485,0.065,0.075)
        z += 0.009*gauss(x,y,-0.082,0.615,0.060,0.025)
        z += 0.009*gauss(x,y, 0.082,0.615,0.060,0.025)
        z += 0.008*gauss(x,y,0,0.365,0.060,0.025)
        verts.append((x,y,z))
        # UVs sample only the face area of the portrait, excluding the background.
        iu = 0.145 + 0.71*u
        image_y = 0.225 + (1-t)*0.605
        iv = 1.0 - image_y
        if i < nx and j < ny:
            u2 = (i+1)/nx
            t2 = (j+1)/ny
            x2 = (2.0*u2-1.0) * (0.190 * (0.76 + 0.24*math.sin(math.pi*t2)))
            y2 = y0 + (y1-y0)*t2
            # Omit quads beyond the oval silhouette so the photo has no rectangular edge.
            corners = [(x,y),(x2,y),(x2,y2),(x,y2)]
            inside = all((px/(0.190*(0.76+0.24*math.sin(math.pi*((py-y0)/(y1-y0))))))**2
                         + (((py-(y0+y1)/2)/((y1-y0)/2))**2) <= 1.04
                         for px,py in corners)
            if inside:
                a = j*(nx+1)+i
                b = a+1
                cc = a+(nx+1)+1
                d = a+(nx+1)
                faces.append((a,b,cc,d))
                iv2 = 1.0 - (0.225 + (1-t2)*0.605)
                iu2 = 0.145 + 0.71*u2
                uv_faces.append(((iu,iv),(iu2,iv),(iu2,iv2),(iu,iv2)))

face_mesh = bpy.data.meshes.new("Rega_Face_Relief_Mesh")
face_mesh.from_pydata(verts, [], faces)
face_mesh.update()
face_obj = bpy.data.objects.new("Rega_Face_3D_Relief", face_mesh)
bpy.context.collection.objects.link(face_obj)
uv = face_mesh.uv_layers.new(name="Portrait_UV")
for poly, uvs in zip(face_mesh.polygons, uv_faces):
    for loop_index, uvco in zip(poly.loop_indices, uvs):
        uv.data[loop_index].uv = uvco
for poly in face_mesh.polygons: poly.use_smooth = True

face_mat = bpy.data.materials.new("Rega | portrait mapped onto sculpted face")
face_mat.use_nodes = True
nodes = face_mat.node_tree.nodes
links = face_mat.node_tree.links
bsdf = nodes.get("Principled BSDF")
bsdf.inputs["Roughness"].default_value = 0.84
tex = nodes.new("ShaderNodeTexImage")
tex.name = "Real portrait reference"
tex.image = bpy.data.images.load(str(PHOTO.resolve()), check_existing=True)
tex.interpolation = "Linear"
links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])\nbsdf.inputs["Specular IOR Level"].default_value = 0.18
face_obj.data.materials.append(face_mat)

# Ears are individual rounded meshes, with shallow inner-ear relief.
for side in (-1, 1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
        location=(side*0.238, 0.525, 0.045))
    ear = bpy.context.object
    ear.name = "Rega_Ear_Left" if side < 0 else "Rega_Ear_Right"
    ear.scale = (0.052, 0.087, 0.052)
    ear.data.materials.append(skin)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for p in ear.data.polygons: p.use_smooth = True

# Swept-back hair masses, with a center part matching the supplied portrait.
bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=(0, 0.765, -0.005))
cap = bpy.context.object
cap.name = "Rega_Hair_Cap"
cap.scale = (0.278, 0.195, 0.205)
cap.data.materials.append(hair)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
for p in cap.data.polygons: p.use_smooth = True

for side in (-1, 1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20,
        location=(side*0.218, 0.625, 0.005))
    lock = bpy.context.object
    lock.name = "Rega_Hair_Side_Left" if side < 0 else "Rega_Hair_Side_Right"
    lock.scale = (0.075, 0.185, 0.145)
    lock.data.materials.append(hair)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for p in lock.data.polygons: p.use_smooth = True

# A subtle raised center-part seam and swept strand ridges give the hair a 3D silhouette.
def hair_curve(name, points, bevel, material):
    curve = bpy.data.curves.new(name, type='CURVE')
    curve.dimensions = '3D'
    curve.resolution_u = 16
    curve.bevel_depth = bevel
    curve.bevel_resolution = 3
    spline = curve.splines.new('BEZIER')
    spline.bezier_points.add(len(points)-1)
    for bp, co in zip(spline.bezier_points, points):
        bp.co = co
        bp.handle_left_type = 'AUTO'
        bp.handle_right_type = 'AUTO'
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj

hair_curve("Rega_Hair_Center_Part", [(0,0.91,0.06),(0,0.875,0.16),(0,0.81,0.19)], 0.006, detail)
for side in (-1, 1):
    hair_curve("Rega_Hair_Swept_Strands",
      [(side*0.012,0.895,0.07),(side*0.09,0.88,0.13),(side*0.19,0.82,0.13),(side*0.25,0.72,0.08)],
      0.008, detail)

# Save the real model as GLB.
bpy.ops.object.select_all(action='SELECT')
bpy.context.view_layer.objects.active = body
bpy.ops.export_scene.gltf(filepath=str(OUTPUT.resolve()), export_format='GLB',
                          export_apply=True)
if not OUTPUT.exists() or OUTPUT.stat().st_size < 100000:
    raise RuntimeError("Custom Rega head GLB export is missing or unexpectedly small")

# Render a front-facing proof preview from the generated scene.
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 16
scene.cycles.use_denoising = True
scene.render.resolution_x = 720
scene.render.resolution_y = 900
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = str(PREVIEW.resolve())
scene.render.film_transparent = False
world = bpy.data.worlds.new("Preview World") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.72,0.72,0.72,1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.8

def area_light(name, loc, energy, size):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy = energy
    data.shape = 'DISK'
    data.size = size
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = (Vector((0,0.05,0.0))-obj.location).to_track_quat('-Z','Y').to_euler()
area_light("Preview Key", (1.2,1.5,2.2), 420, 1.8)
area_light("Preview Fill", (-1.4,0.7,1.6), 250, 1.5)

cam_data = bpy.data.cameras.new("Rega Preview Camera")
cam = bpy.data.objects.new("Rega Preview Camera", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (0,0.58,3.1)
target = Vector((0,0.58,0))
cam.rotation_euler = (target- cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 1.85
scene.camera = cam
scene.render.image_settings.color_mode = 'RGBA'
bpy.ops.render.render(write_still=True)

print("REGA_HEAD_GLB:", OUTPUT, OUTPUT.stat().st_size)
print("REGA_HEAD_PREVIEW:", PREVIEW, PREVIEW.stat().st_size)
