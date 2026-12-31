"""Continuous bearing stair geometry in (transverse, going, rise). Material IDs stay stable."""
from math import ceil,cos,sin,pi
def bars():
 return collections.defaultdict(list)
def join_nonempty(solids):
 return union(list(solids))
def oriented(a,b,hw,h0,h1,extension=0):
 # Horizontal cross section, square end cuts. h0/h1 are vertical offsets.
 x,y,z=a;X,Y,Z=b
 N=math.hypot(X-x,Y-y); dx=(X-x)/N;dy=(Y-y)/N
 return hull([(A+dx*d-dy*r,B+dy*d+dx*r,C+h) for A,B,C,d in ((x,y,z,-extension),(X,Y,Z,extension)) for r in (-hw,hw) for h in (h0,h1)])
def levelrail(g,a,b,h,first=True,last=True):
 x,y=a;X,Y=b
 L=math.hypot(X-x,Y-y)
 n=max(1,ceil(L/1.31))
 def p(f):return x+(X-x)*f,y+(Y-y)*f,h
 g[0].append(oriented(p(0),p(1),.036,1.033,1.098,.036))
 for i in range(n+1):
  if (i!=0 or first) and (i!=n or last):
   r,s,_=p(i/n)
   g[1].append(block(r-.021,s-.021,h,r+.021,s+.021,h+1.033))
   g[1].append(block(r-.036,s-.036,h,r+.036,s+.036,h+.028))
  if i<n and L/n>.062:
   g[2].append(oriented(p(i/n+.021/L),p((i+1)/n-.021/L),.007,.086,1.033))
def polygon_extrude(path,x0,x1):
 # CrossSection.extrude uses (run, height, width)
 cs=md.CrossSection([np.array(path)])
 return cs.extrude(x1-x0).transform([[0,0,1,x0],[1,0,0,0],[0,1,0,0]])
def fold_rail(g,x,a,b,run,n):
 # The top is parallel to the pitch. Bearings sit on individual finish surfaces.
 m=(b-a)/run
 def pt(t):return (x,t,a+t*m)
 g[0].append(oriented(pt(0),pt(run),.036,1.033,1.098))
 at=[.055]+[(round(j*n/5)+.5)*run/n for j in range(1,5)]+[run-.055]
 for t in at:
  h=a+(math.ceil(t*n/run) if b>a else math.floor(t*n/run))*(b-a)/n
  g[1].append(block(x-.035,t-.035,h,x+.035,t+.035,h+.026))
  g[1].append(oriented(pt(t-.021),pt(t+.021),.021,-.16,1.033)^block(x-.03,t-.04,h+.026,x+.03,t+.04,h+1.34))
 for t,T in zip(at,at[1:]):
  g[2].append(oriented(pt(t+.021),pt(T-.021),.007,.188,1.033))
def step_waist(lo,hi,w,run,depth,core):
 mid=(lo+hi)*.5
 n=round((mid-lo)/.16)
 d=(mid-lo)/n
 g=bars();stone=[];oak=[]
 for side in (-1,1):
  a,b=(lo,mid) if side<0 else (mid,hi)
  u=side*(w+.11)/2
  def t(j):return run*j/n if side<0 else run*(1-j/n)
  start,end=t(0),t(n)
  # A monolithic folded top with a single raking soffit. First base bears on grade.
  path=[(start,a-.218),(end,b-.218)]
  if a==0:path=[(start,a),(start+run*.218/(b-a),a),(end,b-.218)]
  for j in reversed(range(n)):
   z=a+d*(j+1)
   path.extend([(t(j+1),z-.034),(t(j),z-.034)])
   oak.append(extent(u-w/2,t(j),z-.034,u+w/2,t(j+1),z))
  waist=polygon_extrude(path if side<0 else list(reversed(path)),u-w/2,u+w/2)
  assert waist.volume()>1.5 and abs(waist.bounding_box()[5]-b+.034)<.0001
  stone.append(waist)
  for x in [u-w/2+.045,u+w/2-.045]:
   fold_rail(g,x,a if side<0 else b,b if side<0 else a,run,n)
 r=w+.01;lip=w+.055
 # An actual return landing with a transverse bearing edge under both flights.
 bearing=1.71 if core else lip
 stone.append(block(-bearing,run,mid-.24,bearing,run+depth,mid))
 stone.append(block(-bearing,run,mid-.322,bearing,run+.176,mid-.24))
 if core:
  stone.append(block(-bearing,run+depth-.176,mid-.322,bearing,run+depth,mid-.24))
 rear=run+depth-.06
 levelrail(g,(-r,rear),(r,rear),mid)
 for sign in [-1,1]:
  levelrail(g,(r*sign,run+.045),(r*sign,rear),mid,True,False)
  # 45 mm level nosing between the sloping and level handrails.
  g[0].append(block(r*sign-.036,run-.001,mid+1.033,r*sign+.036,run+.047,mid+1.098))
 levelrail(g,(-.1,run+.044),(.1,run+.044),mid)
 for x in [-.1,.1]:g[0].append(block(x-.036,run-.001,mid+1.033,x+.036,run+.045,mid+1.098))
 return [union(stone),union(oak),*[union(g[i]) for i in range(3)]]
