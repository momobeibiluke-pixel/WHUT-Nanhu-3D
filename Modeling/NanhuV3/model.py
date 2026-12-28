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
 ang=radians(13.5) if i else radians(-140.4)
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

