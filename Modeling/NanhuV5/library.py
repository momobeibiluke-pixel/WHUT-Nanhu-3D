"""NH-R20963987. Facade study based on SCUT 36-44, public elevations and photographs."""
import math,struct,collections,random
from pathlib import Path
from math import sin,cos,pi
out=Path(__file__).resolve().parent
f=(out/'Library.bytes').open('wb')
W=84.76;D=72.43
X=W/2;Z=D/2
G=collections.defaultdict(list)
side=0;count=0;groups=[]
def xyz(x,y,z):
 return [(x,y,z),(-x,y,-z),(-z,y,x),(z,y,-x)][side]
def q(m,a,b,c,d):
 for v in [a,b,c,a,c,d]:G[m].extend(xyz(*v))
def box(m,x,r,z,s,y,t):
 assert x<r and z<s and y<t,(x,r,z,s,y,t)
 a,b,c,d=(x,y,z),(r,y,z),(r,y,s),(x,y,s)
 e,h,i,j=(x,t,z),(r,t,z),(r,t,s),(x,t,s)
 for vs in [(a,e,h,b),(b,h,i,c),(c,i,j,d),(d,j,e,a),(e,j,i,h),(a,b,c,d)]:q(m,*vs)
def flush(k):
 global count
 for m,pts in G.items():
  for i in range(0,len(pts),180000):
   ar=pts[i:i+180000]
   name=(k+'/'+m).encode()
   f.write(struct.pack('<II',len(name),len(ar)));f.write(name);f.write(struct.pack('<%df'%len(ar),*ar))
   count+=len(ar)//9
 G.clear();groups.append(k)
def glass(x,r,z,y,t,n,rows=1):
 box('Glass',x,r,z,z+.15,y,t)
 for i in range(n+1):
  u=x+(r-x)*i/n
  box('Frame',u-.04,u+.04,z-.07,z,y,t)
 for j in range(1,rows):
  v=y+(t-y)*j/rows
  box('Frame',x,r,z-.075,z,v-.045,v+.045)
def slab(x,r,z,s,y):box('Stone',x,r,z,s,y-.26,y)
# Main volumes behind articulated screens
box('Core',-X+4,X-4,-Z+4,Z-4,6,30.25)
for side in [0,1]:
 box('Core',-X+4,X-4,-Z+4,-18,30.24,54.55)
 slab(-X+4,X-4,-Z+4,-18,54.6)
 for x in [-X+4,X-13]:
  box('Stone',x,x+9,-Z+5,-14.5,30.3,59.35)
 for x in [-X+4,X-9]:
  box('Core',x,x+5,-18,0,30.3,53.85)
 slab(-X+4,-X+9,-18,0,54)
 slab(X-9,X-4,-18,0,54)
 for x in [-X+4,X-4]:
  box('Stone',x-.45,x+.45,-Z+3,-Z+4,6,11.4)
 glass(-X+4,X-4,-Z+3.7,6,11.4,45,3)
 for j in [-32,-23,-14,14,23,32]:
  box('Wood',j-.5,j+.5,-Z+2,-Z+3.55,6,11.4)