def stair_group(core):
 w,run,depth=(1.53,4.87,1.71) if core else (1.76,5.2,1.65)
 r=w+.01;parts=bars();g=bars()
 ks=range(10) if core else range(1,4)
 for k in ks:
  # Reuse the standard 4.8 m assembly without changing the atypical early storeys.
  dh=round(H[k+1]-H[k],5)
  if dh not in typical:
   typical[dh]=step_waist(0 if k==0 else 6,(0 if k==0 else 6)+dh,w,run,depth,core)
  for j,m in enumerate(typical[dh]):parts[j].append(m.translate([0,0,0 if k==0 else H[k]-6]))
 for k in range(ks.start,ks.stop+1):
  h=H[k]
  # Empty half of the stair opening protected at start / final storey.
  if k==ks.stop:levelrail(g,(-r,-.048),(.10,-.048),h)
  elif k==ks.start and not core:levelrail(g,(-.10,-.048),(r,-.048),h)
  else:levelrail(g,(-.10,-.048),(.10,-.048),h)
  for side in [-1,1]:
   if (side<0 and k==ks.stop) or (side>0 and k==ks.start):continue
   for x in [side*.10,side*r]:
    g[0].append(block(x-.036,-.048,h+1.033,x+.036,.001,h+1.098))
   if core:
    x=side*r
    g[1].append(block(x-.021,-.069,h,x+.021,-.027,h+1.033))
    g[1].append(block(x-.036,-.084,h,x+.036,-.012,h+.028))
    g[0].append(block(x-.036,-.083,h+1.033,x+.036,-.045,h+1.098))
 for j in range(3):parts[2+j].extend(g[j])
 return [union(parts[i]) for i in range(5)]
for iscore in (False,True):
 typical={}
 solids=stair_group(iscore)
 base=38 if iscore else 33
 transforms=([[[0,1,0,cx-3.2],[1,0,0,cz],[0,0,1,0]] for cx in [-27,27] for cz in [-15.7,15.7]] if iscore else
             [[[1,0,0,s*16.65],[0,s,0,-s*13.5],[0,0,1,0]] for s in [-1,1]])
 for j,m in enumerate(solids):
  put(base+j,union(m.transform(t) for t in transforms))
# Continuous guard on slab, pulled back from the edge. Match exact post centres at stair mouths.
gallery=bars()
for k in range(1,5):
 for s in (-1,1):
  z=-s*13.548;c=s*16.65
  levelrail(gallery,(-19.748,z),(c-1.77,z),H[k],True,k!=4)
  levelrail(gallery,(c+1.77,z),(19.748,z),H[k],k!=1,True)
  levelrail(gallery,(s*19.748,-13.548),(s*19.748,13.548),H[k],False,False)
for j in range(3):
 # Rail continuation belongs to the stair up to the end post.
 put(29+j,union(gallery[j])-W(35+j))

