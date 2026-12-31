"""Blender 5.2 background, run from project root. Build from V28, leave sources untouched."""
import sys,struct,json,math
from pathlib import Path
root=Path.cwd()
sys.path[:0]=[str(root/p) for p in ('Modeling/Library/V30','.git/v28deps','.git/v30deps')]
import bpy,bmesh,shapely as sh,manifold3d as md,numpy as np
from mathutils import Vector
from audit import objects as O,audit
out=root/'Modeling/Library/V30';report=root/'Reviews/2026-12-28/Library-V30'
audit(O,str(report/'before'))
raw=json.loads((report/'before-boxes.json').read_text())
B={int(i):v for i,v in raw.items()}
changed=set()
def update(i,vs,faces):
 o=O[i];m=bpy.data.meshes.new('Library30_'+str(i))
 for mat in o.data.materials:m.materials.append(mat)
 m.from_pydata(vs,[],faces);m.update()
 assert not m.validate(),i
 o.data=m;o.modifiers.clear();changed.add(i)
def edge(i,width,segments=2):
 m=O[i].modifiers.new('V30 radius','BEVEL');m.width=width;m.segments=segments;m.limit_method='ANGLE';m.angle_limit=.61;m.harden_normals=True
def sign(depth=.022):
 # Keep the old front of the raised perimeter and all x/z boundaries.
 m=O[103].data
 front=sh.union_all([sh.Polygon([(m.vertices[j].co.x,m.vertices[j].co.z) for j in f.vertices]) for f in m.polygons if f.normal.y<-.999])
 inner=front.buffer(-.033,join_style='mitre',mitre_limit=2)
 assert front.is_valid and inner.is_valid and inner.area>front.area*.5
 vs={};faces=[];ids=[]
 def face(pts,s):
  faces.append(tuple(vs.setdefault(tuple(round(c,6) for c in p),len(vs)) for p in pts));ids.append(s)
 def fill(shape,y,slot):
  for tri in sh.get_parts(sh.constrained_delaunay_triangles(shape)):
   face([(x,y,z) for x,z in list(tri.exterior.coords)[:3]],slot)
 def wall(shape,a,b):
  for p in sh.get_parts(shape):
   for ring in [p.exterior,*p.interiors]:
    for (x,z),(u,v) in zip(ring.coords,list(ring.coords)[1:]):face([(x,a,z),(u,a,v),(u,b,v),(x,b,z)],0)
 rim=-40.655;inside=rim+depth
 fill(front,-40.345,0);wall(front,-40.345,rim)
 fill(front.difference(inner),rim,0);wall(inner,rim,inside);fill(inner,inside,1)
 update(103,list(vs),faces);m=O[103].data
 for f,s in zip(m.polygons,ids):f.material_index=s
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 assert all(e.is_manifold for e in bm.edges)
 bm.to_mesh(m);bm.free();edge(103,.005,2)
 print('inscription',front.area,inner.area,inside-rim)
sign()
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
def plate(i):
 m=O[i].data;v=np.array([x.co[:] for x in m.vertices]).round(5)
 layers={}
 for f in m.polygons:
  if f.normal.z<-.9999:
   pts=v[list(f.vertices)];z=round(float(pts[0,2]),3)
   layers.setdefault(z,[]).append(sh.Polygon(pts[:,:2]))
 heights={1.25:-.605,2.55:1.25,2.614:2.55,3.85:2.55,3.914:3.85,5.1:3.85,5.164:5.1,6:5.1}
 solids=[]
 for z,polys in layers.items():
  shape=sh.union_all(polys,grid_size=.0001).simplify(.00005)
  base=heights[z] if i==26 else z-.29
  for area in sh.get_parts(shape):
   if area.area<.00001:continue
   area=sh.orient_polygons(area)
   rings=[list(r.coords)[:-1] for r in [area.exterior,*area.interiors]]
   solids.append(md.CrossSection(rings).extrude(z-base).translate((0,0,base)))
 if i==26:solids.append(box((47.83,-24.4,.01,50.86,23.32,1.25)))
 return union(solids)
