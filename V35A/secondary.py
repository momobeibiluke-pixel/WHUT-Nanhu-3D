"""Retain both spiral axes and all landing breaks. Close exposed reading platform edges."""
# One seam per original step. Radial bearings and a continuous folded web under each oak finish.
def helix():
 rail=bars();wood=[];stone=[]
 pin=block(-.14,-.14,6,.14,.14,22.098)
 def xy(t,r):return r*cos(t),r*sin(t)
 def along(a,b,r,w,h,k,low,top):
  return hull([(*xy(u,q),z+d) for u,z in [(a,h),(b,k)] for d in [low,top] for q in (r-w,r+w)])
 def post(t,r,h,head):
  x,y=xy(t,r)
  rail[1].append(block(x-.019,y-.019,h,x+.019,y+.019,head))
  rail[1].append(block(x-.030,y-.030,h,x+.030,y+.030,h+.025))
 t0=.40;t1=2*pi-.40;r=1.973
 for k in range(1,4):
  a,b=H[k],H[k+1];n=round((b-a)/.16);dh=(b-a)/n
  for j in range(n):
   u=t0+(t1-t0)*j/n;v=t0+(t1-t0)*(j+1)/n
   h=a+(j+1)*dh
   wood.append(along(u,v,1.081,.965,h,h,-.108,0))
   foot=hull([(*xy(t,q),z) for t,s in [(u,h-dh),(v,h)] for q in (.116,2.046) for z in [h-.108,s-.30]])
   stone.append(foot)
   rail[0].append(along(u,v,r,.034,h-dh,h,1.033,1.098))
   post((u+v)/2,r,h,h+.982)
   rail[2].append(along(u,v,r,.007,h-dh,h,.181,1.033))
  hi=H[k+1]
  stone.append(hull([(x,y,h) for x,y in [(0,0),xy(t0,2.30),xy(t1,2.30)] for h in (hi-.236,hi)]))
  # Entire flat ring supported outside the radius 2.06 slab opening.
  for j in range(32):
   u=t0+(t1-t0)*j/32;v=t0+(t1-t0)*(j+1)/32
   rail[0].append(along(u,v,2.137,.034,hi,hi,1.033,1.098))
   post(u,2.137,hi,hi+1.033)
   rail[2].append(along(u,v,2.137,.007,hi,hi,.082,1.033))
  post(t1,2.137,hi,hi+1.033)
  for t in [t0,t1]:
   rail[0].append(oriented((*xy(t,r),hi),(*xy(t,2.137),hi),.034,1.033,1.098,.024))
   rail[2].append(oriented((*xy(t,r),hi),(*xy(t,2.137),hi),.007,.11,1.033))
   post(t-.023,r,hi,hi+1.033) if t==t0 else post(t+.023,r,hi,hi+1.033)
 # Guard the disused side at the terminal landing and seat into the centre shaft.
 levelrail(rail,xy(t0-.025,.242),xy(t0-.025,1.913),H[4],True,False)
 rail[0].append(oriented((*xy(t0-.025,.130),H[4]),(*xy(t0-.025,r),H[4]),.036,1.033,1.098,.036))
 post(t0+.024,r,H[1]+(H[2]-H[1])/34,H[1]+1.066)
 hand=union(rail[0])+pin
 body=union(stone)-pin-block(-3,-3,0,3,3,6)
 oak=union(wood)-pin
 posts=union(rail[1])-hand
 glass=union(rail[2])-posts-hand-oak
 return hand,oak,posts,body,glass
for i,m in enumerate(helix(),44):
 temp=union(m.translate([26.6*s,3.9*s,0]) for s in [-1,1])
 put(i,temp-W(27))
# Reading area plan 032 and photo 017: flights flank the tiers. Preserve a side
# passage on each landing. Embedded light strips are kept in rebated reveals.
guard=bars();cuts=[];liners=[]
for s in [-1,1]:
 for j in range(3):
  y=-13.5+9*j;h=(j+1)*1.5;x=s*15.09
  temp=bars();fold_rail(temp,x,h-1.5,h,3,10)
  for key in temp:
   guard[key].extend(part.translate((0,y,0)) for part in temp[key])
  levelrail(guard,(x,y+3.049),(x,y+(8.95 if j<2 else 8.918)),h)
  guard[0].append(block(x-.036,y+2.999,h+1.033,x+.036,y+3.05,h+1.098))
  if j<2:guard[0].append(block(x-.036,y+8.94,h+1.033,x+.036,y+9.001,h+1.098))
  cuts.append(extent(s*12.62,y+7.09,h,s*13.18,y+8.64,h+1.13))
  if s==1:
   liners.append(block(-12.70,y,h,12.70,y+.092,h+1.02))
levelrail(guard,(-15.09,13.418),(15.09,13.418),4.5,False,False)
recess=union(cuts)
light=W(55)-recess
oak=((W(49)-recess)+union(liners))-light
def desk(i):
 return union(q for q in W(i).decompose() if q.bounding_box()[0]>-14 and q.bounding_box()[3]<14)
# Keep the existing reading furniture. Trim only embedded hardware and lamp mortises.
hand=(desk(51)+union(guard[0]))-oak-light
posts=(desk(52)+union(guard[1]))-W(56)
clear=union(guard[2])-posts-hand-oak
for i,m in [(49,oak),(51,hand),(52,posts),(53,clear),(54,W(54)-oak-hand),(55,light)]:
 put(i,m)

