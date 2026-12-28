from math import sin,cos,radians,pi,hypot
from pathlib import Path
import json,collections
from shapely.geometry import shape,LineString
from shapely.affinity import rotate
D=json.load(open('BuildingDatabase.json',encoding='utf8'))
U=Path(__file__).resolve().parents[2]/'Assets'
out=[]; geom=collections.defaultdict(list)
def init(i):
 global key,ang,ox,oz
 key=D[i-1]['BuildingID'] if i else 'NH-GATE-XC'
 ang=radians(13.5) if i else radians(-129.55)
 ox,oz=(0,0) if i else (584.02,411.32)
def w(x,y,z):return (ox+x*cos(ang)+z*sin(ang),y,oz+z*cos(ang)-x*sin(ang))
def quad(m,a,b,c,d):
 for pt in (a,b,c,a,c,d):geom[m].extend(round(v,4) for v in w(*pt))
def finish():
 for m,v in geom.items():
  for j in range(0,len(v),162000):
   out.append(dict(id=key,mat=m,v=v[j:j+162000]))
 geom.clear()
def block(m,x,z,W,L,b,t,theta=0):
 u,v=cos(theta),sin(theta)
 def pt(i,j,h):return x+i*W*u/2-j*L*v/2,h,z+i*W*v/2+j*L*u/2
 a,b1,c,d=[pt(i,j,b) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 e,f,g,h=[pt(i,j,t) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 for q in [(a,e,f,b1),(b1,f,g,c),(c,g,h,d),(d,h,e,a),(e,h,g,f),(a,b1,c,d)]:quad(m,*q)
def edge(A,B):
 from math import atan2
 x,z=A; dx=B[0]-x;dz=B[1]-z;l=hypot(dx,dz);a=atan2(dz,dx)
 def bar(m,i,j,y,h,d=.08,offset=0):
  u=(i+j)/2;v=offset+d/2
  block(m,x+(dx*u+dz*v)/l,z+(dz*u-dx*v)/l,j-i,d,y,h,a)
 return l,bar
def facade(A,B,H,n,kind='regular'):
 L,F=edge(A,B);bay=L/n;story=H/5
 F('Porcelain',0,L,0,H,.22)
 F('Stone',0,L,0,.48,.29)
 for j in range(5):
  a=story*(j+.18);b=story*(j+.85)
  for i in range(n):
   l=i*bay;r=l+bay
   wide=kind in ('west','east') and j>=3
   if kind=='east' and j==0 and i<3:continue
   if kind=='north' and i==n//2:continue
   parts=1 if wide or kind=='north' else 2
   for k in range(parts):
    x=l+bay*k/parts+.2;y=l+bay*(k+1)/parts-.2
    F('Windows',x,y,a,b,.045,.23)
    F('Frame',x,y,a+(b-a)*.68,a+(b-a)*.68+.065,.04,.29)
    for c in range(1,4 if wide else 3):
     q=x+(y-x)*c/(4 if wide else 3)
     F('Frame',q-.025,q+.025,a,b,.045,.29)
   F('Chalk',l,l+.21,.46,H,.48) if j==0 else None
  F('Chalk',0,L,story*j+.45,story*j+.59,.36)
 F('Chalk',-.18,L+.18,H-.3,H,.65)
 if kind=='north':
  u=L/2;F('Windows',u-bay*.38,u+bay*.38,.4,H-.65,.15,.41)
  for i in range(6):F('Frame',u-bay*.38+i*bay*.152,u-bay*.38+i*bay*.152+.07,.4,H-.65,.12,.59)
  for i in range(9):F('Frame',u-bay*.38,u+bay*.38,1+i*2,1.09+i*2,.13,.59)
  F('Chalk',u-bay,u+bay,3.15,3.5,2)
 if kind=='east':
  F('Doors',.3,bay*3,.1,story-.1,.12,.27)
  for j in range(4):F('Chalk',j*bay,j*bay+.42,0,story,.95)
  F('Chalk',0,bay*3,story-.25,story+.12,1.8)
 if kind=='west':
  for j in range(n-4,n):
   F('Windows',j*bay+.26,(j+1)*bay-.12,story*3,H-.65,.04,.39)
   for k in range(1,5):F('Frame',(j+k/5)*bay,(j+k/5)*bay+.065,story*3,H-.65,.04,.45)
   for k in range(1,6):F('Frame',j*bay+.26,(j+1)*bay-.12,story*3+k*story*.30,story*3+k*story*.30+.05,.04,.45)
init(4);facade((-11.2,424.7),(54,424.9),20,9,'north');finish()
init(18);facade((118.8,345.4),(200.8,345.6),22,11,'east');finish()
init(10);facade((-210,346.4),(-142,346.9),18,11);facade((-141.9,343.8),(-79.9,344.3),18,10,'west');finish()
init(13)
for x,z in [(-53.3,340.4),(70,340.6)]:
 facade((x,z),(x+24.9,z+.03),18,5)
for x,z in [(-28.4,337.18),(57.9,337.37)]:
 L,F=edge((x,z),(x+11.7,z+.06));F('Granite',0,L,.02,21.5,.48)
 block('Granite',x+5.85,z+4,11.7,8,17.99,21.5)
 for j in range(1,19):F('Joint',0,L,j*1.15,j*1.15+.024,.04,.49)
 for j in range(1,6):F('Joint',j*L/6,j*L/6+.024,0,21.5,.04,.49)
 for j in [12,16]:F('Doors',4.8,6.7,j,j+1.75,.07,.54)
pts=list(rotate(shape(D[12]['FootprintXZ_m']),13.5,origin=(0,0)).simplify(.7).exterior.coords)
curve=LineString(pts[pts.index(min(pts,key=lambda t:abs(t[0]-57.9)+abs(t[1]-337.4))):][::-1])
def p(i):return curve.interpolate(i/18,normalized=True).coords[0]
for i in range(18):
 L,F=edge(p(i),p(i+1))
 F('Shade',0,L,.05,17.97,.58)
 for j in range(5):
  y=j*3.6
  F('Windows',0,L,y+.28,y+2.95,.08,.61)
  F('Granite',0,L,y+3.08,y+3.46,.28,.65)
  for v in range(1,5):F('Frame',v*L/5,v*L/5+.06,y+.3,y+2.94,.06,.7)
  if 0<j<4:
   for h in [.28,.61,.97]:F('Frame',0,L,y+h,y+h+.055,.07,1)
 F('Granite',-.23,.24,0,18,1.45)
 F('Granite',0,L,17.45,18,1.48)
 if i in [8,9]:F('Screen',0,L,10.6,17.45,.1,1.51)
print('arc',curve.length,p(0),p(18));finish()

# Sports centre. Fit to the bright Sentinel roof pixels, not the outer parcel.
import rasterio
from statistics import median
init(83)
def xy(x,z):
 a,_,b=w(x,0,z);return 243528+a,3378456+b
with rasterio.open('Assets/Source/Satellite/WHUT_S2_20261007.tif') as d:
 points=[(x,z) for x in range(-210,-90,2) for z in range(-450,-320,2)]
 rp=[p for p,v in zip(points,d.sample([xy(*p) for p in points])) if v.mean()>200]
 cx,cz=[round(sum(t)/len(t)) for t in zip(*rp)];R=round((4*len(rp)/pi)**.5)
with rasterio.open('../NanhuWhite/CNBH_Nanhu.tif') as h:
 vh=[float(v[0]) for v in h.sample([xy(x,z) for x in range(cx-R,cx+R,10) for z in range(cz-R,cz+R,10) if hypot(x-cx,z-cz)<R]) if v[0]>0]
 print('Gym',cx,cz,R,median(vh),max(vh))
def ring(m,r1,y1,r2,y2):
 for j in range(120):
  def t(i,r,y):return (cx+cos(i*pi/60)*r,y,cz+sin(i*pi/60)*r)
  quad(m,t(j,r1,y1),t(j,r2,y2),t(j+1,r2,y2),t(j+1,r1,y1))
# Axisymmetric roof study
ring('ArenaGlass',R*.94,0,R*.94,5.4)
ring('Shade',R*.94,5.4,R,6)
ring('ArenaGlass',R,6,R*1.02,10.85)
for i in range(6):
 y=6+.93*i;r=R*(1+.004*i)
 ring('Steel',r+.32,y,r+.32,y+.16);ring('Steel',r+.32,y+.16,r-.1,y+.16)
for j in range(120):
 t=j*pi/60
 for r,y,h in [(R*.94,0,5.4),(R+.35,6,10.85)]:
  block('Frame',cx+cos(t)*r,cz+sin(t)*r,.26,.14,y,h,t)
ring('Zinc',R*1.025,10.85,R*1.025,11.24)
for i in range(12):
 a=i/12;b=(i+1)/12
 ring('Roof' if i%2 else 'Zinc',R*1.025*(1-a),11.24+.76*a*(2-a),R*1.025*(1-b),11.24+.76*b*(2-b))
# canopy bands on perimeter, with columns
for sign in [-1,1]:
 z=cz+sign*(R+5)
 block('Zinc',cx,z,2*R+10,7,4.6,5.4)
 for j in range(-5,6):block('Chalk',cx+j*R/5,z,.7,.7,0,4.6)
 for j in range(-9,10):block('Frame',cx+j*R/10,z+sign*3.52,.06,.09,4.6,5.39)
for j in range(-5,6):
 block('Chalk',cx+j*3,cz-R+1,.36,.55,0,4.7)
 block('Doors',cx+j*3,cz-R+1.3,2.8,.22,0,3.15)
finish()
# South gate pair. Estimate silhouette height from apparent roof proportions.
for i in [100,101]:
 init(i)
 g=rotate(shape(D[i-1]['FootprintXZ_m']),13.5,origin=(0,0));x,z=g.centroid.coords[0]
 W=g.bounds[2]-g.bounds[0];H=W*.78
 for m,a,b,y,h in [('Stone',.56,.52,0,.10),('ArenaGlass',.55,.51,.1,.68),('Chalk',.58,.54,.68,.76),('Granite',.46,.43,.76,.84),('Shade',.68,.67,.84,.87),('Zinc',1,1,.975,1)]:
  block(m,x,z,W*a,W*b,H*y,H*h)
 for j in range(4):
  def T(a,b,y):
   t=j*pi/2
   return x+W*(a*cos(t)-b*sin(t)),y*H,z+W*(a*sin(t)+b*cos(t))
  quad('Zinc',T(-.34,-.34,.87),T(-.5,-.5,.975),T(.5,-.5,.975),T(.34,-.34,.87))
  quad('Porcelain',T(-.275,-.259,.7),T(.275,-.259,.7),T(.275,-.259,.52),T(0,-.259,.34))
  quad('Porcelain',T(-.275,-.259,.7),T(0,-.259,.34),T(0,-.259,.34),T(-.275,-.259,.52))
  for k in range(1,8):
   a=-.275+k*.55/8
   quad('Frame',T(a,-.261,.1),T(a,-.261,.68),T(a+.004,-.261,.68),T(a+.004,-.261,.1))
 for k in range(5):block('Shade',x,z,W*.563,W*.526,H*(.13+.035*k),H*(.14+.035*k))
 finish()
# South inscription in central traffic island. North inscription separate.
init(100)
block('Stone',15.6,-624,17.7,1.25,0,2.95)
block('Hedge',15.6,-625.35,18,1.34,0,.75)
for j in range(12):block('Joint',7.1+j*1.55,-624.64,.025,.06,.74,2.95)
for x in [-.4,31.6]:
 block('ArenaGlass',x,-623,2.65,3.1,.5,2.7)
 block('Stone',x,-623,2.76,3.15,0,.55)
 block('Shade',x,-623,3.18,3.6,2.7,2.96)
finish()
init(0)
block('NorthStone',0,0,19,1.6,0,3)
for j in range(-6,7):block('Joint',1.5*j,-.82,.023,.04,.16,2.99)
block('Hedge',0,-1.46,18.8,1.2,0,.52)
for x in [-11.8,11.8]:
 block('Stone',x,0,3.2,3.5,0,.78)
 block('Doors',x,0,3.05,3.34,.78,3.1)
 block('Shade',x,0,3.52,3.86,3.1,3.35)
 for j in range(-2,3):block('Chalk',x+j*.69,-1.69,.055,.08,.77,3.11)
 for y in [2.55,2.78,2.97]:block('Chalk',x,-1.7,3.1,.09,y,y+.04)
finish()
print(len(out),sum(len(r['v'])//9 for r in out))
(U/'CampusData.json').write_text(json.dumps(dict(rows=out),separators=(',',':')),encoding='utf8')


