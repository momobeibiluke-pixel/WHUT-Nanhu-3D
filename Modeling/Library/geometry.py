# Blender 5.2, coordinates X,Y in plan, Z up.
import sys,struct,json,math
from pathlib import Path
import bpy,bmesh,manifold3d as md,numpy as np
from mathutils import Vector
root=Path.cwd()
source=root/'Modeling/Library'
parts={x[1]:int(x[0]) for x in (l.split('\t') for l in (source/'parts.tsv').read_text().splitlines())}
parts.update({'Continuous white envelope':102,'South sign - 圖書館':103})
O={int(o.name.split('|')[0]) if '|' in o.name else parts[o.name]:o for o in bpy.context.scene.objects if o.type=='MESH'}
changed=set()
def update(i,vs,faces):
 o=O[i];m=bpy.data.meshes.new('Library_'+str(i))
 for mat in o.data.materials:m.materials.append(mat)
 m.from_pydata(vs,[],faces);m.update()
 assert not m.validate(),i
 o.data=m;o.modifiers.clear();changed.add(i)
def edge(i,width,segments=2):
 m=O[i].modifiers.new('Edge radius','BEVEL');m.width=width;m.segments=segments;m.limit_method='ANGLE';m.angle_limit=.61;m.harden_normals=True
M=md.Manifold
def box(q):
 a,b,c,d,e,f=q
 assert min(d-a,e-b,f-c)>0,q
 return M.cube((d-a,e-b,f-c)).translate((a,b,c))
def union(items):return M.batch_boolean(list(items),md.OpType.Add)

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
