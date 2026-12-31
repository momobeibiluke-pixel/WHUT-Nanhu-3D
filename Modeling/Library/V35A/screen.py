"""Screen secondary members. 012 and 021 show a fine orthogonal backing.
Preserve ornament outlines, colors, outer dimensions, existing primary divisions
and thickness. Sizes of the unseen brackets are model choices, not as-built measurements."""
from collections import Counter
with (R/'screen-seats.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('screen part x z y oldGap_m seat tabLength_m newGap_m'.split())
 for s,base,left,right,lo,hi in [(1,104,-8.29,15.49,23.98,54.35),(-1,108,-12.32,12.32,23.92755,54.60435)]:
  edgeM,foil,studM,transM=[W(base+j) for j in range(4)]
  primary=union([edgeM,studM,transM])
  uprights=[left+(right-left)*j/32 for j in range(1,32)]
  bands=[lo+(hi-lo)*j/14 for j in range(1,14)]
  ribs=[extent(s*42.508,q-.012,lo,s*42.55,q+.012,hi) for j,q in enumerate(uprights,1) if j%4]
  bracing=[extent(s*42.51,left,q-.013,s*42.55,right,q+.013) for j,q in enumerate(bands,1) if base==104 and j%2]
  fine=union(ribs+bracing)
  tabs=[];records=[];count=Counter()
  for ix,q in enumerate(foil.decompose()):
   x,y,z,X,Y,Z=q.bounding_box()
   oldgap=q.min_gap(primary,1.0)
   label='frame';length=0
   if oldgap>.00001:
    if q.min_gap(fine,.001)<.00001:label='rib'
    else:
     # Use a small attachment behind a REAL triangle, not a bounding-box centre in a void.
     m=q.to_mesh();p=m.vert_properties[:,:3][m.tri_verts]
     p=p[np.ptp(p[:,:,0],axis=1)<.00002]
     area=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1)
     cs=p[area>=max(area)*.32].mean(1)[:,1:]
     best=min((abs(r-a),j,float(u),float(v),r) for u,v in cs for j,a,refs in [(0,u,uprights+[left,right]),(1,v,bands+[lo,hi])] for r in refs)
     _,axis,u,v,r=best;length=float(best[0])
     if axis==0:
      tabs.append(extent(s*42.516,min(u,r)-.01,v-.014,s*42.55,max(u,r)+.01,v+.014))
     else:
      tabs.append(extent(s*42.516,u-.014,min(v,r)-.01,s*42.55,u+.014,max(v,r)+.01))
     label='clip'
   records.append((ix,q,oldgap,label,length))
   count[label]+=1
  # Interleave all joints. Original pierced skins seat in grooves in the support metal.
  main=edgeM-foil
  horizontal=(transM+union(bracing) if bracing else transM)-main-foil
  vertical=(studM+union(ribs+tabs))-main-horizontal-foil
  put(base,main,.0015);put(base+2,vertical,.0015);put(base+3,horizontal,.0015)
  if base==108:put(12,W(12)-W(110)-W(111))
  supports=[W(base+j) for j in (0,2,3)]
  for ix,q,d,label,L in records:
   a,b,c,x,y,z=q.bounding_box()
   gap=min(q.min_gap(g,.01) for g in supports)
   w.writerow([base,ix,round((a+x)/2,4),round((b+y)/2,4),round((c+z)/2,4),round(d,6),label,round(L,5),round(gap,6)])
  print('screen',base,count,flush=True)

