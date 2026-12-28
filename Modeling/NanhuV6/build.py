from pathlib import Path
from math import sqrt,atan2,ceil
import json
import shapely as sh
from shapely.geometry import Polygon,box as rect,shape
from shapely.affinity import translate,rotate
out=Path(__file__).resolve().parent
src=(out/'library.py').read_text(encoding='utf-8-sig')
exec(src.split('# Main volumes')[0].replace('Library.bytes','Interior.bytes'))
db=json.loads((out/'BuildingDatabase.json').read_text(encoding='utf8'))
p=rotate(translate(shape(db[42]['FootprintXZ_m']),-44.43,-92.47),13.5,origin=(0,0))
def solid(g,m,lo,hi):
 if g.is_empty:return
 if g.geom_type!='Polygon':
  for part in getattr(g,'geoms',[]):solid(part,m,lo,hi)
  return
 g=sh.orient_polygons(g)
 ts=sh.constrained_delaunay_triangles(g).geoms
 assert abs(sum(t.area for t in ts)-g.area)<.001
 for t in ts:
  tri=list(sh.orient_polygons(t,exterior_cw=True).exterior.coords)[:3]
  for x,z in tri:G[m].extend((x,hi,z))
  for x,z in tri[::-1]:G[m].extend((x,lo,z))
 for ring in [g.exterior,*g.interiors]:
  for (x,z),(a,b) in zip(ring.coords,ring.coords[1:]):q(m,(x,lo,z),(x,hi,z),(a,hi,b),(a,lo,b))
def rod(m,a,b,t=.055):
 import numpy as np
 a=np.array(a);b=np.array(b);d=(b-a)/np.linalg.norm(b-a)
 u=np.cross(d,[0,1,0] if abs(d[1])<.99 else [1,0,0]);u=u/np.linalg.norm(u)*t/2;v=np.cross(d,u)
 pts=[u+v,-u+v,-u-v,u-v]
 for i,e in enumerate(pts):
  h=pts[(i+1)%4];q(m,a+e,a+h,b+h,b+e)
def rail(a,b,h=1.05):
 x,y,z=a;X1,Y1,Z1=b
 rod('Brass',(x,y+h,z),(X1,Y1+h,Z1),.082)
 N=max(1,ceil(math.hypot(x-X1,z-Z1)/1.45))
 for i in range(N+1):
  t=i/N;r=x+(X1-x)*t;u=z+(Z1-z)*t;k=y+(Y1-y)*t
  box('Frame',r-.028,r+.028,u-.028,u+.028,k,k+h)
 for f1,f2 in [(0,1),(1,0)]:
  pts=[(x,y,z),(X1,Y1,Z1)];a1,b1=pts[f1],pts[f2]
  q('Clear',a1,(a1[0],a1[1]+h-.05,a1[2]),(b1[0],b1[1]+h-.05,b1[2]),b1)
levels=[0,6,11.4,16.2,21,25.8,30.6,35.4,40.2,45,49.8,54.6]
# Drawings 32-36. Reference bays 9m. Landing coordinates digitised in the OSM shell.
core=[(x,z) for x in (-27,27) for z in (-15.7,15.7)]
spirals=[(-26.6,-3.9),(26.6,3.9)]
cutters=[rect(x-3.2,z-1.68,x+3.2,z+1.68) for x,z in core]
for j,(lo,hi) in enumerate(zip([0,1.25,2.55,3.85,5.1],[1.25,2.55,3.85,5.1,6])):
 g=Polygon(p.exterior).buffer(-j*2.85,join_style=2).union(rect(-X,-Z,X,Z)).intersection(p)
 solid(g.difference(rect(-39,-33,39,33)),'Stone',lo,hi)
