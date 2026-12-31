"""Blender 5.2 background, run from project root. Build from V30, leave sources untouched."""
import sys,struct,json,math
from pathlib import Path
root=Path.cwd()
sys.path[:0]=[str(root/p) for p in ('Modeling/Library/V30','.git/v28deps','.git/v30deps')]
import bpy,bmesh,shapely as sh,manifold3d as md,numpy as np
from mathutils import Vector
from audit import objects as O,audit
out=root/'Modeling/Library/V32';report=root/'Reviews/2026-12-28/Library-V30'

raw=json.loads((report/'before-boxes.json').read_text())
B={int(i):v for i,v in raw.items()}
changed=set()
def update(i,vs,faces):
 o=O[i];m=bpy.data.meshes.new('Library32_'+str(i))
 for mat in o.data.materials:m.materials.append(mat)
 m.from_pydata(vs,[],faces);m.update()
 assert not m.validate(),i
 o.data=m;o.modifiers.clear();changed.add(i)
def edge(i,width,segments=2):
 m=O[i].modifiers.new('V32 radius','BEVEL');m.width=width;m.segments=segments;m.limit_method='ANGLE';m.angle_limit=.61;m.harden_normals=True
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
# Dimensions in metres, Blender Z up. Work in the original library frame.
demo='--sample' in sys.argv
parts={}
def mesh(i):
 m=O[i].data
 m.calc_loop_triangles()
 return M(md.Mesh(np.array([tuple(v.co) for v in m.vertices],dtype=np.float32),np.array([tuple(f.vertices) for f in m.loop_triangles],dtype=np.uint32)))
def block(*q):return box(q)
def replace(i,u,r=0):
 solid(i,u,r)
 print('replaced',i,len(O[i].data.polygons))
def grouped(i,groups,r):
 parts[i]=groups
 replace(i,union(groups.values()),r)
# Narrow bearing shoes. Check the actual underside for each footprint.
feet=[box(B[22][0])]
for q in B[22][1:]:
 x,y,z,X,Y,Z=q
 if abs(x-2.29)<.001:x+=.065;X+=.065
 sign=O[103].evaluated_get(bpy.context.evaluated_depsgraph_get())
 for u in (x-.006,(x+X)/2,X+.006):
  for v in (y-.007,(y+Y)/2,Y+.007):
   hit,co,_,_=sign.ray_cast(Vector((u,v,5.9)),Vector((0,0,1)))
   assert hit and abs(co.z-Z)<.0001,(u,v,co.z,Z)
 feet.extend([block(x-.022,y-.023,z,X+.022,Y+.023,z+.014),
              block(x+.016,y+.016,z+.014,X-.016,Y-.016,Z-.012),
              block(x-.006,y-.007,Z-.012,X+.006,Y+.007,Z)])
replace(22,union(feet),.002)
# The standing bronze rim retains its exact 22 mm recess.
O[103].modifiers.clear();edge(103,.003,2);changed.add(103)
# A recessed joint below the tread lip, continuous across the run.
stairs=mesh(13)
cuts=[]
for x,y,z,X,Y,Z in B[13][:-1]:
 cuts.append(block(x-.01,y-.002,Z-.042,X+.01,y+.011,Z-.033))
replace(13,stairs-union(cuts),.002)
# Overhead track extends beyond both open leaves. Recessed sill sits flush with mat.
track=block(-6.005,-27.124,8.993,6.005,-26.892,9.109)-block(-5.99,-27.06,8.98,5.99,-26.972,9.026)
sill=block(-5.99,-27.125,6.024,5.99,-26.922,6.04)
for y in [-27.063,-26.988]:sill=sill-block(-6,y,6.035,6,y+.009,6.05)
replace(71,union([mesh(71),track,sill]),.001)
replace(73,mesh(73)-block(-5.99,-27.125,6,5.99,-26.922,6.06),.001)
# Door assemblies are exported both as closed geometry and complete moving halves.
frames={};panes={};pulls={}
static=[box(q) for q in B[68][19:]]
for q in B[68][:7:6]:
 x,y,z,X,Y,Z=q
 static.append(block(x,-26.921,6.036,X,-26.90,8.976))