# Remove buried riser faces, stop landing at finished floor; retain stair pitch.
B[13][-1][5]=6.
for q in B[13]:q[2]=-.605
B[77][0][2]=-.605
for q in B[14]:
 if q[2]==0:q[2]=-.605
steps=boxes(13)
plinth=boxes(77)
solid(77,plinth,.007)
terrace=plate(26)-steps-plinth
floors=plate(27)
roof=plate(32)
# Avoid coplanar overlapping paving where the terrace joins the main plate.
solid(13,steps,.004);solid(26,terrace-floors-boxes(14));solid(27,floors-steps);solid(32,roof)
# Terrace planting strips are thin top surfaces. Extrude only down to their
# respective supporting stones and trim against the actual stair footprint.
me=O[18].data;layers={}
for f in me.polygons:
 if abs(f.normal.z)>.999:
  z=round(f.center.z,3)
  if z not in (2.613,3.913,5.163):
   layers.setdefault(z,[]).append(sh.Polygon([me.vertices[i].co[:2] for i in f.vertices]))
sod=[]
for z,ps in layers.items():
 bottom={2.627:2.614,3.927:3.914,5.177:5.164}.get(z,z-.025)
 for g in sh.get_parts(sh.union_all(ps,grid_size=.0001).simplify(.00005)):
  g=sh.orient_polygons(g)
  if g.area<.000001:continue
  sod.append(md.CrossSection([list(r.coords)[:-1] for r in [g.exterior,*g.interiors]]).extrude(z-bottom).translate((0,0,bottom)))
solid(18,union(sod)-steps-plinth)

# South jamb and head: eliminate the double return by merging into the existing
# continuous white shell. Front and inside share one reveal and one shader.
m=O[102].data
outer=M(md.Mesh64(np.asarray([v.co[:] for v in m.vertices],dtype='float64'),np.asarray([p.vertices[:] for p in m.polygons],dtype='uint64')))
assert outer.status()==md.Error.NoError,outer.status()
B[28]=[q for q in B[28] if not(q[1]==-32.99 and q[4]==-26.74)]
# Four interior floor bands meet the ends of the columns. Cut only solid slab intersections.
solid(28,boxes(28)-floors-roof,.006)
extensions=[(-12.922,-32.476,25.44,12.922,-26.80,25.51)]
for s in (-1,1):
 x,X=sorted([12.922*s,13.27*s])
 extensions.append((x,-32.476,11.4,X,-26.8,25.51))
# Snap interface vertices to the source float coordinates before union.
def sync(v):
 return float(np.float32(v)) if abs(v) not in (32.476,) else v
outer=outer+union(box([sync(v) for v in q]) for q in extensions)
solid(102,outer)
# Keep top closing planes flush with actual soffits. Preserve old pivots.
for i in range(201,218):
 o=O[i]
 for v in o.data.vertices:
  if v.co.z>0:v.co.z=25.44-o.location.z
 changed.add(i)
for q in B[76]:
 if q[5]==20.98:q[5]=20.25
 if q[4]==36.63:q[4]=36.625
solid(76,boxes(76),.008)
# Section ends at glass, not inside it. Existing glazing defines the datum.
for q in B[65]:
 if q[1]==-35.1:q[4]=-32.76
 elif q[0]>38:q[0]=38.52
 elif q[3]<-38:q[3]=-38.52
solid(65,boxes(65),.009)
# Keep the two jamb returns centered directly under their new top edge.
for q in B[63]:
 if abs(q[0])>=12.96 and q[4]==-26.8:
  q[0],q[3]=sorted([math.copysign(x,q[0]) for x in [12.922,12.952]])
 if 25.44<q[5]<=25.52:q[5]=25.44
 if q[2]==25.436:q[2]=25.392
