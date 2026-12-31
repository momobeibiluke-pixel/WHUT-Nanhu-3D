from detail import box
def details(D,U):
 # West return at the southwest end, set behind the face of the overhang.
 for y in (-32.18,-24.95):
  box(65,-40.10,-38.50,y-.46,y+.46,6,11.4)
 def chunks(v):
  for j in range(0,len(v),36):yield v[j:j+36]
 # Both broad window openings occupy the bottom two levels.
 old=D[93];D[93]=[]
 for a in chunks(old):
  x,y,z=zip(*a)
  if min(x)>32 and min(z)>49.79 and min(z)<54.49:continue
  if (min(y)>16.8 or max(y)<-16.8) and max(z)<35.42 and max(x)<=29.41 and min(x)>=-29.41:continue
  D[93].extend(a)
 # East end, wider modules and a recessed upper screen.
 box(93,32.42,33.17,-14.5,14.5,49.80,50.50)
 for j in range(-4,5):
  y=j*3.12
  box(93,32.42,33.17,y-.30,y+.30,50.5,54.5)
 # Reuse only the upper course of the project's pierced screen at the inner end.
 U[99]=D.pop(99)
 D[99]=[]
 from bronze import side
 for j in range(0,len(side),3):
  tri=side[j:j+3]
  if min(t[1] for t in tri)<.355:continue
  for u,v,w in reversed(tri):
   U[99].append((33.14-w,25*u,50.45+27*(v-.355)))
 # Set back glazing and mullions for the left-hand terrace. Camera looks east.
 for i in (91,92):
  v=U[i];U[i]=[]
  for a in chunks(v):
   x,y,z=zip(*a)
   if min(y)>17.6 and max(z)<35.42 and min(x)>-30 and max(x)<30:
    U[i].extend((x,y-3.44,z) for x,y,z in a)
   else:U[i].extend(a)
 for left in (True,False):
  y=13.51 if left else -16.95
  def wall(i,x,r,lo,hi,f=0,b=.85):
   u,v=sorted([y+q*(1 if left else -1) for q in (f,b)])
   box(i,x,r,u,v,lo,hi)
  first,last=(1,7) if left else (5,10)
  a=first*1.58+.36;b=last*1.58-.36
  wall(93,-29.4,29.4,25.80,26.37)
  wall(93,-29.4,29.4,34.50,35.4)
  for j in range(-18,19):
   if first<j<last:continue
   x=1.58*j
   wall(93,x-.36,x+.36,26.37,34.5)
  for j in range(1,6):
   x=a+(b-a)*j/6
   wall(90,x-.032,x+.032,26.36,34.52,.66,.81)
  for j in range(1,6):
   h=26.37+j*(34.50-26.37)/6
   wall(90,a,b,h-.035,h+.035,.66,.81)
 # Continuous narrow landing above the lower wall, slim metal guard.
 box(93,-23,23,13.51,17.84,35.07,35.40)
 for h in (35.48,36.38):
  box(90,-22.96,22.96,13.59,13.66,h,h+.054)
 for j in range(-95,96):
  x=j*.241
  box(90,x-.017,x+.017,13.60,13.65,35.4,36.40)
 # Pull the intermediate slab back from the two new glazed reveals.
 from recess import clip
 # Keep the bottom and top faces closed by moving the edge only inside the reveal.
 def inset(v):
  for j in range(0,len(v),3):
   tri=v[j:j+3]
   if min(p[2] for p in tri)<30.29 or max(p[2] for p in tri)>30.61:
    yield from tri;continue
   pieces=[tri]
   for x in (7.9,8.19,15.55,15.81):
    new=[]
    for poly in pieces:
     if min(q[0] for q in poly)<x<max(q[0] for q in poly):new.extend([clip(poly,0,x,1),clip(poly,0,x,-1)])
     else:new.append(poly)
    pieces=new
   for poly in pieces:
    ps=[(x,-18.03 if 8.18<x<15.56 and -18<y<-16.8 else y,z) for x,y,z in poly]
    for k in range(1,len(ps)-1):yield from (ps[0],ps[k],ps[k+1])
 U[27]=list(inset(U[27]))
 U[99].extend(D.pop(99))
 # The previous ground-level guard on the left is now inside the facade.
 D[90]=[p for a in chunks(D[90]) if not (min(q[1] for q in a)>13.55 and max(q[2] for q in a)<27.1) for p in a]
