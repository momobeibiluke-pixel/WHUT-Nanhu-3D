"""Run from repository root in Blender 5.2. Requires Shapely 2.1."""
import bpy,bmesh,sys,math,struct,json,collections
from pathlib import Path
from mathutils import Vector
root=Path.cwd()
sys.path.insert(0,str(root/'.git/v28deps'))
import shapely as sh
out=root/'Modeling/Library/V28'
bpy.ops.wm.open_mainfile(filepath=str(root/'Modeling/Library/V27/NanhuLibrary.blend'),load_ui=False)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
parts={int(x[0]):x[1] for x in (l.split('\t') for l in (root/'Modeling/Library/V27/parts.tsv').read_text().splitlines())}
objs={int(o.name.split('|')[0]):o for o in sc.objects if o.name.split('|')[0].isdigit()}
objs.update({i:sc.objects[k] for i,k in parts.items()})
objs[103]=next(o for o in sc.objects if o.name.startswith('South sign'))
glass={0,3,8,31,37,42,48,53,63,69,74,80,89,91,100}
def validate():
 assert {i for i,o in objs.items() if o.active_material and o.active_material.name=='Nanhu shared glass'}==glass
 assert sum(bool(o.active_material and o.active_material.name=='Nanhu shared glass') for o in sc.objects)==15
validate()
def total():
 dg=bpy.context.evaluated_depsgraph_get()
 return sum(sum(len(f.vertices)-2 for f in o.evaluated_get(dg).data.polygons) for o in sc.objects if o.type=='MESH')
before=total()
palette={
 'Steel':('81523a',.23,.51),'Edge':('a26b47',.38,.45),'End':('533328',.24,.49),
 'Plinth':('c8bbaa',.02,.67),'Base':('978776',.02,.71),'Letter':('ead9bb',.16,.37),
 'Rim':('ad885f',.48,.39),'Lamp':('805440',.36,.4),'Joint':('533728',.26,.51)}
mats={}
for key,(rgb,metal,rough) in palette.items():
 m=bpy.data.materials.new('V28 '+key);m.diffuse_color=(*[(n/255)**2.2 for n in bytes.fromhex(rgb)],1)
 m.metallic=metal;m.roughness=rough;mats[key]=m
def finish(i,key,width,segments=2):
 o=objs[i];me=o.data
 me.materials.clear();me.materials.append(mats[key])
 bm=bmesh.new();bm.from_mesh(me)
 bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 assert bm.calc_volume(signed=True)>0
 bm.to_mesh(me);bm.free()
 o.modifiers.clear()
 if width:
  mod=o.modifiers.new('Edge radius','BEVEL');mod.width=width;mod.segments=segments;mod.limit_method='ANGLE'
  mod.angle_limit=.52;mod.harden_normals=True
# Rebuild the sign directly from its original front triangles. The outline, counters
# and back remain unchanged. The inner ivory face steps out from a brass reveal.
def sign():
 o=objs[103];me=o.data
 outline=sh.union_all([sh.Polygon([(me.vertices[j].co.x,me.vertices[j].co.z) for j in f.vertices]) for f in me.polygons if f.normal.y<-.999])
 assert outline.is_valid
 inner=outline.buffer(-.033,join_style='mitre',mitre_limit=2)
 assert inner.is_valid and inner.area>outline.area*.5
 faces=[];ids=[];vs={}
 def face(pts,slot):
  faces.append(tuple(vs.setdefault(tuple(round(c,6) for c in p),len(vs)) for p in pts));ids.append(slot)
 def fill(shape,y,slot):
  for tri in sh.get_parts(sh.constrained_delaunay_triangles(shape)):
   face([(x,y,z) for x,z in list(tri.exterior.coords)[:3]],slot)
 def wall(shape,a,b,slot):
  for p in sh.get_parts(shape):
   for ring in [p.exterior,*p.interiors]:
    for (x,z),(u,v) in zip(ring.coords,list(ring.coords)[1:]):
     face([(x,a,z),(u,a,v),(u,b,v),(x,b,z)],slot)
 fill(outline,-40.345,0);wall(outline,-40.345,-40.655,0)
 fill(outline.difference(inner),-40.655,0);wall(inner,-40.655,-40.699,0);fill(inner,-40.699,1)
 me=bpy.data.meshes.new('V28 inscription');me.from_pydata(list(vs),[],faces);me.update()
 o.data=me;finish(103,'Rim',.008)
 me.materials.append(mats['Letter'])
 for f,j in zip(me.polygons,ids):f.material_index=j
 bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges);bm.free()
