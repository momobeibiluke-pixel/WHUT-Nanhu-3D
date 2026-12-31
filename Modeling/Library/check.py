"""Source-solid QA, relative to Library V4. Limit checks to changed meshes and their neighbours."""
from pathlib import Path
exec(Path('Modeling/Library/geometry.py').read_text(encoding='utf8'))
import csv,itertools,collections
evidence=root/'Reviews/V1.0'
r=root/'Build/Checks'
r.mkdir(parents=True,exist_ok=True)
if '--rebuilt' in sys.argv: evidence=root/'Build/Library'

changed=set(map(int,json.load(open(evidence/'geometry.json'))))
def W(i):
 o=O[i]; m=mesh(i)
 assert m.status()==md.Error.NoError and m.volume()>0,(i,m.status(),m.volume())
 return m.translate(tuple(o.matrix_world.to_translation()))
def export(name,data):
 with (r/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  csv.writer(f,lineterminator='\n').writerows(data)
skip={19,20,97,98,115,116}
bounds={i:np.array([o.matrix_world@Vector(p)for p in o.bound_box]) for i,o in O.items() if i not in skip}
b={i:(v.min(axis=0),v.max(axis=0)) for i,v in bounds.items()}
geom={}
def get(i):
 if i not in geom:geom[i]=W(i)
 return geom[i]
def together(i,j):
 a,A=b[i];c,C=b[j]
 return (np.minimum(A,C)-np.maximum(a,c)).min()>.00001
bad=[['i','j','overlap_m3','minX','minZ','minY','maxX','maxZ','maxY']]
checks=0
for i,j in itertools.combinations(sorted(b),2):
 if not (i in changed or j in changed) or not together(i,j):continue
 checks+=1
 m=get(i)^get(j)
 assert m.status()==md.Error.NoError,(i,j)
 if abs(m.volume())>1e-7:bad.append([i,j,round(m.volume(),9),*np.array(m.bounding_box()).round(5)])
export('overlaps',bad)
print('INTERSECTION',checks,len(bad)-1,flush=True)
ht=list(csv.DictReader(open(evidence/'hinges.csv',encoding='utf-8-sig')))
sweeps=[['door','step','deg','type','id','other','vol_m3']]
for side in range(2):
 keep=[63,64,68,69,70,71,73,13,27] if side==0 else [74,75,76,77,79,80,81,82,83,84,26,27]
 Y=-26.976 if side==0 else 32.727
 scene=M.cube((6.5,3.4,3.65)).translate((-3.25,Y-1.7,5.85))
 local=[get(i)^scene for i in keep]
 base=[]
 for p in ht[side*6:side*6+6]:
  i=int(p['meshID'])
  base.append((M.batch_boolean([get(i+j)for j in [0,1,2]],md.OpType.Add),float(p['pivotX']),float(p['pivotZ']),-float(p['unityYaw'])))
 for k in range(18):
  vals=[]
  for i,(m,x,y,theta) in enumerate(base):
   q=m.translate((-x,-y,0)).rotate((0,0,theta*k/17)).translate((x,y,0))
   vals.append(q)
   for j,t in enumerate(local):
    ab=q^t
    assert ab.status()==md.Error.NoError
    if abs(ab.volume())>1.e-7:sweeps.append([side,k,k*5,'static',i,keep[j],round(ab.volume(),8)])
  for i,j in itertools.combinations(range(6),2):
   ab=vals[i]^vals[j];assert ab.status()==md.Error.NoError
   if abs(ab.volume())>1e-7:sweeps.append([side,k,k*5,'moving',i,j,round(ab.volume(),8)])
export('sweep-clashes',sweeps)
print('SWEEP',len(sweeps)-1,flush=True)
anchors=[['assembly','part','id','to','gap_mm']]
def seat(k,label,m,n,other):
 d=m.min_gap(other,.2)
 anchors.append([k,label,n,k,round(float(d*1000),4)])
for row in ht:
 i=int(row['meshID']);south=row['facade']=='South';j=70 if south else 81
 seat(j,'pin-to-rail',get(j),i,get(i))
 seat(i,'glass-to-frame',get(i),i+1,get(i+1))
 seat(i+1,'handles-to-glass',get(i+1),i+2,get(i+2))
for i,j in [(241,13),(242,13),(243,13),(244,13),(281,102),(297,102),(221,102),(233,102),(21,22),(22,13),(103,22),(65,26),(65,102),(68,13),(79,27),(84,27),(73,27)]:
 seat(j,'seat',get(j),i,get(i))
export('bearings',anchors)
print('BEARINGS > 1 mm',[q for q in anchors[1:]if q[-1]>1])


assert checks>0 and len(bad)==len(sweeps)==1 and all(q[-1]<=1 for q in anchors[1:]), 'Geometry regression'
