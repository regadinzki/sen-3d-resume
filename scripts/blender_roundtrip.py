import bpy
from pathlib import Path

source = Path("public/models/me.glb")
output = Path("public/models/me_blender_roundtrip.glb")
if not source.exists():
    raise FileNotFoundError(source)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(source.resolve()))
print("IMPORTED_OBJECTS:", len(bpy.context.scene.objects))
if not bpy.context.scene.objects:
    raise RuntimeError("The GLB imported without scene objects")

bpy.ops.export_scene.gltf(filepath=str(output.resolve()), export_format="GLB")
if not output.exists() or output.stat().st_size < 1000:
    raise RuntimeError("Blender did not produce a valid GLB output")
print("EXPORTED:", output, output.stat().st_size)
