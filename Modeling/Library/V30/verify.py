import bpy,sys,bmesh
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()/'Modeling/Library/V30'))
from audit import objects as O
dg=bpy.context.evaluated_depsgraph_get()
s=O[103].evaluated_get(dg)
planes=sorted({round((s.matrix_world@f.center).y,4) for f in s.data.polygons if f.normal.y<-.99999})
print('SIGN',planes)
assert planes==[-40.655,-40.633]
errors=[]
for i,o in O.items():
 if i in (19,20,97,98,115,116):continue
 m=o.evaluated_get(dg).data
 bm=bmesh.new();bm.from_mesh(m)
 n=sum(not e.is_contiguous for e in bm.edges)
 if n or bm.calc_volume(signed=True)<=0:errors.append((i,n))
 bm.free()
print('EVALUATED',len(O)-6,errors)
shell=O[102].evaluated_get(dg)
for i in range(201,218):
 o=O[i];p=sum([o.matrix_world@v.co for v in o.data.vertices],Vector())/len(o.data.vertices)
 z=max((o.matrix_world@v.co).z for v in o.data.vertices)
 hit,v,normal,_=shell.ray_cast(shell.matrix_world.inverted()@p,Vector((0,0,1)))
 assert hit and abs((shell.matrix_world@v).z-z)<.0001,(i,z,v)
print('17 contacts checked')
assert not errors
import csv
base=Path("Reviews/2026-12-28/Library-V30")
a,b=[{int(r['id']):r for r in csv.DictReader((base/(phase+'.csv')).open())} for phase in ['before','after']]
assert a.keys()==b.keys()==O.keys()
for i in [102,103]:
 for k in ('x0','x1','y0','y1','z0','z1'):
  if (i,k)!=(103,'y0'):assert a[i][k]==b[i][k]
for i,row in b.items():
 assert int(row['duplicateFaces'])==0
 if i not in (19,20,97,98,115,116):assert int(row['nonmanifoldEdges'])==0
print('Envelope, sign extents and topology verified')
