from pathlib import Path
import csv,collections,json,struct,math,random
import numpy as np,shapely as s,shapely.affinity,pyproj,rasterio
from shapely.geometry import shape,Point,LineString,Polygon
from shapely.ops import transform
from math import sin,cos,pi,hypot
o=Path(__file__).resolve().parent
D=json.load(open('BuildingDatabase.json',encoding='utf8'))
tab=list(csv.reader(open(o/'BuildingsV3.csv',encoding='utf-8-sig')))[1:]
proj=pyproj.Transformer.from_crs(4326,32650,always_xy=True)
def layer(k):
 for f in json.load(open('Assets/Source/GIS/'+k+'.geojson',encoding='utf8'))['features']:
  g=s.affinity.translate(transform(proj.transform,shape(f['geometry'])),-243528,-3378456)
  yield g,f['properties']
f=(o/'District.bytes').open('wb')
geom=collections.defaultdict(list);count=0
def quad(m,a,b,c,d):
 for pt in (a,b,c,a,c,d):geom[m].extend(pt)
def finish(key):
 global count
 for m,v in geom.items():
  for j in range(0,len(v),162000):
   a=v[j:j+162000];n=(key+'/'+m).encode()
   assert np.isfinite(a).all()
   f.write(struct.pack('<II',len(n),len(a)));f.write(n);f.write(np.asarray(a,dtype='<f4').tobytes());count+=len(a)//9
 geom.clear()
def face(g,m,h):
 if g.is_empty:return
 ts=s.constrained_delaunay_triangles(g).geoms
 assert abs(sum(t.area for t in ts)-g.area)<.01
 for t in ts:
  for x,z in list(s.orient_polygons(t,exterior_cw=True).exterior.coords)[:3]:geom[m].extend((x,h,z))
def edge(A,B):
 x,z=A;dx=B[0]-x;dz=B[1]-z;L=hypot(dx,dz);dx/=L;dz/=L
 def pt(i,y,d):return (x+dx*i+dz*d,y,z+dz*i-dx*d)
 def strip(m,a,b,y,t,d,depth=0):
  u,v,w,r=pt(a,y,d),pt(a,t,d),pt(b,t,d),pt(b,y,d)
  quad(m,u,v,w,r)
  if depth:
   I,J,K,M=pt(a,y,d-depth),pt(a,t,d-depth),pt(b,t,d-depth),pt(b,y,d-depth)
   for q in [(v,J,K,w),(u,r,M,I),(I,J,v,u),(r,w,K,M)]:quad(m,*q)
 return L,strip
pts=list(layer('Entrances'))[:3]
ev=[];colors={}
with rasterio.open('Assets/Source/Satellite/WHUT_S2_20261007.tif') as d:
 im=d.read();yy,xx=np.indices(im.shape[1:]);xx=d.transform.c+(xx+.5)*10-243528;yy=d.transform.f-(yy+.5)*10-3378456
for row in tab:
 i=int(row[0])
 if row[9]!='Estimated' or i in (4,10,13,18,83):continue
 b=D[i-1];assert b['BuildingID']==row[1]
 g=s.orient_polygons(shape(b['FootprintXZ_m']));h=float(row[8]);floor=int(row[3] or 0)
 dorm='舍' in row[2] or i==2;lab=i in [38,41,47,52,56];cafe=i==23;inc=i in [36,42,45,50]
 pix=im[:,s.contains_xy(g.buffer(-3),xx,yy)];m='Roof'
 if pix.shape[1]>=3:
  rgb=np.median(pix,axis=1);m='R'+str(i);colors[m]=''.join('%02X'%int(v) for v in rgb)
 face(g,m,h+.012);face(g.difference(g.buffer(-.32,join_style=2)),'Trim',h+.07)
 segs=0
 for r in [g.exterior,*g.interiors]:
  for A,B in zip(r.coords,r.coords[1:]):
   L,F=edge(A,B);segs+=1
   F('Coffee' if inc else 'Sand' if dorm else 'Stone',0,L,.02,h-.015,.012)
   F('Base',0,L,0,.62,.055,.045)
   F('Trim',0,L,h-.32,h+.07,.13,.14)
   F('Reveal',0,L,h-.42,h-.32,.048,.04)
   if L<3:continue
   if floor:
    # Diagrammatic level bands. No assumed room, window or door counts.
    for j in range(floor):
     ht=h/floor;y=j*ht
     F('Trim',0,L,y+ht*.86,y+ht*.96,.18,.17)
     if L<8:continue
     a=min(2,L*.09);bot=y+ht*(.27 if dorm else .23);top=y+ht*.79
     F('Blue' if lab else 'Teal',a,L-a,bot,top,.04)
     F('Trim',a-.1,L-a+.1,bot-.08,bot,.22,.19)
     F('Frame',a,L-a,bot+(top-bot)*.7,bot+(top-bot)*.7+.045,.07)
     F('Frame',a,a+.065,bot,top,.08);F('Frame',L-a-.065,L-a,bot,top,.08)
   elif inc and L>24:
    F('Teal',1,L-1,.9,h-.52,.042)
    for u in np.linspace(1,L-1,round((L-2)/1.45)):
     F('Coffee',u-.18,u+.18,.92,h-.5,.54,.53)
     F('Trim',u-.2,u-.14,.92,h-.49,.56,.08)
   if L>7:
    for x in (.22,L-.22):F('Trim',x-.13,x+.13,.62,h-.25,.12,.11)
 if cafe:
  for k,(p,info) in enumerate(pts):
   assert g.boundary.distance(p)<.01
   line=min((LineString([a,b]) for a,b in zip(g.exterior.coords,list(g.exterior.coords)[1:])),key=lambda l:l.distance(p))
   l,F=edge(*line.coords);a=line.project(p);w=1.1 if k==0 else 2.4
   F('Frame',a-w,a+w,.02,3.25,.32,.31)
   F('Blue',a-w+.13,a+w-.13,.1,3.1,.34)
   F('Trim',a-.05,a+.05,.05,3.16,.38)
   F('Trim',a-w-.45,a+w+.45,3.22,3.52,2.18,2.2)
   F('Stone',a-w-.4,a+w+.4,0,.14,2,2.02)
 finish(row[1])
 mode='层带示意' if floor else '园区立面示意' if inc else '轮廓及屋面'
 ev.append([i,row[1],row[2],row[8],floor or '',mode,segs,pix.shape[1],colors.get(m,'无有效采样，统一灰色'),row[-1]])