flush('Structure')
# Elevation discontinuities, bottom to top, measured on the two different drawings.
south=[[],[(225,278),(540,589)],[],[(171,252),(485,564)],[(330,435)],[(566,645)],[(462,538)],[(304,383)],[(171,226),(434,511)],[]]
north=[[],[],[],[(283,390)],[(521,602)],[(229,310)],[(574,656)],[(173,283)],[(470,549)],[]]
for side in [0,1]:
 name=['South','North'][side];z=-Z
 cols=56;pitch=(W-1.15)/cols
 for j in range(10):
  y=11.4+j*4.8
  portal=(13 if not side else 22.5) if j<(3 if side==0 else 2) else 0
  gaps=(north if side else south)[j]
  for a,b in ([(-X,-portal),(portal,X)] if portal else [(-X,X)]):
   glass(a+.05,b-.05,z+3.7,y,y+4.8,max(1,round((b-a)/1.52)),2)
   box('Ivory',a,b,z+.005,z+3.8,y,y+.84)
   box('Ivory',a,b,z,z+3.8,y+4.22,y+4.8)
  for i in range(cols+1):
   x=(i-cols/2)*pitch
   px=(416 if side else 408)+x/W*(502 if side else 492)
   if abs(x)<portal or any(l<px<r for l,r in gaps):continue
   # Use visible outside face and a recessed return on every pier
   a=max(-X,x-.33);b=min(X,x+.33)
   box('Ivory',a,b,z-.015,z+3.7,y+.83,y+4.23)
  for sign in [-1,1]:
   x=sign*(X-.32)
   box('Ivory',x-.32,x+.32,z-.02,z+3.6,y,y+4.8)
 flush(name+' fins')
 # portal curtain wall and bracket beam heads
 half=22.5 if side else 13
 top=21 if side else 25.8
 glass(-half,half,z+3.42,6,top,round(half*1.35),round((top-6)/1.75))
 for x in [-5.5,0,5.5]:
  box('Shade',x-2.6,x+2.6,z+3.18,z+3.4,6,9.4)
  glass(x-2.48,x+2.48,z+3.12,6.1,9.25,4,2)
 for sign in [-1,1]:
  for dx in [6.6,8.3]:
   a=sign*dx
   box('Wood',a-.4,a+.4,z+1,z+2,6,top)
  a=sign*(half+.17)
  box('Ivory',a-.28,a+.28,z,z+3.45,6,top)
 for k in range(2 if side else 3):
  high=top-k*4.35
  for n in range(-8,9):
   a=n*1.46
   box('Wood',a-.33,a+.33,z+.14+k*.48,z+3.55,high-3.72,high)
   box('Cap',a-.32,a+.32,z+.09+k*.48,z+.14+k*.48,high-3.71,high-3.09)
   box('Wood',a-.23,a+.23,z-.04+k*.48,z+.09+k*.48,high-3.64,high-3.18)
  box('Wood',-12.6,12.6,z+2,z+2.5,high-3.94,high-3.64)
 if side:
  box('Ivory',-22.5,22.5,z-9,z+2,.02,6.1)
  for x in [-27,27]:
   glass(x-4,x+4,z-6,0,4,6,2)
 flush(name+' portal')
# East and west panels. Simplified open fretwork, not transcribed lettering.
for side in [2,3]:
 z=-X;label='East' if side==2 else 'West'
 glass(-Z+4,Z-4,z+3.7,6,11.4,38,3)
 for j in range(10):
  y=11.4+4.8*j
  spans=[(-Z,Z)] if j<2 else [(-Z,-12.3),(12.3,Z)]
  for a,b in spans:
   box('Ivory',a,b,z,z+4,y,y+.87)
   box('Ivory',a,b,z+.01,z+4,y+4.18,y+4.8)
   glass(a,b,z+3.52,y+.86,y+4.18,round((b-a)/1.6),2)
   n=round((b-a)/1.58)
   for i in range(n+1):
    x=a+(b-a)*i/n
    if (j==8 and -20<x<-12.5) or (j==5 and x<-23) or (j==7 and x>28) or (j==3 and 13<x<21):continue
    box('Ivory',max(a,x-.33),min(b,x+.33),z-.02,z+3.65,y+.86,y+4.2)
 for j in range(7):
  h=21+j*4.8
  glass(-12.3,12.3,z+3.55,h,h+4.8,15,2)
  box('Shade',-12.3,12.3,z+.32,z+3.7,h,h+.27)
  box('Wood',-12.4,12.4,z-.1,z+.35,h,h+.2)
 for j in range(9):
  x=-12.32+3.08*j
  box('Wood',x-.09,x+.09,z-.14,z+.25,21,54.6)
 flush(label+' returns')
 for j in range(14):
  for i in range(8):
   x=-12.32+3.08*i;y=21+2.4*j
   for a,b in [(.08,.1),(.56,.47),(1.04,.84)]:
    box('Copper',x+a,x+3.08-a,z-.16,z+.08,y+b,y+b+.108)
    box('Copper',x+a,x+a+.105,z-.15,z+.08,y+b,y+2.4-b)
    box('Copper',x+2.975-a,x+3.08-a,z-.15,z+.08,y+b,y+2.4-b)
    if (i+j)%2:box('Copper',x+a,x+3.08-a,z-.16,z+.08,y+2.29-b,y+2.4-b)
 flush(label+' bronze screen')

