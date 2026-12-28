from pathlib import Path
src=(Path(__file__).parent/'library.py').read_text(encoding='utf-8-sig')
exec(src.split('# Main volumes')[0].replace('Library.bytes','Detail7.bytes'))
# South reference 002, horizontal positions measured on the 594 px study. Index from bottom.
gaps=[[],[(133,181),(415,467)],[],[(58,150),(373,444)],[(228,326)],[(444,541)],[(351,421)],[(201,273)],[(57,126),(326,395)],[]]
# Discontinuous spandrels at two-storey slots.
skip={1:[(58,99),(501,540)],2:[(57,99),(501,540)],3:[(163,228),(369,425)],4:[(149,221),(325,393),(500,541)],5:[(58,123),(500,541)],6:[(57,123),(274,350)],7:[(58,123),(473,541)],8:[(122,169),(473,541)],9:[(170,223),(473,541)]}
def inside(px,intervals):return any(a<=px<=b for a,b in intervals)
def depth(px,j):
 return max([0]+[max(0,1-max(l-px,px-r,0)/68)*3.36 for l,r in gaps[j]])
def wedge(a,b,za,zb,y,t):
 d=-Z+3.78;A=(a,y,za);B=(b,y,zb);C=(b,y,d);E=(a,y,d)
 def top(p):return(p[0],t,p[2])
 for l,r in [(A,B),(B,C),(C,E),(E,A)]:q('White',l,top(l),top(r),r)
 q('White',top(A),top(E),top(C),top(B));q('Reveal',A,B,C,E)
pitch=(W-1.15)/56
for j in range(10):
 y=11.4+4.8*j;portal=13 if j<3 else 0
 for a,b in ([(-X,-portal),(portal,X)] if portal else [(-X,X)]):
  glass(a,b,-Z+3.74,y,y+4.8,round((b-a)/1.52),2)
 for i in range(57):
  x=(i-28)*pitch;px=299.0+x/W*484
  if abs(x)<portal:continue
  if inside(px,gaps[j]):continue
  start=depth(px,j)
  l=max(-X,x-.335);r=min(X,x+.335)
  lo=y if inside(px,skip.get(j,[])) else y+.74
  hi=y+4.8 if inside(px,skip.get(j+1,[])) else y+4.17
  box('White',l,r,-Z+start,-Z+3.75,lo,hi)

 for i in range(56):
  a=-X if i==0 else (i-28)*pitch;b=X if i==55 else (i-27)*pitch
  if a<0:b=min(b,-portal)
  else:a=max(a,portal)
  if b<=a:continue
  mid=299+(a+b)*242/W
  for level,lo,hi in [(j,y,y+.75),(j+1,y+4.16,y+4.8)]:
   if inside(mid,skip.get(level,[])):continue
   def lip(x):
    p=299+x*484/W
    return -Z-.025 + (.45*min(depth(p,max(0,level-1)),depth(p,min(9,level))) if level in (5,6,7,8) else 0)
   wedge(a,b,lip(a),lip(b),lo,hi)
 # recessed side closures on open edges
 for sg in [-1,1]:
  if not inside(299+sg*241,gaps[j]):box('White',min(sg*X,sg*(X-.53)),max(sg*X,sg*(X-.53)),-Z,-Z+3.71,y,y+4.8)
flush('South relief')
# Irregular orthogonal openwork. Graphic abstraction, not reproduced characters.
for side in [2,3]:
 rng=random.Random(103+side);z=-X
 for i in range(9):
  x=-12.32+i*3.08;box('Oxide',x-.075,x+.075,z-.17,z+.2,21,54.6)
 for j in range(15):
  y=21+j*2.4;box('Oxide',-12.35,12.35,z-.16,z+.18,y-.067,y+.067)
 for i in range(8):
  for j in range(14):
   x=-12.32+i*3.08;y=21+j*2.4
   tone=rng.choice(['Clay','Clay','Amber','Russet'])
   def line(u,v,r,s):
    a=x+min(u,r)*3.08;b=x+max(u,r)*3.08;c=y+min(v,s)*2.4;d=y+max(v,s)*2.4
    box(tone,a-.047,b+.047,z-.145,z+.01,c-.047,d+.047)
   # link branches to a load-bearing grid
   spine=rng.choice([.33,.45,.56,.67]);line(spine,0,spine,1)
   for l,r in [(0,spine),(spine,1)]:
    v=rng.choice([.32,.44,.57,.68]);line(l,v,r,v)
    for lo,hi in [(0,v),(v,1)]:
     if rng.random()<.16:continue
     w=r-l;h=hi-lo
     if rng.random()<.5:l0,dx=l,w
     else:l0,dx=r,-w
     def p(a,b):return l0+dx*a,lo+h*b
     pts=rng.choice([[(0,.27),(.72,.27),(.72,.73),(.29,.73),(.29,.5)],[(.23,0),(.23,.73),(.73,.73),(.73,.28),(1,.28)],[(.3,1),(.3,.28),(.74,.28),(.74,1)],[(0,.64),(.66,.64),(.66,0)]])
     for a,b in zip(pts,pts[1:]):line(*p(*a),*p(*b))
 flush(('East' if side==2 else 'West')+' openwork')
# Copper brackets and engraved-looking inset rails on the layered beam ends
side=0
for k in range(3):
 y=25.8-k*4.35;d=-Z+.1+k*.55
 for n in range(-8,9):
  x=1.46*n
  box('Russet',x-.26,x+.26,d+.16,d+2.2,y-4.08,y-3.81)
  box('Clay',x-.16,x+.16,d+.47,d+1.36,y-4.32,y-4.06)
  for a in [-.28,.28]:
   box('Amber',x+a-.014,x+a+.014,d-.19,d-.16,y-3.78,y-3.18)
 for x in [-7.45,7.45]:
  box('Clay',x-.58,x+.58,-Z+.3,-Z+2.7,y-4.16,y-3.87)
flush('Bracket returns')

side=0
rng=random.Random(11)
for sign in [-1,1]:
 for j in range(4):
  y=[1.25,2.55,3.85,5.1][j]
  # sample only the known terrace top polygons
  import shapely as sh,json
  from shapely.geometry import shape,Polygon,box as rect
  from shapely.affinity import rotate,translate
  db=json.loads((out/'BuildingDatabase.json').read_text(encoding='utf-8-sig'))
  pp=rotate(translate(shape(db[42]['FootprintXZ_m']),-44.43,-92.47),13.5,origin=(0,0))
  poly=Polygon(pp.exterior)
  band=poly.buffer(-j*2.85,join_style=2).difference(poly.buffer(-(j+1)*2.85,join_style=2)).intersection(pp).difference(rect(-X,-Z,X,Z)).buffer(-.56)
  for i in range(460):
   x=sign*rng.uniform(14,54);z=rng.uniform(-50,-33)
   if not band.contains(sh.Point(x,z)):continue
   h=rng.uniform(.34,.84);r=h*.9
   for k in range(6):
    def pt(t,R,H):return (x+R*r*cos(t*pi/3),y+H*h,z+R*r*sin(t*pi/3))
    q('Green',pt(k,.62,0),pt(k,1,.48),pt(k+1,1,.48),pt(k+1,.62,0))
    q('Olive',pt(k,1,.48),pt(k,.16,1),pt(k+1,.16,1),pt(k+1,1,.48))
flush('Terrace planting')
f.close()
print(groups,count)
