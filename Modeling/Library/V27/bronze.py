from detail import D,box
import pickle
from source9 import read
seal,side=pickle.load(open('profiles.pkl','rb'))
for i in (65,67,*range(104,115)):D[i]=[]
def end(x,y,z):
 # Recessed square end panel and raised rim.
 box(67,x-.372,x+.372,y,y+.106,z,z+.744)
 for a in [x-.372,x+.333]:box(113,a,a+.039,y-.052,y,z,z+.744)
 for h in (z,z+.705):box(113,x-.333,x+.333,y-.052,y,h,h+.039)
pitch=1.485
# Alternating axes at both levels. All distances estimated from photo.
axes=[j*pitch for j in range(-8,9)]
heads=[(j+.5)*pitch for j in range(-8,8)]
levels=[(20.18,-36.45,-35.18),(15.10,-35.18,-33.83)]
assert all(abs((l+r)/2-h)<1e-6 for l,r,h in zip(axes,axes[1:],heads))
for side_index,s in enumerate([-1,1]):
 mid=s*3.5*pitch
 end(mid,-34.30,10.54)
 box(251+side_index,mid-.372,mid+.372,-34.20,-25.35,10.54,11.284)
 for x in (s*15,s*22.9,s*34.6):box(65,x-.39,x+.39,-35.1,-32.81,6,11.4)
def soffits():
 for row,(z,front,d) in enumerate(levels):
  for j,x in enumerate(axes):
   if row==1 and abs(j-8) in (3,4):continue
   yield x,d,z,(0.92 if row==0 else 0.85)
for row,(z,front,d) in enumerate(levels):
 for k,x in enumerate(heads):
  box(261+k if row else 112,x-.372,x+.372,front+.102,-26.84,z,z+.744)
  end(x,front,z)
 for j,x in enumerate(axes):
  top=25.21 if row==0 else levels[0][0]-.90
  # Separate square posts with open gaps above the projecting beams.
  if row==0:box(201+j,x-.372,x+.372,d,d+.744,z,top)
  elif j in (4,5,11,12):
   box(241+(4,5,11,12).index(j),x-.372,x+.372,d,d+.744,6,top)
  else:
   axis=[a for a in range(17) if a not in (4,5,11,12)].index(j)
   box(221+axis,x-.372,x+.372,d,d+.744,z-.85,top)
 # Recessed transverse tie through the interleaved ends.
 for depth in (-27.65,):
  box(112,-12.22,12.22,depth,depth+.58,z+.04,z+.70)
# The downward seals cap individual hanging posts, not deep fins.
for k,(x,d,z,drop) in enumerate(soffits()):
 if k<17:
  # Carry the middle upright back to the upper step.
  box(281+k,x-.372,x+.372,d,levels[1][2]+.744,z-drop,z)

# East and west frames. Outward X, clockwise sign convention.
U2={114:[],78:[]}
for s,frame,face,posts,rails in [(1,104,105,106,107),(-1,108,109,110,111)]:
 def slat(i,a,b,c,d,w,t):
  x,r=sorted((s*w,s*t));box(i,x,r,a,b,c,d)
 for a in (-12.44,12.26):slat(frame,a,a+.18,20.9,54.7,42.18,42.69)
 for h in (20.9,54.53):slat(frame,-12.3,12.3,h,h+.17,42.18,42.69)
 for j in range(1,8):
  a=-12.32+j*3.08
  slat(posts,a-.045,a+.045,21,54.6,42.45,42.67)
 for j in range(1,14):
  z=21+2.4*j;slat(rails,-12.32,12.32,z-.045,z+.045,42.44,42.665)
 U2[face]=[(s*(42.55+w),s*24.64*u,37.8+33.6*v) for u,v,w in side]
# Convert legacy boxes (Unity winding) into Blender-native triangles.
def stamp(x,y,z,s,target,scale):
 U2[target].extend((x+s*scale*u,y-s*(w+.004),z+scale*v) for u,v,w in seal)
for j in range(0,len(D[67]),36):
 x,y,z=D[67][j];stamp(x+.372,y,z+.372,1,114,.656)
v=next(v for k,c,v in read() if k.startswith('78|'))
for j in range(0,len(v),36):
 a=v[j:j+36];x,y,z=zip(*a);stamp(sum(x)/36,max(y),sum(z)/36,-1,78,.6)
U2[78].extend(p for i in range(0,len(v),3) for p in reversed(v[i:i+3]))
# Underside panels visible in photo 70. The front edge faces the approach.
for x,front,z,drop in soffits():
  h=z-drop;d=front+.372
  box(67,x-.36,x+.36,d-.36,d+.36,h-.02,h+.008)
  for u in [-.36,.325]:
   box(113,x+u,x+u+.035,d-.36,d+.36,h-.05,h-.02)
   box(113,x-.325,x+.325,d+u,d+u+.035,h-.05,h-.02)
  U2[114].extend((x+.625*u,d-.625*v,h-.023-w) for u,v,w in seal)

parts={}
for first,count,label,mat in [(201,17,'Upper post',65),(221,13,'Middle post',65),(241,4,'Ground post',65),(251,2,'Lobby beam',112),(261,16,'Lower beam',112),(281,17,'Upper return',65)]:
 for k in range(count):
  i=first+k
  parts[i]=(f'{label} {k+1:02d}',mat)
  assert len(D[i])==36