flush('01 Terrace ring')
for k,h in enumerate(levels):
 g=rect(-39,-33,39,33)
 if k in range(1,5):g=g.difference(rect(-19.7,-13.5,19.7,13.5))
 if k==5:g=g.difference(rect(-22.5,-13.5,22.5,13.5))
 if k>5:g=g.difference(rect(-33.5,-16.95,33.5,16.95))
 if k>5:
  for x,z in core:g=g.union(rect(x-4.5,z-2.3,x+4.5,z+2.3))
 if 1<=k<=10:g=g.difference(sh.union_all(cutters))
 if k in (2,3,4):
  for x,z in spirals:g=g.difference(sh.Point(x,z).buffer(2.06))
 solid(g,'Paving' if k<11 else 'Stone',h-.29,h)
 if k in (1,2,3,4):
  for sign in [-1,1]:
   z=13.5*sign
   for a,b in [(-19.7,-18.6),(-14.65,19.7)]:
    rail((a*sign,h,z),(b*sign,h,z))
   rail((sign*19.7,h,-13.5),(sign*19.7,h,13.5))
 if k<11:
  for x in [-36,-22.5,-13.5,-4.5,4.5,13.5,22.5,36]:
   for z in [-29,-21,-13.9,13.9,21,29]:
    if k>=5 and abs(x)<33 and abs(z)<17:continue
    box('Ivory',x-.28,x+.28,z-.28,z+.28,h,levels[k+1]-.28)
flush('02 Slabs and galleries')
# Two opposing switchback flights; connecting landing at half storey.
def stair(x,z,lo,hi,width,run,landing):
 mid=(lo+hi)/2;n=round((mid-lo)/.16)
 for i in range(2):
  u=x+(i-.5)*(width+.11);a=lo if i==0 else mid
  start=z if i==0 else z+run;dz=run if i==0 else -run
  for j in range(n):
   y=a+(j+1)*(mid-lo)/n
   b=start+dz*j/n;c=start+dz*(j+1)/n
   box('Stone',u-width/2,u+width/2,min(b,c),max(b,c),y-.32,y-.034)
   box('Oak',u-width/2,u+width/2,min(b,c),max(b,c),y-.034,y)
  for sign in [-1,1]:
   xx=u+sign*(width/2-.04)
   rail((xx,a+.09,start),(xx,a+mid-lo+.09,start+dz))
  rod('Stone',(u,a-.15,start),(u,a+mid-lo-.15,start+dz),.24)
 e=z+run+math.copysign(landing,run)
 box('Stone',x-width-.06,x+width+.06,min(z+run,e),max(z+run,e),mid-.24,mid)
 rail((x-width,mid,e),(x+width,mid,e))
 for sign in (-1,1):rail((x+sign*width,mid,z+run),(x+sign*width,mid,e))
for sign in [-1,1]:
 for k in range(1,5):stair(-16.65*sign,13.5*sign,levels[k],levels[k+1],1.76,-5.2*sign,1.65)
flush('03 Atrium stairs NW SE')
side=2
for x,z in core:
 for k in range(10):stair(z,-x+3.2,levels[k],levels[k+1],1.53,-4.87,1.48)
 for dx in [-1,1]:
  box('Ivory',z+dx*1.79-.08,z+dx*1.79+.08,-x-3.37,-x+3.27,0,49.8)
 box('Ivory',z-1.9,z+1.9,-x-3.55,-x-3.38,0,49.8)
side=0
flush('04 Core stairs')
for cx,cz in spirals:
 box('Brass',cx-.14,cx+.14,cz-.14,cz+.14,6,21.95)
 for k in range(1,4):
  a,b=levels[k:k+2];n=round((b-a)/.16)
  for j in range(n):
   u=.40+(2*pi-.80)*j/n;v=.40+(2*pi-.80)*(j+1)/n
   def pt(t,r):return (cx+r*cos(t),cz+r*sin(t))
   y=a+(j+1)*(b-a)/n
   solid(Polygon([pt(u,.13),pt(u,2.055),pt(v,2.055),pt(v,.13)]),'Oak',y-.12,y)
   x,z=pt(u,1.97);xx,zz=pt(v,1.97)
   rod('Brass',(x,y+.96,z),(xx,y+.96+(b-a)/n,zz),.065)
   box('Frame',x-.021,x+.021,z-.021,z+.021,y,y+.96)
 for k in range(1,5):
  y=levels[k]
  if k>1:
   solid(Polygon([(cx,cz),(cx+2.16,cz-.91),(cx+2.16,cz+.91)]),'Stone',y-.22,y)
   for j in range(32):
    a=.45+j*(2*pi-.90)/32;b=.45+(j+1)*(2*pi-.90)/32
    rail((cx+2.09*cos(a),y,cz+2.09*sin(a)),(cx+2.09*cos(b),y,cz+2.09*sin(b)))
