"""Run with Python, CadQuery and trimesh. Supply a fresh output directory."""
import sys
from pathlib import Path
import cadquery as cq
import trimesh

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)
body = cq.Workplane("XY").box(80, 50, 30).cut(
    cq.Workplane("XY").box(76, 46, 30).translate((0, 0, 2)))
step, stl = out / "case.step", out / "case.stl"
cq.exporters.export(body, str(step))
cq.exporters.export(body, str(stl))
solid = cq.importers.importStep(str(step)).val()
bb = solid.BoundingBox()
mesh = trimesh.load_mesh(str(stl))
if not solid.isValid() or len(solid.Solids()) != 1 or not mesh.is_volume:
    raise ValueError("Invalid solid or mesh")
for dims, volume in [((bb.xlen, bb.ylen, bb.zlen), solid.Volume()),
                     (mesh.extents, mesh.volume)]:
    if max(abs(a-b) for a,b in zip(dims,(80,50,30))) > 0.01:
        raise ValueError(dims)
    if abs(volume - (80*50*30 - 76*46*28)) > 1:
        raise ValueError(volume)
(out / "bom.csv").write_text("编号,名称,尺寸mm,壁厚mm,数量,单价,币种\n1,测试盒,80x50x30,2,1,,\n", encoding="utf-8-sig")
print("PASS STEP + STL 80x50x30 mm, 22112 mm^3", out)