side=0
# Atrium roof at the 7F section, inside-facing facades and paired roof gardens
slab(-38.5,38.5,-18,18,30.5)
box('Sky',-28.8,28.8,-14.6,14.6,30.5,30.64)
for i in range(-18,19):
 a=i*1.6
 box('Frame',a-.05,a+.05,-14.65,14.65,30.64,30.77)
for j in range(-9,10):
 b=j*1.6
 box('Frame',-28.8,28.8,b-.06,b+.06,30.65,30.8)
for side in [0,1]:
 for j in range(5):
  y=30.6+4.8*j
  glass(-29.4,29.4,-17.85,y,y+4.8,36,2)
  box('Ivory',-29.4,29.4,-18,-16.95,y,y+.93)
  for i in range(-18,19):
   a=i*1.58
   box('Ivory',a-.36,a+.36,-17.8,-16.95,y+.92,y+4.8)
 for k in range(4):
  y=30.6+4.8*k
  glass(-14.55,14.55,33.1,y,y+4.8,18,2) if False else None
 box('Stone',-23,23,-25,-17.8,54.59,54.83)
 box('Lawn',-22,22,-24.3,-18.5,54.83,54.99)
 for x in [-15,-10,9,15]:
  box('Wood',x-.11,x+.11,-21.5,-21.28,54.99,56.3)
  for i in range(8):
   def v(n,r,h):return (x+r*cos(pi*n/4),h,-21.4+r*sin(pi*n/4))
   q('Leaves',v(i,.8,55.88),v(i,1.6,56.95),v(i+1,1.6,56.95),v(i+1,.8,55.88))
   q('Sage',v(i,1.6,56.95),v(i,.1,58),v(i+1,.1,58),v(i+1,1.6,56.95))
 for x in [-25,25]:
  box('Shade',x-3,x+3,-18.2,-16.8,54.6,58.8)
for side in [2,3]:
 for k in range(5):
  h=30.6+k*4.8
  glass(-14.5,14.5,-33.35,h,h+4.8,18,2)
  box('Wood',-14.5,14.5,-33.55,-32.9,h,h+1.05)
  for i in range(-9,10):
   a=i*1.58
   box('Wood',a-.12,a+.12,-33.35,-32.92,h+1,h+4.8)
flush('Court')
side=0
# stepped approach aligned to south portal
for n in range(36):
 a=-Z-15.7+n*.42
 box('Paving',-10.7,10.7,a,a+.42,0,(n+1)/6)
box('Paving',-10.7,10.7,-Z-.58,-Z+3.55,0,6.01)
for sign in [-1,1]:
 for i in range(5):
  x=sign*(11.5+i*.15);z=-Z-15.6+i*3
  box('Stone',x-1,x+1,z,z+3.1,0,1.2*(i+1)+.18)
  box('Lawn',x-.85,x+.85,z+.1,z+3,1.2*(i+1)+.18,1.2*(i+1)+.37)
  a=sign*9.7
  box('Wood',a-.10,a+.10,z+.15,z+.36,i*1.2,i*1.2+3)
  box('Cap',a-.13,a+.13,z+.1,z+.4,i*1.2+2.9,i*1.2+3.14)
flush('Entry stair')
f.close()
print(count,groups)