print(collections.Counter(r[5] for r in ev),count)
(o/'RoofColors.txt').write_text('\n'.join(k+' '+v for k,v in colors.items()))
with open(o/'Details.csv','w',encoding='utf-8-sig',newline='') as t:
 w=csv.writer(t);w.writerow('编号 ID 名称 遥感估高米 OSM层数待核 表达 轮廓边数 内部像元数 卫星参考色 轮廓来源'.split());w.writerows(ev)

# Mapped sports polygons. Surface markings are illustrative.
sports=list(layer('Sports'));stats=collections.Counter()
for n,(g,att) in enumerate(sports):
 t=att['tags'];k=t.get('sport')
 if t['leisure']=='track':
  face(g,'Track',-.055)
  for d in [0,1.3,2.6,3.9]:
   ring=Polygon(g.interiors[0]).buffer(d).boundary.buffer(.056).intersection(g)
   face(ring,'Mark',-.04)
  if n==50:face(Polygon(g.interiors[0]),'Field',-.12)
 elif t['leisure']=='pitch':
  face(g,dict(tennis='Clay',basketball='Court',soccer='Field',badminton='Field',volleyball='Sand')[k],-.06)
  c=list(g.minimum_rotated_rectangle.exterior.coords)
  a,b=max(zip(c,c[1:]),key=lambda p:math.dist(*p))
  L=math.dist(a,b);dx=(b[0]-a[0])/L;dz=(b[1]-a[1])/L
  W=g.minimum_rotated_rectangle.area/L
  def spot(x,z):return g.centroid.x+x*L*dx-z*W*dz,g.centroid.y+x*L*dz+z*W*dx
  def stripe(x1,z1,x2,z2):return LineString([spot(x1,z1),spot(x2,z2)]).buffer(.07)
  lines=[g.buffer(-.24).boundary.buffer(.07),stripe(0,-.5,0,.5)]
  if k in ('basketball','soccer'):
   lines.append(g.centroid.buffer(W*.12).boundary.buffer(.07))
   for sign in [-1,1]:
    for v in [-.15,.15]:lines.append(stripe(sign*.5,v,sign*.32,v))
    lines.append(stripe(sign*.32,-.15,sign*.32,.15))
  else:
   for sign in [-1,1]:
    lines.extend([stripe(-.49,.38*sign,.49,.38*sign),stripe(.27*sign,-.38,.27*sign,.38)])
   lines.append(stripe(-.27,0,.27,0))
  face(s.union_all(lines).intersection(g),'Mark',-.044)
 else:continue
 stats[k]+=1;finish('Site-'+k+'-'+str(n))
# Seed forest canopy symbols only in forest polygons; mask buildings, circulation, water and pitches.
forest=s.union_all([g for g,t in layer('Green') if t['tags'].get('landuse')=='forest'])
mask=s.union_all([shape(b['FootprintXZ_m']).buffer(4) for b in D]+[g.buffer(4) for cat in ['Roads','Water','Sports','Plazas'] for g,t in layer(cat)]+[g.buffer(2.5) for g,t in layer('Paths')])
land=forest.intersection(next(layer('Boundary'))[0]).difference(mask).buffer(-2.65)
s.prepare(land);rng=random.Random(803);trees=0
for x0 in range(-610,660,7):
 for z0 in range(-730,750,7):
  x=x0+rng.uniform(-1.25,1.25);z=z0+rng.uniform(-1.25,1.25)
  if not s.contains_xy(land,x,z) or rng.random()<.15:continue
  r=rng.uniform(1.75,2.6);h=rng.uniform(5,8.4);trees+=1
  m=rng.choice(['Leaf','Sage','Fir'])
  for j in range(6):
   def v(i,R,y):return (x+R*math.cos(i*pi/3),y,z+R*math.sin(i*pi/3))
   for k,r1,r2,y1,y2 in [('Bark',.14,.10,-.62,h*.49),('Fir',.14,r,h*.32,h*.56),(m,r,r*.79,h*.56,h*.84),(m,r*.79,.01,h*.84,h)]:
    quad(k,v(j,r1,y1),v(j,r2,y2),v(j+1,r2,y2),v(j+1,r1,y1))
finish('Site-Forest')
print(stats,trees,count)
pending=0
for row in tab:
 if row[9]!='Pending' or row[0] in ('100','101'):continue
 g=shape(D[int(row[0])-1]['FootprintXZ_m'])
 face(g.difference(g.buffer(-.48,join_style=2)),'Missing',.025)
 finish(row[1]);pending+=1
print('Pending',pending)
assert pending==44
f.close()

