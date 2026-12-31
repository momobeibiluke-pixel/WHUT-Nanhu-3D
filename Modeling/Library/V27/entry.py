from detail import D,box
def refine_entry(U):
 # Three pairs of full-height leaves. Hardware follows the paired centre seams.
 for i in [68,70,71,16,17,21,22,23,24]:D[i]=[]
 for j in range(-3,4):
  w=.032 if abs(j)==3 else .012
  box(68,j-w,j+w,-26.902,-26.77,6.02,9.01)
 for j in range(-3,3):
  for z in (6.026,8.953):
   box(68,j+.02,j+.98,-26.885,-26.77,z,z+.034)
   for u in (j+.105,j+.895):box(70,u-.092,u+.092,-26.912,-26.766,z-.007,z+.045)
 for j in (-2,0,2):
  for u in (j-.075,j+.075):
   for y in (-27.015,-26.65):
    box(70,u-.015,u+.015,y-.016,y+.016,6.82,7.98)
   for z in (6.91,7.88):box(70,u-.015,u+.015,-27.016,-26.642,z,z+.03)
 box(71,-3.03,3.03,-26.936,-26.76,9.01,9.086)
 # Opaque slab edge INSIDE the lobby. Keep penetrations clear around the two beams.
 for a,b in [(-13,-5.56),(-4.82,4.82),(5.56,13)]:
  box(71,a,b,-26.72,-26.48,9.92,11.36)
  box(72,a,b,-26.60,-26.44,9.855,9.916)
 for a,b in [(-5.56,-4.82),(4.82,5.56)]:box(71,a,b,-26.72,-26.48,9.92,10.54)
 for z in (9.97,10.88):box(64,-13,13,-26.901,-26.78,z-.022,z+.022)
 # Balcony rails visible behind the upper opening lights.
 for a,b in [(-12.98,-5.55),(-4.83,4.83),(5.55,12.98)]:
  n=round((b-a)/.14)
  for j in range(n+1):
   u=a+j*(b-a)/n
   box(64,u-.014,u+.014,-26.22,-26.19,11.38,12.395)
  for z in (11.45,12.395):box(64,a-.015,b+.015,-26.25,-26.16,z-.028,z+.028)
 # Pair of projecting blades flanking each recessed stair light.
 for s in (-1,1):
  for j in range(7):
   u=s*9.20;y=-51.70+2.52*j;z=min(6,(1+6*j)/6)
   b=z-.19;t=z+4.86
   for x in (u-.107,u+.107):box(16,x-.056,x+.056,y-.14,y+.14,b,t)
   box(23,u-.054,u+.054,y-.137,y+.137,b,t-2.84)
   box(23,u-.054,u+.054,y-.137,y+.137,t-.91,t)
   box(17,u-.051,u+.051,y-.087,y+.086,t-2.84,t-.91)
   box(24,u-.053,u+.053,y-.13,y-.086,t-2.78,t-.97)
 # Return guards along the open edges of the side terraces.
 for s in [-1,1]:
  def rail(x1,x2,y1,y2):
   n=round((abs(x2-x1)+abs(y2-y1))/.13)
   for j in range(n+1):
    x=s*(x1+(x2-x1)*j/n);y=y1+(y2-y1)*j/n
    box(64,x-.017,x+.017,y-.017,y+.017,6,7.14)
   for z in (6.07,7.13):
    a,b=sorted((x1*s,x2*s))
    box(64,a-.038,b+.038,min(y1,y2)-.038,max(y1,y2)+.038,z,z+.05)
  rail(10.8,10.8,-36.68,-35.82)
  rail(10.8,19.95,-35.82,-35.82)
 # Recessed plinth, continuous cap and small supports beneath each character.
 box(21,-4.6,4.6,-40.96,-39.03,5.20,5.99)
 box(22,-4.44,4.44,-40.82,-39.07,4.20,5.21)
 for u in (-3.08,.045,3.15):
  for x in (u-.76,u+.76):box(22,x-.10,x+.10,-40.59,-40.37,5.97,6.12)
 U[103]=[(x,y-3.145,z-.68) for x,y,z in U[103]]
 # Staggered low planting, limited to the five entrance beds.
 from math import sin,cos,pi
 import random
 rng=random.Random(271)
 foliage=[]
 def shrub(x,y,h,w,d,t):
  rings=[]
  for row,(r,z) in enumerate(((.67,0),(1,.36),(.79,.71),(.41,.93))):
   ring=[]
   for n in range(9):
    a=(n+.45*(row%2))*2*pi/9;k=r*rng.uniform(.90,1.06)
    ring.append((x+w*k*cos(a),y+d*k*sin(a),h+t*(z+rng.uniform(-.045,.045))))
   rings.append(ring)
  for n in range(9):
   for a,b in zip(rings,rings[1:]):foliage.extend([a[n-1],b[n],a[n],a[n-1],b[n-1],b[n]])
   foliage.extend([rings[3][n-1],(x,y,h+t),rings[3][n],rings[0][n-1],rings[0][n],(x,y,h-.018)])
 D[15]=[]
 for s in [-1,1]:
  for j in range(5):
   a=10.5+.15*j;b=15+j*1.55;h=1.475+1.2*j;y=-51.81+3*j
   for k in range(2):
    n=round((b-a)/.68)+k
    for m in range(n):
     u=a+.44+(b-a-.88)*m/(n-1)
     shrub(s*u,y+.65+.99*k+rng.uniform(-.095,.095),h-.035,rng.uniform(.37,.49),rng.uniform(.42,.57),rng.uniform(.26,.47)+k*.12)
 U[15]=foliage
 # Dark metal sockets meet the riser, even on the top landing.
 for s in [-1,1]:
  for j in range(7):
   u=s*9.20;y=-51.70+2.52*j;z=min(6,(1+6*j)/6)
   box(68,u-.18,u+.18,y-.16,y+.16,z-.024,z+.065)
 # Lobby downlights and the continuous luminous reveal visible over the doors.
 for x in range(-12,13):
  box(72,x-.044,x+.044,-26.69,-26.60,9.816,9.843)
  box(71,x-.055,x+.055,-26.70,-26.50,9.843,9.926)
 for a,b in [(-13,-5.57),(-4.82,4.82),(5.57,13)]:
  box(72,a,b,-26.73,-26.675,9.866,9.93)