flush('05 Spiral stairs')

# Central 3 stepped reading platforms and their side steps, plan 32.
for j,h in enumerate([1.5,3,4.5]):
 z=-13.5+9*j
 box('Oak',-13.3,13.3,z,z+9,0,h-.11)
 box('Paving',-13.3,13.3,z,z+9,h-.11,h)
 for sign in [-1,1]:
  x=sign*14.25
  for i in range(10):
   y=h-1.5+(i+1)*.15
   box('Oak',x-.95,x+.95,z+i*.3,z+i*.3+.3,0,y)
  box('Paving',x-.95,x+.95,z+3,z+9,0,h)
  rail((x+sign*.84,h-1.5,z),(x+sign*.84,h,z+3))
 # parallel tables, end panels and lamp strips
 for m in [-1,1]:
  for row in [0,1]:
   x=m*6.5;zz=z+2+3.55*row
   box('Oak',x-5.3,x+5.3,zz-.57,zz+.57,h+.72,h+.79)
   for l in [-5,0,5]:
    box('Wood',x+l-.07,x+l+.07,zz-.52,zz+.52,h,h+.73)
    box('Brass',x+l-.029,x+l+.029,zz-.029,zz+.029,h+.72,h+1.29)
   box('Light',x-5,x+5,zz-.045,zz+.045,h+1.26,h+1.34)
   for i in range(7):
    for d in [-1,1]:
     xx=x+(i-3)*1.45;b=zz+d*.96
     box('Stone',xx-.24,xx+.24,b-.24,b+.24,h+.39,h+.46)
     box('Ivory',xx-.24,xx+.24,b+.21*d-.03,b+.21*d+.03,h+.43,h+.93)
     for l in [-.18,.18]:box('Frame',xx+l-.024,xx+l+.024,b-.16,b+.16,h,h+.4)
 for x in (-12.92,12.92):
  box('Oak',x-.22,x+.22,z,z+9,h,h+1.02)
  box('Light',x-.23,x+.23,z+.1,z+8.9,h+.93,h+.985)
flush('06 Reading platforms')
# Casework groups following the 2F and 3F plans. No claimed count of books or seats.
for side in [0,1]:
 for k in range(1,4):
  y=levels[k]
  for x in [-12,-9,-6,6,9,12]:
   z=-25.2 if side==0 else -20
   box('Oak',x-.22,x+.22,z,z+4.8,y,y+1.75)
   for ss in [-1,1]:
    for j in range(4):
     box('Shade',x+ss*.23-.022,x+ss*.23+.022,z+.06,z+4.74,y+.13+j*.408,y+.45+j*.408)
  for x in [-30,-20,-10,0,10,20,30]:
   for z in [-28,-17]:
    box('Light',x-3,x+3,z-.07,z+.07,levels[k+1]-.4,levels[k+1]-.3)
 for k in (1,2,3):
  y=levels[k]
  for xx in [-18,-10,10,18]:
   z=-29.5
   box('Oak',xx-2.1,xx+2.1,z-.68,z+.68,y+.72,y+.81)
   for a in [-1.85,1.85]:box('Frame',xx+a-.05,xx+a+.05,z-.55,z+.55,y,y+.72)
   for a in [-1.4,0,1.4]:
    for b in (-1,1):
     box('Stone',xx+a-.25,xx+a+.25,z+b-.24,z+b+.24,y+.38,y+.47)
     box('Oak',xx+a-.24,xx+a+.24,z+b+b*.18-.038,z+b+b*.18+.038,y,y+.88)