for q in B[64]:
 if 25.44<q[5]<=25.52:q[5]=25.44
 if q[2]==25.436:q[2]=25.392
 if q[2]==11.335 and q[5]==11.385:q[5]=11.4
 if q[5]==11.405:q[5]=11.4
 if q[1]<-27 and 12.88<abs(q[0])<13.05 and 12.88<abs(q[3])<13.05 and q[4]>-32.8:
  s=1 if q[0]>0 else -1;q[0]-=.048*s;q[3]-=.048*s
# Side frame roof datum and corner join. Leave asymmetric copper-screen openings intact.
for i in [3,8,4,9]:
 for q in B[i]:
  if q[2]<11.4:q[2]=11.4
  if q[5]>59:q[5]=59.4
  if i in (3,8):
   if q[1]==-32.43:q[1]=-32.325
   if q[4]==32.43:q[4]=32.365
for i in [0,100]:
 for q in B[i]:
  if q[0]<-38:q[0]=-38.63
  if q[3]>38:q[3]=38.63
for i in [1,101]:
 for q in B[i]:
  if q[3]>38:q[3]=38.63
  if q[0]<-38:q[0]=-38.63
# Remove repeated faces at horizontal transoms and handrail intersections.
for i in [0,3,4,8,9,14,25,43,49,50,52,56,57,58,59,61,62,63,64,71,74,75,79,85,91,92,93,94,100,104,108,112]:
 assert len(B[i])*(6 if len(O[i].data.polygons[0].vertices)==4 else 12)==len(O[i].data.polygons)
 u=boxes(i)
 if i in (63,64):u=u-outer-boxes(65)
 if i==14:u=u-steps
 if i==25:u=u-steps
 if i in (74,75):u=u-boxes(76)
 if i==94:u=u-roof
 solid(i,u,.002 if i in (79,104,108) else .005 if i in (14,112) else 0)
# Preserve every prism, including sections with <0.1 mm variation at their ends.
for i in [1,101,30,36,41,46,90,34,39]:
 m=O[i].data
 v=np.array([x.co[:] for x in m.vertices])
 f=list(m.polygons);n=6 if len(f[0].vertices)==4 else 12
 solids=[]
 for k in range(0,len(f),n):
  a=v[list({j for p in f[k:k+n] for j in p.vertices})]
  if len(a)!=8:continue
  l=a.min(0);h=a.max(0)
  if np.minimum(abs(a-l),abs(a-h)).max()<.0002:
   q=list(np.round(np.r_[l,h],4))
   if i in (1,101):
    if q[3]>38:q[3]=38.63
    if q[0]<-38:q[0]=-38.63
   solids.append(box(q))
  else:solids.append(M.hull_points(a))
 assert len(solids)*n==len(f),i
 solid(i,union(solids))
# Cap open-ended handrail sections and supports, retaining sloped axes.
for i in (29,33,35,38,40,44,51):
 bm=bmesh.new();bm.from_mesh(O[i].data)
 open_edges=[e for e in bm.edges if e.is_boundary]
 bmesh.ops.holes_fill(bm,edges=open_edges,sides=4)
 bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 assert not any(e.is_boundary for e in bm.edges),i
 bm.to_mesh(O[i].data);bm.free();changed.add(i)
# Re-extrude pierced side screens from their full source silhouette. The
# repeated tile boundaries are dissolved without filling the original apertures.
for i in (105,109):
 me=O[i].data
 x0=min(v.co.x for v in me.vertices);x1=max(v.co.x for v in me.vertices)
 polys=[]
 for f in me.polygons:
  if f.normal.x>.999:
   polys.append(sh.Polygon([me.vertices[j].co[1:] for j in f.vertices]))
 shape=sh.union_all(polys,grid_size=.00001).simplify(.00001)
 solids=[]
 for g in sh.get_parts(shape):
  g=sh.orient_polygons(g)
  if g.area<.000001:continue
  rings=[list(r.coords)[:-1] for r in [g.exterior,*g.interiors]]
  solids.append(md.CrossSection(rings).extrude(x1-x0).transform([[0,0,1,x0],[1,0,0,0],[0,1,0,0]]))
 solid(i,union(solids))

