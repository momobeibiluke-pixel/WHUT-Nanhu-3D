"""Build V35-A in background Blender from V34. Positions use Blender X,Y(plan),Z(height)."""
from pathlib import Path
exec(Path("Modeling/Library/V34/build.py").read_text().split("stage=sys.argv")[0])
import csv,functools,collections
out=root/"Modeling/Library/V35A"
R=root/"Reviews/2026-12-30/Library-V35A"
R.mkdir(parents=True,exist_ok=True)
stage="V35-A"
def mirror(x,a,y,b,z,Z,side):
 x,X=sorted([x*side,a*side]);return block(x,y,z,X,b,Z)
def bounds(i):
 v=np.array([O[i].matrix_world@p.co for p in O[i].data.vertices])
 return np.r_[v.min(0),v.max(0)].round(5).tolist()
old={i:bounds(i) for i in O}

def W(i):
 return mesh(i).translate(tuple(O[i].location))
def put(i,m,r=0):
 replace(i,m.translate(tuple(-x for x in O[i].location)),r)
 O[i].data.name="Library35A_"+str(i)
def extent(x,y,z,X,Y,Z):
 return block(min(x,X),min(y,Y),min(z,Z),max(x,X),max(y,Y),max(z,Z))
def hull(points):
 return M.hull_points(np.array(points,dtype=np.float64))
H=[0,6,11.4,16.2,21,25.8,30.6,35.4,40.2,45,49.8,54.6]
for mod in ["stair","court","secondary","portal","joints","screen","north"]:
 p=out/(mod+".py")
 if not p.exists():continue
 print("begin",mod,flush=True)
 exec(compile(p.read_text(encoding='utf-8-sig'),str(p),'exec'))
 print("done",mod,flush=True)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
def write(stream,i,o):
 m=o.evaluated_get(dg).data;m.calc_loop_triangles()
 bm=bmesh.new();bm.from_mesh(m)
 assert all(e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0,i
 bm.free()
 stream.write(struct.pack('<ii',i,len(m.materials)))
 for j in range(len(m.materials)):
  pts=[o.matrix_world@m.vertices[t].co for f in m.loop_triangles if f.material_index==j for t in reversed(f.vertices)]
  assert pts,(i,j)
  stream.write(struct.pack('<i',len(pts)))
  stream.write(b''.join(struct.pack('<fff',x,z,y) for x,y,z in pts))
with (out/'mesh.bin').open('wb') as stream:
 for i in sorted(changed):write(stream,i,O[i])

assert bounds(102)==old[102] and bounds(103)==old[103]
(R/'geometry.json').write_text(json.dumps({i:dict(before=old[i],after=bounds(i),faces=len(O[i].data.polygons)) for i in sorted(changed)},indent=2))
print('V35',stage,sorted(changed))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'NanhuLibrary.blend'),compress=True)