flush('07 Shelves and ceiling lights')
# clear areas where occupants see from the door to circulation
for side in [0,1]:
 z=-Z+3.45
 for a,b in [(-38.5,-6.9),(6.9,38.5)]:
  glass(a,b,z,6,11.4,18,3)
 half=13.0 if side==0 else 22.5;top=25.8 if side==0 else 21
 glass(-half,half,z,11.4,top,round(half*1.25),6)
 for sign in [-1,1]:
  for u in [7.45,9.15]:
   x=sign*u
   box('Wood',x-.41,x+.41,-Z+.85,-Z+2,6,top)
  x=sign*(half+.1)
  box('Ivory',x-.23,x+.23,-Z,-Z+3.5,6,top)
 for k in range(3 if side==0 else 2):
  yy=top-k*4.35
  for n in range(-8,9):
   x=n*1.46;d=-Z+.1+k*.55
   box('Wood',x-.33,x+.33,d,z,yy-3.82,yy)
   box('Cap',x-.34,x+.34,d-.12,d,yy-3.82,yy-3.14)
   for j in range(3):
    b=.27-j*.078
    box('Wood',x-b,x+b,d-.16,d-.12,yy-3.48+b-.037,yy-3.48+b)
    box('Wood',x-b,x-b+.037,d-.16,d-.12,yy-3.48-b,yy-3.48+b)
    box('Wood',x-b,x+b,d-.16,d-.12,yy-3.48-b,yy-3.48-b+.037)
  box('Wood',-12.5,12.5,z-.65,z,yy-4.04,yy-3.78)
 if side:box('Ivory',-22.5,22.5,-Z-9,-Z+2,0,6.1)
 flush(('North' if side else 'South')+' portal')
 # door group
 for i in range(-4,5):
  x=i*1.7
  box('Frame',x-.052,x+.052,z-.15,z+.08,6,11.4)
 for y in [6.04,9.1,9.38,10.39,11.32]:
  box('Frame',-6.9,6.9,z-.18,z+.09,y-.04,y+.04)
 for i in range(-4,4):
  a=i*1.7+.07;b=a+1.56
  box('Clear',a,b,z-.05,z,9.15,11.35)
  box('Clear',a,b,z-.12,z-.08,6.1,9.05)
  for x in [a,b]:box('Brass',x-.035,x+.035,z-.16,z-.05,6.1,9.06)
  for y in [6.12,7.24,8.99]:box('Brass',a,b,z-.16,z-.07,y,y+.055)
  if i in [-3,-2,-1,0,1,2]:
   x=a+.16 if i%2 else b-.16
   box('Brass',x-.032,x+.032,z-.37,z-.31,6.69,7.85)
   for y in [6.8,7.72]:box('Brass',x-.03,x+.03,z-.35,z-.09,y,y+.06)
 box('Shade',-6.94,6.94,z-.54,z+.45,9.12,9.38)
 box('Light',-6.52,6.52,z-.56,z-.54,9.19,9.225)
 box('Mat',-6.85,6.85,z-.97,z+1,6.01,6.036)
 flush(('North' if side else 'South')+' doors')
side=0
# retain the roof court and clerestory. Remove solid floor masses.
for side in [0,1]:
 for x in [-38,29]:
  box('Stone',x,x+9,-Z+5,-19,25.8,59.35)
 for x in [-31.5,-25,24,31.5]:
  box('Stone',x,x+.3,-Z+4,-17.5,54.6,55.23)
 box('Stone',-38,38,-Z+3.56,-Z+4,54.6,55.05)
flush('08 Roof cores')
side=0
old=(out/'atrium.py').read_text(encoding='utf8')
exec(old[old.index('# Fabric baffles'):old.index("flush('Green baffles')")])
# contrasting key borders at baffle hem
for i in range(-5,6):
 for j in range(-3,4):
  x=i*3.65;z=j*3.55
  for sign in [-1,1]:
   for k in range(2):
    a=x-1.25+k*1.29;b=z+sign*1.36
    for c,d,e,g in [(0,1.19,0,.09),(0,.095,0,1.12),(0,1.08,1.04,1.13),(.98,1.08,.29,1.08),(.3,1.08,.29,.38),(.3,.4,.34,.79),(.3,.76,.7,.79)]:
     box('Mint',a+c,a+d,b-.012,b+.012,21.12+e,21.12+g)
flush('09 Patterned baffles')
exec(old[old.index('# Six floor skylight'):old.index('f.close()')])
f.close()
print(count,groups)

