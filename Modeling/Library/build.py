# Rebuild the procedural elements on an in-memory copy of the current source.
from pathlib import Path
exec(Path('Modeling/Library/geometry.py').read_text(encoding='utf8'))
import csv,functools,collections
out=R=root/'Build/Library'
out.mkdir(parents=True,exist_ok=True)
stage='V1.0'
# Only the original 35 input solids are needed, not the previous building.
edits=json.loads((root/'Reviews/V1.0/geometry.json').read_text())
with np.load(source/'inputs.npz',allow_pickle=False) as seed:
 parents=set()
 for key,delta in edits.items():
  i=int(key)
  if delta['before'] is None:
   target=O.pop(i)
   if target.parent and 'outward_degrees' in target.parent: parents.add(target.parent)
   bpy.data.objects.remove(target,do_unlink=True)
  else:
   O[i].location=seed[key+'_location']
   if i!=103: update(i,seed[key+'_xyz'].tolist(),seed[key+'_faces'].tolist())
 for parent in parents:
  assert not parent.children
  bpy.data.objects.remove(parent,do_unlink=True)
changed.clear()
bpy.context.view_layer.update()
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
 O[i].data.name="Library35B_"+str(i)
def extent(x,y,z,X,Y,Z):
 return block(min(x,X),min(y,Y),min(z,Z),max(x,X),max(y,Y),max(z,Z))
def hull(points):
 return M.hull_points(np.array(points,dtype=np.float64))
H=[0,6,11.4,16.2,21,25.8,30.6,35.4,40.2,45,49.8,54.6]
baseparts=set(O)
def cast(x):return float(np.float32(x))
def stock(i):return W(i)
def many(i,fn):return union(q for q in W(i).decompose() if fn(q.bounding_box()))
def bore(x,y,lo,hi,r,n=16):return M.cylinder(hi-lo,r,r,n).translate((x,y,lo))
def cross(x,y,z,Y,r,n=16):return M.cylinder(Y-y,r,r,n).rotate((-90,0,0)).translate((x,y,z))
def piece(i,label,source,m,parent=None,org=(0,0,0),r=0):
 assert i not in O
 obj=bpy.data.objects.new(str(i)+'|'+label,bpy.data.meshes.new('V35B body'))
 O[source].users_collection[0].objects.link(obj)
 if parent:obj.parent=parent
 for mat in O[source].data.materials:obj.data.materials.append(mat)
 O[i]=obj
 replace(i,m.translate(tuple(-c for c in org)),r)
 O[i].data.name='Library35B_'+str(i)
def write_note(name,rows):
 with (R/name).open('w',encoding='utf-8-sig',newline='') as file:
  csv.writer(file,lineterminator='\n').writerows(rows)
for mod in ['white','stairs','doors','interior']:
 p=source/(mod+".py")
 if not p.exists():raise FileNotFoundError(p)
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

assert bounds(102)==old[102]
assert all(abs((bounds(103)[j+3]-bounds(103)[j])-(old[103][j+3]-old[103][j])) <.0001 for j in range(3))
for i in sorted(changed):
 assert all(e>0 for e in [len(O[i].data.polygons),len(O[i].data.vertices)])
(R/'geometry.json').write_text(json.dumps({i:dict(before=old.get(i),after=bounds(i),faces=len(O[i].data.polygons)) for i in sorted(changed)},indent=2))
print('Built',stage,sorted(changed))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'NanhuLibrary.blend'),compress=True)