frames[2]=union(static)
panes[2]=union(box(q) for q in B[69] if q[5]>9)
for j in [0,1]:
 a=[];g=[];p=[]
 def mirror(m):return m.mirror((1,0,0)) if j==0 else m
 for k in range(3):
  lo=k+(.003 if not k else .002);hi=k+.998
  for x,X in [(lo,lo+.017),(hi-.017,hi)]:
   a.extend([block(x,-27.049,6.049,X,-26.989,8.99),block(x+.003,-27.054,6.051,X-.003,-27.049,8.988)])
  for z,Z in [(6.049,6.102),(8.937,8.99)]:
   a.append(block(lo,-27.045,z,hi,-26.993,Z))
  for hanger in [lo+.12,hi-.145]:
   a.append(block(hanger,-27.04,8.99,hanger+.025,-26.998,9.026))
  g.append(block(lo+.017,-27.03,6.102,hi-.017,-27.008,8.937))
  for x in [lo+.018,hi-.181]:
   for z in [6.051,8.939]:
    p.append(block(x,-27.052,z,x+.163,-27.045,z+.049))
 for x in [.075,1.925,2.075]:
  for y in [-27.129,-26.938]:
   p.append(M.cylinder(1.16,.016,.016,28).translate((x,y,6.82)))
  for z in [6.925,7.895]:
   for y,Y in [(-27.129,-27.03),(-27.008,-26.938)]:
    p.append(M.cylinder(Y-y,.011,.011,12).rotate((-90,0,0)).translate((x,y,z)))
    p.append(M.cylinder(.005,.024,.024,16).rotate((-90,0,0)).translate((x,Y-.005 if y< -27.03 else y,z)))
 frames[j]=mirror(union(a));panes[j]=mirror(union(g));pulls[j]=mirror(union(p))
grouped(68,frames,.0015);grouped(69,panes,0);grouped(70,pulls,.0008)
# Pressure plate over a narrower spine and two glazing stops.
caps=[]
for x,y,z,X,Y,Z in B[64]:
 if not (5.99<=z<11.4 and Z-z>.6 and X-x<.08):continue
 if y== -26.9 and abs(x)<13 and (abs(x)>3.05 or z>=9):
  bottom=max(z,9.12 if abs(x)<6.01 else z)
 elif not demo and y== -32.82:bottom=z
 else:continue
 top=min(Z,11.4)
 if top-bottom<.01:continue
 c=(x+X)/2
 caps.extend([block(c-.014,y-.011,bottom,c+.014,y+.001,top),block(c-.027,y-.02,bottom,c+.027,y-.01,top)])
 for l,r in [(x-.01,x+.001),(X-.001,X+.01)]:
  caps.append(block(l,y+.042,bottom,r,y+.059,top))
replace(64,mesh(64)+union(caps))
# Picture-frame edges on the carved beam ends, no added ornament.
replace(113,boxes(113),.003)
if not demo:
 collars=[]
 for x,y,z,X,Y,Z in B[30]:
  if z!=6 or Z-z<.8:continue
  collars.append(block(x-.018,y-.018,z,X+.018,Y+.018,z+.027))
 replace(30,mesh(30)+union(collars))
 # A narrow recessed termination where the wood cladding meets the soffit.
 post=mesh(65);reveal=[]
 for x,y,z,X,Y,Z in B[65]:
  if y!= -35.1:continue
  reveal.extend([block(x-.01,y-.01,Z-.038,X+.01,y+.012,Z-.027),
     block(x-.01,y,Z-.038,x+.012,-32.75,Z-.027),block(X-.012,y,Z-.038,X+.01,-32.75,Z-.027)])
 replace(65,post-union(reveal),.003)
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
 for i,groups in parts.items():
  original=O[i].data
  for j,u in groups.items():
   m=u.simplify(.000005).to_mesh()
   tmp=bpy.data.meshes.new('part')
   tmp.from_pydata(m.vert_properties[:,:3].tolist(),[],m.tri_verts.tolist())
   tmp.materials.append(original.materials[0]);O[i].data=tmp
   bpy.context.view_layer.update();write(stream,i*10+j,O[i])
   O[i].data=original;bpy.data.meshes.remove(tmp)
bpy.context.view_layer.update()
print('V32',sorted(changed))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'NanhuLibrary.blend'),compress=True)
