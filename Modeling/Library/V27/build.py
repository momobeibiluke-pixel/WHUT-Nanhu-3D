import bpy,os,sys,struct
sys.path.insert(0,os.getcwd())
from source9 import read
bpy.ops.wm.read_factory_settings(use_empty=True)
data={int(k.split('|')[0]):(k,c,v) for k,c,v in read()}
from changes import revise
from detail import D
import pickle
U=pickle.load(open('union.pkl','rb'))
from bronze import U2
U.update(U2)
from bronze import parts
with open('parts.tsv','w') as file:
 for i,(name,mat_id) in parts.items():
  data[i]=(f'{i}|South portal|{name}|Inside-Wood',data[mat_id][1],[])
  x,y,z=[(max(c)+min(c))/2 for c in zip(*D[i])]
  print(i,name,mat_id,x,z,y,sep='\t',file=file)
from recess import extra
U.update(extra)
from exterior import refine
refine(U)
from entry import refine_entry
refine_entry(U)
assert len(U[78])>0
targets={*D,2,5,10,102,93,66,77,*range(104,112)}
glass_ids={0,3,8,31,37,42,48,53,63,69,74,80,89,91,100}
def mat(i):
 if i in glass_ids and 'Nanhu shared glass' in bpy.data.materials:return bpy.data.materials['Nanhu shared glass']
 k,c,v=data[i];m=bpy.data.materials.new(k.split('|')[-1]);m.diffuse_color=(*[x**2.2 for x in c],1) 
 if 104<=i<=107:m.diffuse_color=(.185,.062,.03,1) if i==105 else (.049,.018,.012,1)
 if i in glass_ids or i==72:
  m.use_nodes=True
  bs=m.node_tree.nodes.get('Principled BSDF')
  if i==72:
   bs.inputs['Emission Color'].default_value=(1,.94,.82,1)
   bs.inputs['Emission Strength'].default_value=4.
  else:
   m.name="Nanhu shared glass"
   m.diffuse_color=(.77,.84,.86,.16)
   bs.inputs['Base Color'].default_value=(.88,.95,.98,1)
   bs.inputs['Roughness'].default_value=.08
   bs.inputs['Transmission Weight'].default_value=.96
   bs.inputs['IOR'].default_value=1.49
   bs.inputs['Alpha'].default_value=.16
 return m
out=open('shell.bin','wb')
groups={}
for i,(k,c,v) in data.items():
 v=D[i] if i in D else revise(i,v)
 if i in (2,5,10,66):continue
 if i==77:v=v[72:]
 if i in U:v=U[i]
 g=k.split('|')[1]
 if g not in groups:
  groups[g]=bpy.data.collections.new(g);bpy.context.scene.collection.children.link(groups[g])
 pts=[];faces=[];bottom=[]
 if i in targets and i not in U:
  j=b=0
  while j<len(v):
   a=v[j:j+30];j+=30
   if i==102 and a[0][1]<-36.23 and abs(a[2][1]-a[0][1])>.0001:pass
   if i==102 and a[0]==data[103][2][b:b+1][0] if i==102 and b<len(data[103][2]) else False:
    a+=data[103][2][b:b+6];b+=6;bottom.append(len(faces)+5)
   else:a+=v[j:j+6];j+=6
   idx={p:n+len(pts) for n,p in enumerate(dict.fromkeys(a))}
   assert len(idx)==8,(k,j,b,len(idx))
   pts.extend(idx)
   for n in range(0,36,6):faces.append(tuple(idx[a[n+h]] for h in [0,1,2,5]))
  if i==102:assert b==4656
 else:
  pts=list(dict.fromkeys(v));idx={p:n for n,p in enumerate(pts)}
  faces=[tuple(idx[p] for p in v[j:j+3]) for j in range(0,len(v),3)]
 me=bpy.data.meshes.new(k);me.from_pydata(pts,[],faces);me.update()
 obj=bpy.data.objects.new(k,me);groups[g].objects.link(obj);me.materials.append(mat(i))
 if i in parts:
  obj.name=parts[i][0]
  center=sum((v.co for v in me.vertices),me.vertices[0].co.copy()*0)/len(me.vertices)
  for v in me.vertices:v.co-=center
  obj.location=center
 if bottom:
  me.materials.append(mat(103))
  for n in bottom:me.polygons[n].material_index=1
 if i not in targets and i not in U:continue
 if i not in U:mod=obj.modifiers.new('Estimated edge radius','BEVEL');mod.width=.009 if i>=104 or i in (15,67) else .015 if i in (6,7,65,67) else .002 if i in (63,64,68,69,70,71,72,74,75,79,80,81,82,83,90,93,99) else .045;mod.segments=1;mod.harden_normals=True
 if i==103:obj.name='South sign - 圖書館'
 if i==102:obj.name='Continuous white envelope'
 obj.select_set(True)
 m=obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;m.calc_loop_triangles()
 for slot in range(len(me.materials)):
  ar=[m.vertices[n].co for t in m.loop_triangles if t.material_index==slot for n in (list(t.vertices)[::-1] if i in U2 or i in (102,103) else t.vertices)]
  assert ar
  out.write(struct.pack('<ii',103 if slot else i,len(ar)))
  out.write(b''.join(struct.pack('<fff',x,z,y) for x,y,z in (v+obj.location for v in ar)))
out.close()
glass=[o for o in bpy.context.scene.objects if o.active_material and o.active_material.name=='Nanhu shared glass']
assert len(glass)==15
print('Shared material on',len(glass),'glass meshes')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('NanhuLibrary.blend'),compress=True)
bpy.ops.export_scene.fbx(filepath=os.path.abspath('Facade.fbx'),use_selection=True,bake_anim=False)








