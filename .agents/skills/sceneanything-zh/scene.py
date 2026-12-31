"""Run inside Blender in background mode."""
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
out = Path(args[0])
demo = len(args) == 1
if not demo and (args[1:] != ["read"] or not bpy.data.filepath):
    raise ValueError("Expected loaded .blend and read")
out.mkdir(parents=True, exist_ok=False)
if demo:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    for name, x, size in [("Desk", 0, 1), ("Box", 2, 0.25)]:
        bpy.ops.mesh.primitive_cube_add(size=size, location=(x, 0, 0))
        bpy.context.object.name = name
    file = str(out.resolve() / "demo.blend")
    bpy.ops.wm.save_as_mainfile(filepath=file)
    bpy.ops.wm.open_mainfile(filepath=file, use_scripts=False)

scene = bpy.context.scene
units = scene.unit_settings
factor = None if units.system == "NONE" else units.scale_length * 1000
rows = []
graph = bpy.context.evaluated_depsgraph_get()
for obj in scene.objects:
    if obj.type != "MESH":
        continue
    mesh = obj.evaluated_get(graph)
    if not mesh.data.vertices:
        continue
    points = [mesh.matrix_world @ Vector(p) for p in mesh.bound_box]
    dims = [max(a) - min(a) for a in zip(*points)]
    rows.append(dict(name=obj.name, size_bu=dims,
                     nominal_mm=[v * factor for v in dims] if factor else None))
if not rows:
    raise ValueError("No mesh objects")
if demo:
    assert {r["name"]: r["nominal_mm"] for r in rows} == {
        "Desk": [1000] * 3, "Box": [250] * 3}
report = dict(source=bpy.data.filepath, units=units.system, objects=rows)
(out / "scene.json").write_text(json.dumps(report, indent=2), encoding="utf8")
print("SCENE_OK", len(rows))
