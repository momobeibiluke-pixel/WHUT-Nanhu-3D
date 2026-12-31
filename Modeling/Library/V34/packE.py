# Run Blender in background from the Poly Haven source directory.
import bpy,struct,os,sys
from pathlib import Path
out=Path(sys.argv[-1]);out.mkdir(exist_ok=True)
def export(o,key,ratio=1):
 if ratio<1:
  m=o.modifiers.new("Realtime","DECIMATE");m.ratio=ratio
 mesh=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 mesh.calc_loop_triangles()
 uv=mesh.uv_layers.active.data
 with (out/(key+'.bytes')).open('wb') as f:
  f.write(struct.pack('<i',len(mesh.materials)))
  for slot in range(len(mesh.materials)):
   points={};idx=[]
   for t in mesh.loop_triangles:
    if t.material_index!=slot:continue
    for l in reversed(t.loops):
     v=mesh.vertices[mesh.loops[l].vertex_index]
     a,b,c=v.co;d,e,g=v.normal
     data=struct.pack('<8f',a,c,b,d,g,e,*uv[l].uv)
     idx.append(points.setdefault(data,len(points)))
   f.write(struct.pack('<ii',len(points),len(idx)));f.write(b''.join(points));f.write(struct.pack('<%di'%len(idx),*idx))
   print(key,slot,len(points),len(idx)//3,flush=True)
 if ratio<1:o.modifiers.remove(m)
for k in ['island_tree_01','shrub_01','shrub_02','shrub_03','grass_medium_01','tree_small_02']:
 bpy.ops.wm.open_mainfile(filepath=os.path.abspath(k+'.blend'),load_ui=False,use_scripts=False)
 if k=='island_tree_01':export(bpy.data.objects[k+'_LOD1'],'island',.063)
 elif k=='tree_small_02':
  o=bpy.data.objects[k+'_LOD1']
  export(o,'canopy',.09)
 else:
  obs=[o for o in bpy.data.objects if o.type=='MESH' and o.name.endswith('LOD2' if k=='shrub_01' else 'LOD0') and ('small' in o.name if k.startswith('grass') else True)]
  for j,o in enumerate(obs[:2]):export(o,k+str(j),.36 if k=='shrub_02' else 1)
