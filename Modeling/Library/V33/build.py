"""Blender 5.2 background, run from project root. Build from previous accepted blend, leave sources untouched."""
import sys,struct,json,math
from pathlib import Path
root=Path.cwd()
sys.path[:0]=[str(root/p) for p in ('Modeling/Library/V30','../WHUT-Nanhu-3D/.git/v28deps','../WHUT-Nanhu-3D/.git/v30deps','.git/v28deps','.git/v30deps')]
import bpy,bmesh,shapely as sh,manifold3d as md,numpy as np
from mathutils import Vector
from audit import objects as O,audit
out=root/'Modeling/Library/V32';report=root/'Reviews/2026-12-28/Library-V30'

raw=json.loads((report/'before-boxes.json').read_text())
B={int(i):v for i,v in raw.items()}
changed=set()
def update(i,vs,faces):
 o=O[i];m=bpy.data.meshes.new('Library33_'+str(i))
 for mat in o.data.materials:m.materials.append(mat)
 m.from_pydata(vs,[],faces);m.update()
 assert not m.validate(),i
 o.data=m;o.modifiers.clear();changed.add(i)
def edge(i,width,segments=2):
 m=O[i].modifiers.new('V33 radius','BEVEL');m.width=width;m.segments=segments;m.limit_method='ANGLE';m.angle_limit=.61;m.harden_normals=True
M=md.Manifold
def box(q):
 a,b,c,d,e,f=q
 assert min(d-a,e-b,f-c)>0,q
 return M.cube((d-a,e-b,f-c)).translate((a,b,c))
def union(items):return M.batch_boolean(list(items),md.OpType.Add)
def boxes(i):return union(box(q) for q in B[i])
def solid(i,u,r=0):
 u=u.simplify(.000005)
 assert u.status()==md.Error.NoError and u.volume()>0,(i,u.status())
 m=u.to_mesh()
 update(i,m.vert_properties[:,:3].tolist(),m.tri_verts.tolist())
 if r:edge(i,r,1)
def mesh(i):
 m=O[i].data
 m.calc_loop_triangles()
 return M(md.Mesh(np.array([tuple(v.co) for v in m.vertices],dtype=np.float32),np.array([tuple(f.vertices) for f in m.loop_triangles],dtype=np.uint32)))
def block(*q):return box(q)
def replace(i,u,r=0):
 solid(i,u,r)
 print('replaced',i,len(O[i].data.polygons))

stage=sys.argv[sys.argv.index('--')+1]
demo='--sample' in sys.argv
out=root/'Modeling/Library/V33'
R=root/'Reviews/2026-12-28/Library-V33'/stage
R.mkdir(parents=True,exist_ok=True)
def mirror(x,a,y,b,z,Z,side):
 x,X=sorted([x*side,a*side]);return block(x,y,z,X,b,Z)
def bounds(i):
 v=np.array([O[i].matrix_world@p.co for p in O[i].data.vertices])
 return np.r_[v.min(0),v.max(0)].round(5).tolist()
old={i:bounds(i) for i in O}
exec(compile((out/(stage+'.py')).read_text(encoding="utf-8"),stage+'.py','exec'))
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
print('V33',stage,sorted(changed))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'NanhuLibrary.blend'),compress=True)
