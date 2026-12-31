from detail import box
from math import sin,cos,pi
from statistics import mean
def east(D,U):
 # One frame, with shared datums for the pierced sheet, tie backs and landing.
 cy=3.60
 w=23.78
 l,r=cy-w/2,cy+w/2
 b,t=23.98,54.35
 U[105]=[(x,cy+(y-3.12)*w/24.64,b+(z-23.92755)*(t-b)/30.63980) for x,y,z in U[105]]
 for i in [6,7,104,106,107]:D[i]=[]
 for y in (l,r):
  box(104,42.16,42.69,y-.078,y+.078,b-.08,t+.08)
 for z in (b,t):
  box(104,42.16,42.69,l-.078,r+.078,z-.08,z+.08)
 for j in range(1,8):
  y=l+w*j/8
  box(106,42.32,42.655,y-.042,y+.042,b,t)
 for j in range(1,7):
  z=b+(t-b)*j/7
  box(107,42.18,42.72,l,r,z-.064,z+.064)
 for z in (25.8,30.6,35.4,40.2,45.0,49.8):
  box(6,38.60,42.22,l-.66,r+.66,z-.08,z+.10)
  for y in (l,r):box(7,41.84,42.29,y-.69,y+.69,z-.13,z+.13)
 for y in [cy-4.38,cy+4.38]:
  box(7,41.84,42.50,y-.285,y+.285,21.30,b+.02)
 box(6,38.58,42.31,l-.62,r+.62,21.05,21.36)
 # Recessed rail below the panel, as in the detail photo.
 def rail(x,y0,y1,z,h,step):
  count=round((y1-y0)/step)
  for k in range(count+1):
   y=y0+(y1-y0)*k/count
   box(64,x-.021,x+.021,y-.017,y+.017,z,z+h)
  for z1 in (z+.06,z+h):box(64,x-.036,x+.036,y0-.02,y1+.02,z1-.023,z1+.023)
 rail(41.64,l-.55,r+.55,21.36,1.03,.17)
 for j in range(-4,5):
  y=j*7.62
  box(65,38.46,40.16,y-1.02,y+1.02,6,11.4)
 rail(42.20,-32.42,32.42,6,1.14,.145)
 # Tiered planting at the edge of the east light well. Leave the well open.
 def masonry(x1,x2,y1,y2,z1,z2):
  box(26,x1,x2,y1,y2,z1,z2)
 for x,z,base in [(51.99,2.55,0.01),(50.80,3.85,2.55),(49.22,5.10,3.85)]:
  masonry(47.83,min(x,50.86),-24.40,23.32,base,z)
  masonry(47.815 if z>5 else (49.22 if z>3 else 50.8),x+.02,-24.40,23.32,z,z+.064)
 for x1,x2,z in [(47.95,49.10,5.10),(49.36,50.65,3.85),(50.95,51.90,2.55)]:
  box(18,x1,x2,-24.23,23.16,z+.063,z+.077)
 U[18]=list(__import__('recess').raw[18])+D.pop(18)
 U[26]=list(__import__('recess').raw[26])+D.pop(26)
 # Continue existing planting, with the same species meshes, along the missing courses.
 for i,N in [(19,42),(20,84)]:
  old=U[i];add=[]
  for j,(x,z) in enumerate(((51.39,2.55),(50.1,3.85),(48.51,5.10))):
   for k in range(27):
    idx=(k+9*j)%26
    shrub=old[idx*N:idx*N+N]
    base=U[19][idx*42:idx*42+42]
    a,b,c=zip(*base)
    h=min(c);u=mean(a);v=mean(b)
    add.extend((x+(xx-u)*.86,-23.52+k*1.765+(yy-v)*1.17,z+.076+(zz-h)*.93) for xx,yy,zz in shrub)
  U[i]=old+add

