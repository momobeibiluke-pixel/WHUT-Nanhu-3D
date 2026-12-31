from detail import D,box
from recess import raw
from bronze import U2,stamp
from statistics import mean

def refine(U):
 # East face: align the asymmetric east bays with the daylight front photo.
 for i in range(104,112):
  a=U if i in U else D
  a[i]=[(x,y+(3.12 if i<108 else 0),54.65+(z-54.65)*.913) for x,y,z in a[i]]
 for side in [-1,1]:
  off=3.12 if side==1 else 0
  for v in (-8.8,0,8.8):
   x,r=sorted((side*42.19,side*42.53))
   box(104 if side==1 else 108,x,r,v+off-.16,v+off+.16,21.0,24.02)
 for i in (3,4):
  def adjust(x,y,z):
   return x,(y+3.12*min(1,max(0,(32.48-abs(y))/19.99)) if z>=20.9 else y),z
  U[i]=[adjust(*p) for p in U[i]]
 # The northern portal in the elevation has a single lintel and 15 returns.
 for i in (74,75,76,79,80,81,82,83):D[i]=[]
 U[78]=U2[78]=[]
 for s in (-1,1):
  def mirror(i,a,b,c,d,h,t):
   box(i,*sorted((a*s,b*s)),c,d,h,t)
  mirror(76,11.92,14.08,32.67,36.19,6,17.82)
  mirror(76,13.27,14.06,32.67,35.14,17.81,20.98)
  mirror(76,4.26,4.87,32.68,35.13,17.81,20.98)
  mirror(74,3,38.56,32.59,32.63,6,11.4)
  for x in [3+j*35.5/28 for j in range(28)]:
   mirror(75,x-.03,x+.03,32.62,32.71,6,11.4)
  for h in (6.04,6.91,9,10.2,11.36):
   mirror(75,3,38.55,32.62,32.71,h-.025,h+.025)
  for x in (.9,1.1):
   mirror(81,x-.023,x+.023,32.78,32.83,6.8,7.94)
 box(76,-14.08,14.08,32.65,36.2,16.08,17.84)
 for j in range(-7,8):
  x=j*1.53
  box(76,x-.39,x+.39,32.67,36.63,15.33,16.12)
  box(78,x-.393,x+.393,36.625,36.7,15.32,16.11)
  stamp(x,36.7,15.715,-1,78,.68)
 U[78].extend(p for i in range(0,len(D[78]),3) for p in reversed(D[78][i:i+3]))
 # Rear glass screen and door bay, aligned with the plan.
 box(74,-22.53,22.53,32.59,32.63,11.4,21)
 for j in range(-24,25):
  x=j*22.5/24
  box(75,x-.027,x+.027,32.62,32.71,11.4,21)
 for h in (11.4,12.35,13.25,15.95,17.84,18.7,20.78):
  box(75,-22.53,22.53,32.62,32.71,h,h+.06)
 box(80,-3,3,32.61,32.66,6.02,11.4)
 for x in range(-3,4):box(79,x-.035,x+.035,32.66,32.76,6,11.4)
 for h in (6.04,8.7,10.2,11.36):box(79,-3,3,32.66,32.76,h,h+.056)
 box(82,-3,3,32.65,32.9,8.76,8.91)
 box(83,-2.98,2.98,32.86,32.91,8.77,8.8)
 # keep north slab edges behind glass
 U[27]=[(x,min(y,32.55) if 10<z<22 else y,z) for x,y,z in U[27]]
 # Inner courtyard: end screens, roof garden rails and recessed shade strips.
 U[96]=U[96][:288]
 D[93]=list(raw[93]);D[99]=list(raw[99])
 for s in (-1,1):
  def end(i,x,r,a,b,z,h):
   box(i,*sorted((x*s,r*s)),a,b,z,h)
  for j in range(6):
   z=25.8+4.8*j
   end(93,32.42,33.17,-14.5,14.5,z,z+.87)
   for k in range(19):
    y=(k-9)*1.56
    end(93,32.42,33.17,y-.37,y+.37,z+.86,z+4.81)
  end(93,32.42,33.17,-14.5,14.5,54.5,54.8)
  for sign in (-1,1):
   u,v=sorted((sign*12.9,sign*17.86))
   end(99,22.86,29.45,u,v,25.8,55.12)
  a,b=sorted((s*17.93,s*18.03))
  for z in (54.86,55.85):
   box(90,-22.95,22.95,a,b,z,z+.065)
  for j in range(-90,91):
   x=j*.252
   box(90,x-.018,x+.018,a,b,54.84,55.89)
  y,r=sorted((s*17.78,s*24.97))
  box(93,-22.95,22.95,y,r,58.99,59.21)
  for j in range(-4,5):
   x=5.36*j
   box(93,x-.12,x+.12,*sorted((s*18.21,s*18.46)),54.8,59.02)
 # Transparent skylight: shorten the overly heavy checkerboard bars.
 D[90]=list(raw[90])+D[90]
 D[89]=list(raw[89])
 for j in range(0,50*36,36):
  a=D[90][j:j+36];x,y,z=zip(*a)
  u=(min(x)+max(x))/2;v=(min(y)+max(y))/2
  D[90][j:j+36]=[(u+(r-u)*.49 if max(x)-min(x)<.3 else r,v+(q-v)*.49 if max(y)-min(y)<.3 else q,h) for r,q,h in a]
 # Retain planting centres on the existing five terraces, increase canopy coverage.
 for i,n in ((19,42),(20,84)):
  U[i]=[]
  for j in range(0,len(raw[i]),n):
   a=raw[i][j:j+n]
   b=raw[19][j//n*42:j//n*42+42]
   x,y,z=zip(*b);u=mean(x);v=mean(y);h=min(z)
   scale=1.55+.22*((j//n)%4)
   U[i].extend((u+(r-u)*scale,v+(q-v)*scale,h+(t-h)*1.38) for r,q,t in a)
 # Shared corners. Use one return mullion where the two panes meet.
 for side,gi,fi in [(1,3,4),(-1,8,9)]:
  def block(i,l,r,y,b,z,t):
   box(i,*sorted((side*l,side*r)),y,b,z,t)
  # The ground floor and upper floors step back by different amounts.
  block(63,38.49,38.52,-32.74,32.62,6,11.4)
  for end in (-32.745,32.615):
   block(64,38.445,38.584,end-.062,end+.062,6,11.4)
  for j in range(1,51):
   a=-32.745+j*(32.615+32.745)/51
   block(64,38.47,38.574,a-.025,a+.025,6,11.4)
  for h in (6.04,6.91,9,10.2,11.36):
   block(64,38.47,38.574,-32.745,32.615,h-.025,h+.025)
  # Trim to the inner edge of the white fins. Omit old detached end strips.
  U[gi]=[]
  offset=3.60 if side==1 else 0
  cutL=offset-12.39;cutR=offset+12.39
  block(gi,38.51,38.63,-32.43,32.43,11.35,54.6)
  block(gi,38.51,38.63,-32.43,cutL,54.6,59.35)
  block(gi,38.51,38.63,cutR,32.43,54.6,59.35)
  U[gi]=D.pop(gi)
  U[fi]=[]
  for j in range(1,42):
   q=-32.43+j*64.86/42
   block(fi,38.602,38.699,q-.037,q+.037,11.36,54.60 if cutL<q<cutR else 59.32)
  for j in range(21):
   h=11.4+2.4*j
   if j<=18:block(fi,38.6,38.696,-32.43,32.43,h-.042,h+.042)
   else:
    block(fi,38.6,38.696,-32.43,cutL,h-.042,h+.042)
    block(fi,38.6,38.696,cutR,32.43,h-.042,h+.042)
  for q in (cutL,cutR):block(fi,38.535,38.702,q-.05,q+.05,54.55,59.36)
  for q in (-32.43,32.43):
   block(fi,38.535,38.702,q-.081,q+.081,11.36,59.31)
  U[fi].extend(D.pop(fi))
  # Return the glazing into the soffit at the change of plane
  block(64,38.43,38.6,-32.78,32.68,11.31,11.405)
 for k in (0,1,100,101):
  U[k]=[(max(-38.59,min(38.59,x)),y,z) for x,y,z in U[k]]
 # Slab noses no longer protrude through the glass.
 U[27]=[(min(38.51,max(-38.51,x)),min(32.36,max(-32.32,y)),z) if z>10 else (x,y,z) for x,y,z in U[27]]
 from court import details
 details(D,U)
 from east import east
 east(D,U)
 return U
