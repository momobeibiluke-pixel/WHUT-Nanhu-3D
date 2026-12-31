"""At both ends of each column and vertical baluster, find the adjacent material at the seat."""
import csv
from pathlib import Path
exec(Path('Modeling/Library/V34/build.py').read_text().split('stage=sys.argv')[0])
R=root/'Reviews/2026-12-30/Library-V35A';tag=sys.argv[-1]
ids={};stats={}
def w(i):
 if i not in ids:ids[i]=mesh(i).translate(tuple(O[i].location))
 return ids[i]
def best(clip,targets):
 d=.30;hit=-1
 for i in targets:
  q=clip.min_gap(w(i),d)
  if q<d:d=q;hit=i
  if d<.000004:break
 return hit,round(d*1000,3)
def test(f,i,base,top):
 fails=0;tested=0
 for k,p in enumerate(w(i).decompose()):
  x,y,z,X,Y,Z=p.bounding_box()
  if i==52 and -14.8<x<14.8 and Y<13.1:continue
  tested+=1
  hs=min(.04,(Z-z)*.2)
  low=best(p^block(x-.01,y-.01,z-.02,X+.01,Y+.01,z+hs),base)
  high=best(p^block(x-.01,y-.01,Z-hs,X+.01,Y+.01,Z+.02),top)
  failed=max(low[1],high[1])>1
  fails+=int(failed)
  f.writerow([i,k,*[round(t,5) for t in ((x+X)/2,(y+Y)/2,z,Z)],*low,*high,'CHECK' if failed else 'SEATED'])
 stats[i]=(tested,fails)
with (R/(tag+'-bearings.csv')).open('w',newline='') as p:
 f=csv.writer(p);f.writerow('member part X Z footY headY bottomID gapLow_mm topID gapHigh_mm finding'.split())
 test(f,28,[27,32,102,43,13,26,77,85],[27,32,102,43,13,26,77,85])
 test(f,65,[27,26,13,77,43],[102,27,43,32])
 test(f,30,[27,33,34],[29,35])
 test(f,36,[34,33,27],[35,29])
 test(f,41,[39,38,27],[40])
 test(f,46,[45,47,27],[44])
 test(f,52,[49,50],[51])
 print(stats,flush=True)

