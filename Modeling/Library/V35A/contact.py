"""Finite gap check on separated structural members. Fabric motifs / foliage are not bearings."""
import sys,csv,collections
from pathlib import Path
exec(Path('Modeling/Library/V34/build.py').read_text().split('stage=sys.argv')[0])
R=root/'Reviews/2026-12-30/Library-V35A'
tag=sys.argv[-1]
cache={}
def w(i):
 if i not in cache:cache[i]=mesh(i).translate(tuple(O[i].location))
 return cache[i]
def neighbours(i,targets):
 for j in targets:
  if i!=j and j in O:yield j,w(j)
def gap(i,part,targets):
 g=.50;match=-1
 for j,m in neighbours(i,targets):
  d=m.min_gap(part,g)
  if d<g:g=d;match=j
  if g<.000004:break
 return round(g,6),match
net={
 'gallery':([29,30,31],[29,30,31,27,35,36]),
 'at':([33,34,35,36,37],[33,34,35,36,37,27,29]),
 'core':([38,39,40,41,42],[38,39,40,41,42,27,43]),
 'spiral':([44,45,46,47,48],[44,45,46,47,48,27]),
 'reading':([49,50,51,52,53],[49,50,51,52,53,54,55,56,27]),
 'projection':([6,7,11,12],[6,7,11,12,102,104,108,4,9,3,8]),
 'columns':([28],[27,32,43,102,85,26,13,76]),
 'entry':([13,16,17,22,23,24,25],[13,16,17,22,23,24,25,68,14,26,27,103]),
 'clerestory':([86,89,90],[90,89,27,32,93,91,99,43,94]),
 'court':([91,92,93,94,99],[91,92,93,94,99,85,27,32,43,90]),
 'north':([74,75,76,77,78,79,80,81,82,83,84],[74,75,76,77,78,79,80,81,82,83,84,27,26,102,43,63,64]),
 'south':([63,64,65,67,68,69,70,71,72,73,112],[63,64,65,67,68,69,70,71,72,73,112,113,13,26,27,102,43,16,23,74,75,*range(201,298)]),
 'envelope':([0,1,3,4,8,9,100,101,102],[0,1,3,4,8,9,100,101,102,32,27,85,12,6,7,11])}
abnormal=collections.Counter();counts=collections.Counter()
if 'portal-only' not in sys.argv:
 with (R/(tag+'-contacts.csv')).open('w',newline='') as f:
  out=csv.writer(f);out.writerow('family id component to gap_m minX minZ minY maxX maxZ maxY volume_m3'.split())
  for title,(ix,targets) in net.items():
   if 'quick' in sys.argv and title not in ['spiral','at','core','reading','gallery','court','clerestory']:continue
   for i in ix:
    if i not in O:continue
    for k,p in enumerate(w(i).decompose()):
     g,j=gap(i,p,targets);counts[i]+=1
     if g>.001:abnormal[i]+=1
     out.writerow([title,i,k,j,g,*[round(q,5) for q in p.bounding_box()],round(p.volume(),8)])
   f.flush();print('processed',title,flush=True)
 print('gaps above mm',abnormal, 'total',sum(counts.values()))
with (R/(tag+'-portal.csv')).open('w',newline='') as f:
 out=csv.writer(f);out.writerow('link member seat nearest_mm clash_m3 minX minZ minY maxX maxZ maxY'.split())
 def link(title,i,j,vol=None):
  a=w(i);b=w(j)
  if vol:a=a^block(*vol)
  out.writerow([title,i,j,round(a.min_gap(b,1)*1000,3),round((a^b).volume(),8),*[round(q,4) for q in a.bounding_box()]])
 for i in range(201,218):
  link('head',i,102);link('return',i,i+80)
  x=w(i).bounding_box()[0]
  j=min([*range(221,234),*range(241,245)],key=lambda k:abs(w(k).bounding_box()[0]-x))
  link('pendant',i+80,j)
  if i in [201,217]:link('jamb',i+80,102);link('cheek',j,102)
  if i<217:
   beam=i+60
   link('upper-beam',i,112)
   link('beam-left',beam,j)
   J=min([*range(221,234),*range(241,245)],key=lambda k:abs(w(k).bounding_box()[0]-x-1.485))
   link('beam-right',beam,J)
   link('rear-binder',beam,112)
   link('rear-frame-clearance',beam,64)
 for i in range(241,245):link('foot',i,13);link('lobby',i,251 if i<243 else 252)
 for i in [251,252]:link('floor-seat',i,27)
 for s in [-1,1]:
  a,b=sorted([s*10.9,s*13.1])
  for y in (15.47,20.55):link('binder-jamb',112,102,[a,-27.7,y-.3,b,-27.01,y+.3])
  link('frame-jamb',64,102,[a,-33,6,b,-26.75,25.43])
  link('glass-head',63,64,[a,-33,10.96,b,-26.75,11.401])

