# Local outward elevations. G42/43: 56 bays, gap extents indexed by bounding piers.
# Side photographs 64-67/72 constrain junctions; lock existing screen and footprint.
G={
'S':{1:[(0,7),(31,40)],2:[(16,25)],3:[(34,43)],4:[(46,56)],5:[(19,31)],6:[(0,10),(37,46)],8:[(7,13),(43,49)]},
'N':{1:[(34,43)],2:[(0,13)],3:[(46,56)],4:[(7,16)],5:[(40,49)],6:[(13,25)]},
'E':{1:[(10,17)],2:[(41,46)],4:[(0,6)],6:[(33,38)],8:[(12,22)]},
'W':{1:[(41,46)],3:[(0,6)],4:[(30,35)],6:[(8,14),(41,46)],8:[(19,26)]}}
# Side index 0..16 / 32..46. West: 0..14 / 30..46
J={
'S':{1:[(13,19)],2:[(49,56)],3:[(0,7)],6:[(52,56)],8:[(0,4)],9:[(52,56)]},
'N':{1:[(7,19)],2:[(52,56)],4:[(0,4),(25,31)],7:[(37,43),(52,56)],8:[(0,4),(43,46)],9:[(7,13),(46,49)]},
'E':{1:[(36,46)],2:[(33,36)],3:[(0,7)],4:[(38,46)],5:[(33,38)],6:[(44,46)],7:[(38,41)],8:[(0,6)],9:[(0,6)]},
'W':{1:[(8,14)],2:[(30,35)],3:[(30,35)],4:[(0,3),(36,46)],5:[(0,5),(36,39)],6:[(32,36)],7:[(0,4),(30,35)],8:[(10,14),(30,35)],9:[(10,14),(40,43)]}}
def envelope(M):
 parts=[]
 for face in 'SNEW':
  side=face in 'EW'
  L,R=(36.215,42.38) if side else (42.38,36.215)
  n=46 if side else 56
  A,B=(17,33) if face=='E' else (14,30)
  def coord(i):
   if not side:return (i-28)*1.493
   offset=3.60 if face=="E" else 0
   if i<=A:return -L+.46+(L-.46-12.69+offset)*i/A
   if i>=B:return 12.69+offset+(L-.46-12.69-offset)*(i-B)/(n-B)
   return -12.69+offset+25.38*(i-A)/(B-A)
  def wall(i):return (coord(i)-.335 if i else -L,coord(i)+.335 if i<n else L)
  def available(r,i):
   if not 0<=r<10:return False
   if side:return r>=8 or i<=A or i>=B
   return not ((face=='N' and r>=8 and 13<i<43) or (face=='S' and r>=7 and 19<i<37))
  def missing(r,i):
   return any(a<i<b or i==a==0 or i==b==n for a,b in G[face].get(r,[]))
  def present(r,i):return available(r,i) and not missing(r,i)
  def joined(l,i):
   return any(a<=i<b for a,b in J[face].get(l,[])) and all(present(r,k) for k in (i,i+1) for r in (l-1,l))
  # Ramps follow plan recesses, never change the storey elevation.
  def setback(r,i):
   if not 0<=r<10:return 0.
   # Transitions measured by pier number, top down. Relief in metres estimated.
   if face=='S':
    profiles={
     1:[(7,3),(13,0),(19,0),(22,3),(40,3),(49,0)],
     2:[(7,0),(16,3),(31,3),(37,0)],
     3:[(25,0),(34,3),(49,3),(55,0)],
     4:[(1,0),(5,3),(13,3),(19,0),(37,0),(43,3),(46,3)],
     5:[(7,0),(11,3),(31,3),(40,0)],
     6:[(10,3),(13,3),(19,0),(31,0),(37,3),(49,3),(52,0)],
     7:[(13,0),(19,2.8),(37,2.8),(43,0)],
     8:[(4,0),(7,3),(13,3),(19,2.8),(37,2.8),(43,3),(49,3),(52,0)]}
    for (a,d),(b,e) in zip(profiles.get(r,[]),profiles.get(r,[])[1:]):
     if a<=i<=b:return d+(e-d)*(i-a)/(b-a)
    if r==4 and i>46:return 3.
    if r==3 and i>55:return 0.
    if r==6 and i<10:return 3.
    if r==1 and i<7:return 3.
    return 0.
   if face=="E" and r==1 and i<=17:
    return 0.
   if face=="E" and r==2 and i>=33:return max(0.,min(3.10,(i-38)*1.03))
   if face=="E" and r==6 and i<34:return 0.
   if face=="E" and r==8:return max(0.,2.98*(1-max(0,12-i,i-22)/2))
   v=0.
   for a,b in G[face].get(r,[]):
    if side and r<8 and (a>=B and i<=A or b<=A and i>=B):continue
    run=4 if side else 6
    if face=='S' and r==8:run=3
    gap=max(0,a-i,i-b)
    v=max(v,3.12*(1-gap/run))
   if face=='S' and r in (7,8):
    k=min(i,n-i)
    if 13<=k<=19:
     v=2.81*(k-13)/6
   if face=='N' and r==8:
    v=max(v,1.95*max(0,min(1,(min(i,n-i)-7)/6)))
   return round(max(0,v),4)
  def edge(l,i):
   # Full band except where two reliefs overlap or at the folded portal.
   if face=='S' and l==8 and 13<=min(i,n-i)<=19:
    return 2.81*(min(i,n-i)-13)/6
   if face=='N' and l==9 and 7<=min(i,n-i)<=13:
    return 1.95*(min(i,n-i)-7)/6
   if l in (0,10):return 0.
   return 0.
  def point(u,v,h):
   return {'S':(u,-v,h),'N':(-u,v,h),'E':(v,u,h),'W':(-v,-u,h)}[face]
  def panel(a,b,z,t,d,e):
   pts=[]
   for u in sorted({a,b,*[q for q in [-L+3.74,L-3.74] if a<q<b]}):
    inner=min(3.74,L-abs(u)+.018)
    outer=min(inner-.007,d+(e-d)*(u-a)/(b-a))
    for h in (z,t):
     for dep in (outer,inner):pts.append(point(u,round(R-dep,5),round(h,5)))
   parts.append(M.hull_points(pts))
  def joint(l,i):
   return joined(l,i) or joined(l,i-1)
  for r in range(10):
   z=round(54.6-4.8*r,3)
   for i in range(n+1):
    if not present(r,i):continue
    low,high=r,r
    while low>0 and joint(low,i):low-=1
    while high<9 and joint(high+1,i):high+=1
    if low!=r:continue
    a,b=wall(i)
    # Keep the end wall at each portal, stopping at the soffit.
    jamb=not side and ((face=='S' and i in (19,37) and r>=7) or (face=='N' and i in (13,43) and r>=8))
    if jamb:
     if i<n/2:b+=.18
     else:a-=.18
    def at(k):
     if jamb:return 0
     def band(l):
      if l in (0,10):return 0
      if i in (0,n):return 0
      u=int(k)
      return edge(l,u)+(edge(l,u+1)-edge(l,u))*(k-u)
     return max(band(low),band(high+1),min(setback(j,k) for j in range(low,high+1)))
    panel(a,b,z-4.8*(high-r),z+4.8,at(i-.21),at(i+.21))
  for l in range(11):
   z=round(59.4-4.8*l,3)
   for i in range(n):
    if not (available(l,i+.5) or available(l-1,i+.5)) or joined(l,i):continue
    a=coord(i) if i else -L;b=coord(i+1) if i<n-1 else L
    if l==0:lo,hi=z-1.21,z
    elif l==10:lo,hi=z,z+1.49
    else:
     # Thin floor edge with deeper returns on projected storeys.
     h=.38
     if face=='S' and (l==1 or l==4 and i<19 or l==5 and 19<=i<37 or l==6 and i>=19):h=.76
     if face=='N' and (l==1 and i>=19 or l==3 and i>34 or l==6 and i<28 or l==8):h=.75
     if side and (l==1 or l==8 and A<=i<B):h=.72
     if face=='S' and l==8 and 13<=i<43:h=.54
     lo,hi=z-h,z+h
    # Rows in 1573x838 reference, measured at the outer plane only.
    if face=='S' and 0<l<10:
     top,bottom={1:(87,112),2:(164 if 13<=i<19 else 178,190),
      3:(243 if i>=37 else 256,268),
      4:(320 if i<25 else 334,346),
      5:(398 if 19<=i<37 else 412,424),
      6:(476 if i<7 or i>=40 else 490,502),
      7:(554 if 19<=i<31 else 568,580),
      8:(632,657),9:(709 if i<4 else 723,735)}[l]
     # Align reference roof and soffit to the unchanged building height.
     hi=59.4-(top-14)*.06
     lo=59.4-(bottom-14)*.06
     # Ensure bearing on both storeys for the narrowest edge.
     hi=max(hi,z+.025);lo=min(lo,z-.025)
    # Carry the same sill round the corner until the next full pier.
    if side and 0<l<10 and (i<3 or i>=n-3 or
      (face=='E' and (i<6 and l in (4,5) or i>=41 and l in (2,3))) or
      (face=='W' and (i<6 and l in (3,4) or i>=38 and l in (1,2) or i>=41 and l in (6,7,8,9)))):
     south=(face=="E")==(i<n/2)
     if south:
      west=face=="W"
      t0,t1={1:(87,112),2:(178,190),3:(256 if west else 243,268),
       4:(320 if west else 334,346),5:(412,424),6:(476,502),
       7:(568,580),8:(632,657),9:(709 if west else 723,735)}[l]
      hi=max(z+.025,59.4-(t0-14)*.06);lo=min(z-.025,59.4-(t1-14)*.06)
     else:
      h=.75 if l==8 or (l in (1,3) and face=="W") or (l==6 and face=="E") else .38
      lo,hi=z-h,z+h
    if face=='W' and l==1 and i>=30:
     lo,hi=53.52,55.02
    if face=='W' and l==9 and i>=43:
     lo,hi=16.14,17.70
    if face=="E":
     # East return bands must keep a level soffit across a recessed opening.
     if l==1 and i<17:lo,hi=53.52,55.02
     if l==2 and i>=36:lo,hi=49.07,50.57
     if l==3 and i>=33:lo,hi=44.26,45.68 if i<38 else 45.05
     if l==6 and i>=33:lo,hi=29.87,31.36
     if l==2 and i<17:lo,hi=49.36,50.33
     if l==3 and 7<=i<17:lo,hi=44.37,45.72
     if l==4 and 6<=i<17:lo,hi=39.70,40.92
     if l==8 and 6<=i<33:lo,hi=20.15,21.36
     if l==9 and 6<=i<33:lo,hi=15.74,16.61
    panel(a,b,lo,hi,edge(l,i),edge(l,i+1))
 return parts

