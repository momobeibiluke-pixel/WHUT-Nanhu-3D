from detail import D,box
from source9 import read
raw={int(k.split('|')[0]):v for k,c,v in read()}
def clip(poly,axis,b,sign):
 out=[]
 for a,p in zip(poly[-1:]+poly[:-1],poly):
  x,y=(a[axis]-b)*sign,(p[axis]-b)*sign
  if x*y<0:out.append(tuple(i+(j-i)*x/(x-y) for i,j in zip(a,p)))
  if y>=0:out.append(p)
 return out
def cut(v):
 for j in range(0,len(v),3):
  q=v[j:j+3]
  if min(p[2] for p in q)>6.1 and max(p[2] for p in q)<25.4 and min(p[1] for p in q)<-26.8:
   for a,b,s in [(0,-13,-1),(0,13,1),(1,-26.8,1)]:
    poly=clip(q,a,b,s)
    for t in range(1,len(poly)-1):yield from [poly[0],poly[t],poly[t+1]]
    q=clip(q,a,b,-s)
  else:yield from q
extra={27:list(cut(raw[27]))}
for i in [28,58,60,61,62]:
 v=raw[i];extra[i]=[]
 for j in range(0,len(v),36):
  a=v[j:j+36];x,y,z=zip(*a)
  if max(x)>-12.99 and min(x)<12.99 and min(y)<-26.7 and min(z)<25.4 and max(z)>6.01:continue
  extra[i]+=a
extra[73]=[(x,y+5.92,z) for x,y,z in raw[73]]
for i in (63,64,68,69,70,71,72):D[i]=[]
# Photo 70: 26 intervals across the recessed front. Leave penetrations for the two returns.
for j in range(-13,13):
 x=j+.5
 def pane(b,t,i=63):
  box(i,j+.012,j+.988,-26.835,-26.807,b,t)
 if j in (-6,-5,4,5):
  pane(6,10.535)
  pane(11.29,11.4)
  if j==5:box(63,5.59,5.99,-26.835,-26.807,10.535,11.29)
  elif j==4:box(63,4.01,4.82,-26.835,-26.807,10.535,11.29)
  elif j==-5:box(63,-4.82,-4.01,-26.835,-26.807,10.535,11.29)
  else:box(63,-5.99,-5.59,-26.835,-26.807,10.535,11.29)
 elif abs(x)<3:
  pane(6.035,8.99,69)
  pane(9.015,11.4,69)
 else:pane(6,11.4,69 if abs(x)<6 else 63)
 pane(11.4,25.52)
for j in range(-13,14):
 b=9 if abs(j)<3 else 6
 if abs(j)==5:
  box(64,j-.023,j+.023,-26.9,-26.765,b,10.54)
  b=11.284
 box(64,j-.023,j+.023,-26.9,-26.765,b,25.52)
for h in (6.04,6.91,9,11.38,12.44,13.45,14.65,15.45,16.28,17.45,18.47,19.5,20.7,21.55,22.56,23.7,24.7,25.46):
 if h<9:
  for s in (-1,1):box(64,*sorted([s*3,s*13]),-26.90,-26.78,h-.024,h+.024)
 else:box(64,-13,13,-26.90,-26.78,h-.024,h+.024)
for s in [-1,1]:
 def wall(i,l,r,y,b,z,t):
  x,u=sorted([s*l,s*r]);box(i,x,u,y,b,z,t)
 wall(28,13,13.27,-32.99,-26.74,11.4,25.55)
 wall(63,13,38.5,-32.76,-32.73,6,11.4)
 wall(63,12.97,13,-32.74,-26.80,6,11.4)
 for j in range(21):wall(64,12.975+j*1.275,13.025+j*1.275,-32.82,-32.69,6,11.4)
 for j in range(6):wall(64,12.90,13.035,-32.78+j*1.18,-32.73+j*1.18,6,11.4)
 for h in (6.04,6.91,9,10.2,11.36):
  wall(64,13,38.5,-32.82,-32.71,h-.025,h+.025)
  wall(64,12.90,13.035,-32.78,-26.80,h-.025,h+.025)
 # Entrance stile and handle pair
 wall(68,1.968,2.032,-26.945,-26.73,6,9.05)
 for x in (.92,1.08):
  wall(70,x-.016,x+.016,-27.02,-26.986,6.81,7.96)
  for h in (6.88,7.89):wall(70,x-.016,x+.016,-27.0,-26.83,h,h+.028)
for j in range(-2,3):box(68,j-.014,j+.014,-26.89,-26.78,6,9)
for h in (6.03,8.985):box(68,-2,2,-26.93,-26.76,h-.025,h+.025)
box(71,-2.03,2.03,-26.94,-26.76,9.015,9.10)
# Recessed strips apparent behind the curtain wall. Positions estimated.
for h in (10.94,15.72):
 for y in (-24.8,-21.2,-17.6):
  for x in range(-12,13,2):
   box(72,x-.062,x+.062,y,y+1.95,h,h+.04)
extra[28]+=D.pop(28)

# Narrow inset opening sashes visible in photo 70.
for s in (-1,1):
 for j in (1,3,7,9,11):
  l,r=sorted((s*j,s*(j+1)))
  for h in (12.43,13.42):
   box(64,l+.026,r-.026,-26.947,-26.89,h-.035,h+.035)
  for x in (l+.05,r-.05):
   box(64,x-.024,x+.024,-26.947,-26.89,12.45,13.41)
 for j in (9,11):
  l,r=sorted((s*j,s*(j+1)))
  box(64,l+.02,r-.02,-26.947,-26.89,7.85,7.91)
  for x in (l+.05,r-.05):
   box(64,x-.024,x+.024,-26.947,-26.89,6.91,7.88)