sign()
# Remove the 20 mm overlap at the bottom of each upper return. Keep the
# underside medallions on the front half; shorten the posts under the rear half.
for i in parts:
 o=objs[i]
 for v in o.data.vertices:
  p=v.co+o.location
  if 221<=i<=244 and p.z>19.27:v.co.z=19.26-o.location.z
  if 261<=i<=276 or i in (251,252):
   v.co.x*=.741/.744
   if p.y<(-34.19 if i<260 else -35.07):v.co.y=(-34.194 if i<260 else -35.074)-o.location.y
 finish(i,'Steel',.018 if i<251 or i>=281 else .014,3)
for v in objs[112].data.vertices:
 if v.co.z>20 and v.co.y< -26.8 and abs(v.co.x)<12:
  x=(round(v.co.x/1.485-.5)+.5)*1.485
  v.co.x=x+(v.co.x-x)*.741/.744
  if v.co.y< -36:v.co.y=-36.344
# Seat each support flush under its individual glyph and land on the cap.
for v in objs[22].data.vertices:
 p=v.co
 if p.z>6:p.z=6.12 if 2.2<p.x<2.62 else 6.084
 elif p.z>5.9:p.z=5.99
 elif p.z>5.2:p.z=5.20
for i,key,r in [(112,'Steel',.014),(67,'End',.005),(113,'Edge',.004),(21,'Plinth',.022),(22,'Base',.012),(16,'Lamp',.011),(23,'Lamp',.009)]:
 finish(i,key,r)
# Recessed circumferential seam on the existing four tall posts. Split the
# cladding into lengths with an inset joint, no additional posts.
for i in range(241,245):
 o=objs[i];verts=[];faces=[];slots=[]
 rings=[(6,.3705),(10.52,.3705),(10.526,.361),(10.55,.361),(10.556,.3705),
        (15.078,.3705),(15.084,.361),(15.108,.361),(15.114,.3705),(19.26,.3705)]
 for j,(z,w) in enumerate(rings):
  verts.extend((x,y,z-o.location.z) for x,y in [(-w,-w),(w,-w),(w,w),(-w,w)])
  if j:
   for k in range(4):
    a=4*j+k;b=4*j+(k+1)%4
    faces.append((a-4,b-4,b,a));slots.append(int(j in (3,7)))
 faces.extend([(3,2,1,0),(36,37,38,39)]);slots.extend([0,0])
 me=bpy.data.meshes.new('Cladding');me.from_pydata(verts,[],faces);me.update();o.data=me
 finish(i,'Steel',.004);me.materials.append(mats['Joint'])
 for f,j in zip(me.polygons,slots):f.material_index=j
# Capture post-modifier geometry once. Blender XYZ to Unity XZY flips handedness.
validate()
# Local finish adjustments. Retain original geometry, material on door leaves,
# and the unchanged glass assignment.
for i,color in [(13,(.76,.735,.69)),(72,(1,.89,.72))]:
 m=objs[i].active_material.copy();objs[i].active_material=m
 m.name='V28 stair' if i==13 else 'V28 reveal'
 m.diffuse_color=(*[v**2.2 for v in color],1)
 if i==72:
  bs=m.node_tree.nodes.get('Principled BSDF')
  bs.inputs['Emission Color'].default_value=(1,.77,.50,1)
  bs.inputs['Emission Strength'].default_value=2.3
after=total()
manifest={}
with (out/'entry.bin').open('wb') as stream:
 for i in sorted([*parts,112,67,113,21,22,16,23,103]):
  o=objs[i];me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;me.calc_loop_triangles()
  slots=[m.name[4:] for m in me.materials]
  stream.write(struct.pack('<ii',i,len(slots)))
  manifest[i]=[o.name,slots,len(me.loop_triangles)]
  for j,s in enumerate(slots):
   pts=[o.matrix_world@me.vertices[n].co for f in me.loop_triangles if f.material_index==j for n in reversed(f.vertices)]
   assert pts
   rgb,metal,rough=palette[s]
   stream.write(struct.pack('<16s6sffi',s.encode(),rgb.encode(),metal,1-rough,len(pts)))
   stream.write(b''.join(struct.pack('<fff',x,z,y) for x,y,z in pts))
print('V28',before,after,len(manifest))
(out/'counts.json').write_text(json.dumps(dict(before=before,after=after,objects=manifest),indent=1,ensure_ascii=False),encoding='utf8')
sc.render.resolution_x=2400;sc.render.resolution_y=1500;sc.render.resolution_percentage=100
for name,p,t,f in [('front',(0,-117,1.65),(0,-34,23),46),('corner',(73,-104,1.65),(0,0,32),54),('sign',(-5.1,-53,1.65),(0,-40,7),42),('hall',(1.2,-35.5,7.65),(0,-26.8,9.5),58),('joint',(7,-41.8,7.65),(5,-34,16),68)]:
 d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);sc.collection.objects.link(o)
 o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 d.lens=36/(3.2*math.tan(math.radians(f/2)));d.clip_end=1200
 if name=='sign':sc.camera=o
bpy.ops.wm.save_as_mainfile(filepath=str(out/'NanhuLibrary.blend'),compress=True)