# Guard glazing was represented by opposing coplanar triangles. Give each
# original quad a centered 10 mm section without moving the rail axes.
for i in (31,37,42,48,53):
 old=O[i].data;vs=[];faces=[]
 for j in range(0,len(old.polygons),4):
  ff=old.polygons[j:j+4];a,b,c=ff[0].vertices
  d=next(t for t in ff[1].vertices if t not in [a,b,c])
  assert set([a,b,c,d])=={t for f in ff for t in f.vertices}
  points=[old.vertices[k].co for k in [a,b,c,d]]
  normal=ff[0].normal;offset=len(vs)
  vs.extend([tuple(p+normal*h) for h in [-.005,.005] for p in points])
  for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
   faces.append(tuple(k+offset for k in f))
 update(i,vs,faces);edge(i,.001,1)
# The two mint batches cut one box after triangle eight. Reassemble the
# contiguous triangle stream, split only between complete 12-triangle prisms.
pts=[tuple(O[i].data.vertices[j].co) for i in (87,88) for f in O[i].data.polygons for j in f.vertices]
assert len(pts)%36==0
prisms=[]
for k in range(0,len(pts),36):
 a=np.asarray(pts[k:k+36]).round(4);l=a.min(0);h=a.max(0)
 if np.minimum(abs(a-l),abs(a-h)).max()<.0002:prisms.append(box([*l,*h]))
 else:prisms.append(M.hull_points(a))
solid(87,union(prisms[:1667]));solid(88,union(prisms[1667:]))
# Close open clipped edges on the inner east screen using its original front.
me=O[99].data
fronts=[];panels=[]
for f in me.polygons:
 p=[me.vertices[j].co[:] for j in f.vertices]
 if min(x[0] for x in p)>33:
  if f.normal.x>.999:fronts.append(sh.Polygon([x[1:] for x in p]))
 else:panels.extend(p)
assert len(panels)%36==0
pieces=[]
for k in range(0,len(panels),36):
 a=np.asarray(panels[k:k+36]);pieces.append(M.hull_points(a))
for g in sh.get_parts(sh.union_all(fronts,grid_size=.00001).simplify(.00001)):
 g=sh.orient_polygons(g)
 if g.area<.000001:continue
 rings=[list(r.coords)[:-1] for r in [g.exterior,*g.interiors]]
 pieces.append(md.CrossSection(rings).extrude(.054).transform([[0,0,1,33.086],[1,0,0,0],[0,1,0,0]]))
solid(99,union(pieces))

# Legacy Blender solids used Unity winding. Correct their source orientation;
# these untouched meshes already face outward in the Unity baseline.
for i,o in O.items():
 if i in changed or i in (19,20,97,98,115,116):continue
 bm=bmesh.new();bm.from_mesh(o.data)
 if bm.calc_volume(signed=True)<0:
  bmesh.ops.reverse_faces(bm,faces=list(bm.faces));bm.to_mesh(o.data)
 bm.free()
assert sum(bool(o.active_material and o.active_material.name=='Nanhu shared glass') for o in O.values())==15
audit(O,str(report/'after'))
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
with (out/'mesh.bin').open('wb') as stream:
 for i in sorted(changed):
  o=O[i];m=o.evaluated_get(dg).data;m.calc_loop_triangles()
  stream.write(struct.pack('<ii',i,len(m.materials)))
  for j in range(len(m.materials)):
   pts=[o.matrix_world@m.vertices[t].co for f in m.loop_triangles if f.material_index==j for t in reversed(f.vertices)]
   assert pts,(i,j)
   stream.write(struct.pack('<i',len(pts)))
   stream.write(b''.join(struct.pack('<fff',x,z,y) for x,y,z in pts))
print('V30',sorted(changed))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'NanhuLibrary.blend'),compress=True)
