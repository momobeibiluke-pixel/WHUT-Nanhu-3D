import bpy,bmesh,collections,json
from pathlib import Path
import numpy as np
parts={x[1]:int(x[0]) for x in (l.split('\t') for l in Path('Modeling/Library/V27/parts.tsv').read_text().splitlines())}
parts.update({'Continuous white envelope':102,'South sign - 圖書館':103})
objects={int(o.name.split('|')[0]) if '|' in o.name else parts[o.name]:o for o in bpy.context.scene.objects if o.type=='MESH'}
def audit(objs,prefix):
 boxes={};rows=[];dups={};sheet=[]
 for i,o in sorted(objs.items()):
  me=o.data;bm=bmesh.new();bm.from_mesh(me)
  v=np.array([tuple(o.matrix_world@x.co) for x in me.vertices]).round(4)
  faces=[tuple(p.vertices) for p in me.polygons];bad=sum(not e.is_manifold for e in bm.edges)
  volume=bm.calc_volume(signed=True);bm.free()
  dup=len(faces)-len(set(tuple(sorted(f)) for f in faces))
  cnt=collections.Counter(map(len,faces));n=6 if len(cnt)==1 and 4 in cnt else 12
  groups=[]
  if len(faces)%n==0 and i not in [102,103,114,105,109,15]:
   for j in range(0,len(faces),n):
    a=v[list({t for f in faces[j:j+n] for t in f})]
    if len(a)!=8 or any(len(set(b))!=2 for b in a.T):continue
    groups.append([*a.min(0),*a.max(0)])
  if groups:boxes[i]=groups
  rows.append([i,len(faces),round(volume,4),bad,dup,len(groups),n,*v.min(0),*v.max(0)])
  if i in [13,26,27,28,32,38,63,65,74,76,77,89,90,91,93,94,96,100,102]:
   sheet.append(f'{i} '+str(collections.Counter(v[:,2].round(3).tolist()).most_common(12)))
 Path(prefix+'-heights.txt').write_text('\n'.join(sheet))
 Path(prefix+'-boxes.json').write_text(json.dumps(boxes))
 Path(prefix+'.csv').write_text('id,faces,signedVolume,nonmanifoldEdges,duplicateFaces,boxes,groupSize,x0,y0,z0,x1,y1,z1\n'+'\n'.join(','.join(map(str,r)) for r in rows)+'\n')
if __name__=='__main__':audit(objects,'.git/before')
