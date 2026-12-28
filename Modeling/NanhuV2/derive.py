from pathlib import Path
# Reuse the checked triangulator and local projection.
src=Path('../NanhuWhite/make.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('with rio.open')]+src[src.index('import shapely.affinity'):src.index("for k in ['Boundary'")])
from shapely.affinity import affine_transform
from shapely.geometry import box, Polygon
out=Path('../NanhuV2')
p=shape(db[42]['FootprintXZ_m'])
sw,nw,ne,se=list(next(layer('Parts')).simplify(.4).exterior.coords)[3],*list(next(layer('Parts')).simplify(.4).exterior.coords)[:3]
def pt(u,v):
 return tuple(sw[i]+(se[i]-sw[i])*u+(nw[i]-sw[i])*v for i in range(2))
def rect(a,b,c,d):return Polygon([pt(a,b),pt(c,b),pt(c,d),pt(a,d)])
def block(g,k,lo,hi):
 n=len(rows);mesh(g,k,k+' '+str(hi),hi-lo)
 for r in rows[n:]:r['v'][1::3]=[round(z+lo,3) for z in r['v'][1::3]]
core=rect(0,0,1,1)
for j,(lo,hi) in enumerate(zip([0,1.25,2.55,3.85,5.1],[1.25,2.55,3.85,5.1,6])):
 g=Polygon(p.exterior).buffer(-j*2.85,join_style=2).union(core).intersection(p)
 block(g,'Terraces',lo,hi)
block(rect(.02,.02,.98,.98).intersection(p),'Lobby',6,11.4)
block(core,'Library',11.4,30.6)
block(core.difference(rect(.12,.258,.88,.742)),'Library',30.6,54.6)
for a in [.12,.76]:
 for b in [.14,.70]:block(rect(a,b,a+.12,b+.16),'Cores',54.6,59.4)
# South elevation: measured image bounds x=162..654, y=390 corresponds to 0.00.
gaps=[[],[(225,278),(540,589)],[],[(171,252),(485,564)],[(330,435)],[(566,645)],[(462,538)],[(304,383)],[(171,226),(434,511)],[]]
vs=[]
def panel(a,b,c,d,v):
 pts=[(*pt(u,v),h) for u,h in [(a,b),(c,b),(c,d),(a,d)]]
 for j in ([0,2,1,0,3,2] if v<0 else [0,1,2,0,2,3]):
  X,Z,H=pts[j];vs.extend([round(X,3),round(H,3),round(Z,3)])
for j in range(10):
 for n in range(56):
  X=169.5+8.66*n
  if (j<3 and 330<X<486) or any(l<X<r for l,r in gaps[j]):continue
  panel((X-2.45-162)/492,12.98+4.8*j,(X+2.45-162)/492,min(16.08+4.8*j,59.4),-.0006)
# top row requires parapet backing. 11F slab to 12F is the last regular band
vs=[q for i in range(0,len(vs),18) if max(vs[i+1:i+18:3])<=54.6 for q in vs[i:i+18]]
panel(.35,6,.65,25.8,-.001)
rows.append(dict(key='south',label='South elevation study',group='Glazing',x=0,z=0,v=vs))
for n in range(17):
 u=.36+n*.0175
 block(rect(u,-.004,u+.002,0),'Fins',11.4,25.8)
# DEM reference overlay, no artificial vertical exaggeration
with rio.open('Assets/Source/Terrain/Nanhu_DEM.tif') as d:
 h=d.read(1);verts=[]
 for j in range(d.height):
  for i in range(d.width):
   X,Z=proj.transform(*d.xy(j,i));verts.append((round(X-243528,2),int(h[j,i])-int(h[30,30]),round(Z-3378456,2)))
 vs=[]
 for j in range(59):
  for i in range(59):
   n=j*60+i
   for a in [n,n+1,n+60,n+60,n+1,n+61]:vs.extend(verts[a])
 print('datum',h[30,30])
 rows.append(dict(key='dem',label='DEM 30m reference only',group='DEM',x=0,z=0,v=vs))
# buffered centerlines use symbolic widths, never survey widths
boundary=next(layer('Boundary'))
for k,width in [('Roads',3),('Paths',1.4)]:
 lines=[l for l in layer(k) if l.geom_type in ('LineString','MultiLineString')]
 g=s.union_all([l.buffer(width/2,quad_segs=3) for l in lines]).intersection(boundary)
 if k=='Roads':road=g
 else:g=g.difference(road)
 mesh(g,k,k)
 print(k,len(lines))
for r in rows:
 assert len(r['v'])%9==0 and np.isfinite(r['v']).all()
print(collections.Counter(r['group'] for r in rows),max(len(r['v'])//3 for r in rows))
(U/'StudyData.json').write_text(json.dumps(dict(rows=rows)),encoding='utf8')
