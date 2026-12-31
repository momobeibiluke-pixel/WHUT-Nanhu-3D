# Reading bays. Grid 032; ceiling type 051-053.
wood=[];metal=[];pads=[];lights=[];soffit=[]
for s in ([-1] if demo else [-1,1]):
 def part(dst,x,y,z,w,d,h):dst.append(block(s*x-w/2,y-d/2,z,s*x+w/2,y+d/2,z+h))
 for j in range(-4,5):
  y=j*3
  for x in (38.04,35.24):
   part(wood,x,y,6.71,1.58,1.05,.05)
   part(metal,x,y,6.65,1.38,.74,.06)
   part(metal,x,y,6.76,.7,.075,.012)
   for a in (-1,1):
    for b in (-1,1):
     part(metal,x+.64*a,y+.32*b,6,.05,.05,.65)
     X=x+.39*a;Y=y+.84*b
     part(pads,X,Y,6.415,.46,.435,.065)
     part(wood,X,Y+b*.232,6.48,.46,.038,.35)
     for c in (-1,1):
      part(metal,X+c*.185,Y,6,.032,.345,.032)
      part(metal,X+c*.185,Y+.157*b,6.032,.032,.031,.383)
      part(metal,X+c*.185,Y-.157*b,6.032,.032,.031,.383)
      part(metal,X+c*.185,Y+b*.205,6.48,.03,.032,.29)
 # Suspended cross grid with inset fixtures
 part(soffit,36,0,11.005,4.96,27,.105)
 for j in range(10):part(metal,36,-13.5+j*3,10.94,4.96,.055,.065)
 for x in (33.55,38.45):part(metal,x,0,10.94,.06,27,.065)
 for j in range(-4,5):
  for a in (-1,1):
   metal.append(M.cube((5.71,.052,.065),True).rotate((0,0,a*31.0)).translate((36*s,j*3,10.9725)))
   part(lights,36+a*1.57,j*3,10.973,.18,.18,.032)
for i,items in [(58,wood),(60,lights),(61,metal),(62,pads)]:
 replace(i,mesh(i)+union(items),.005 if i in [58,62] else 0)
replace(43,mesh(43)+(union(soffit)-mesh(28)))

# Joint sleeves at the lower edge of the actual stair glazing.
bands=[]
for q in mesh(37).decompose():
 x,y,z,X,Y,Z=q.bounding_box()
 if Y-y>5:
  v=q.to_mesh().vert_properties
  ends=[(u,min(p[2] for p in v if abs(p[1]-u)<.001)) for u in (y,Y)]
  bands.append(M.hull_points(np.array([(a,b,c+h) for a in (x-.043,X+.043) for b,c in ends for h in (-.365,0)])))
 elif Z-z<1.1:bands.append(block(x-.035,y-.035,z-.32,X+.035,Y+.035,z))
direct=union(bands)
replace(33,mesh(33)+(direct-mesh(34)-mesh(27)))
# Helical fascia, derive both ends from each wedge. Retain landing breaks.
bands=[]
for q in mesh(45).decompose():
 x,y,z,X,Y,Z=q.bounding_box();c=np.array([26.6,3.9])*np.sign(x)
 v=np.unique(q.to_mesh().vert_properties[:,:2],axis=0)-c
 v=v[np.linalg.norm(v,axis=1)>1.9]
 assert len(v)==2
 if v[0,0]*v[1,1]-v[0,1]*v[1,0]<0:v=v[::-1]
 p=[]
 for j,u in enumerate(v):
  u=u/np.linalg.norm(u)
  for r in (2.016,2.11):
   a,b=c+r*u
   for h in (-.37,.025):p.append((a,b,Z+h+(j-.5)*(.159 if Z<11.41 else .16)))
 bands.append(M.hull_points(np.array(p)))
spiral=union(bands)
replace(47,mesh(47)+(spiral-mesh(27)-mesh(45)))
# Skylight: thinner mullion caps with staggered secondary joints, infill kept in its existing pocket.
oldgrid=mesh(90)
bars=[];joints=[]
for x,y,z,X,Y,Z in B[90][:47]:
 if X-x<.1:
  u=(X+x)/2;bars.append(block(u-.014,y,z,u+.014,Y,25.944))
 else:
  u=(Y+y)/2;bars.append(block(x,u-.014,z,X,u+.014,25.944))
for i in range(-15,15):
 for j in range(-9+i%2,9,2):
  a,b=i*1.525,(j+.5)*1.49
  joints.append(block(a,b-.008,25.93,a+1.525,b+.008,25.937))
grid=union(bars)
other=union(q for q in oldgrid.decompose() if q.bounding_box()[2]>25.6)
replace(90,other+grid+union(joints))
replace(89,mesh(89)-grid)
# South return at intermediate level, lower window heads, end screen, roof margins.
shelf=block(-23,-16.95,30.34,23,-14.38,30.6)
shelf+=block(-23,-14.42,30.1,23,-14.28,30.6)
shelf+=block(-23,13.51,30.37,23,14.36,30.6)
curbs=[]
for s in [-1,1]:
 for a in (18.44,24.36):
  curbs.append(block(-22.12,s*a-.06,54.83,22.12,s*a+.06,55.065))
 for x in [-22.06,22.06]:
  curbs.append(block(x-.06,s*21.4-2.9,54.83,x+.06,s*21.4+2.9,55.065))
 for x in range(-20,21,5):
  curbs.append(block(x-.09,s*21.4-2.9,54.99,x+.09,s*21.4+2.9,55.018))
replace(94,mesh(94)+union(curbs))
replace(93,mesh(93)+shelf)
frames=[]
for s in [-1,1]:
 for j in range(-8,9):
  frames.append(mirror(32.31,32.42,j*1.56-.036,j*1.56+.036,51.1,54.6,s))
 for z in (51.1,52.8,54.52):frames.append(mirror(32.31,32.42,-13.52,13.52,z,z+.08,s))
for x in np.arange(-22.8,23,1.52):
 frames.append(block(x-.024,-14.4,30.6,x+.024,-14.34,31.67))
frames.append(block(-22.84,-14.41,31.66,22.84,-14.33,31.73))
replace(92,mesh(92)+union(frames))
(R/'dimensions.csv').write_text('component,value,unit\nreading tables,36,count\nseats,144,count\nclear aisle,1.22,m\nceiling bottom,10.94,m\nspiral segments,%s,count\nskylight joints,28,mm\nledge south,2.57,m\nroof curb,120,mm\n'%len(bands))
# Datum independent: derive border stones from actual planted polygons.
beds=mesh(18)
edges=[]
for h in (1.25,2.55,3.85,5.1,6):
 ring=beds.slice(h+.012)
 edges.append((ring.offset(.105)-ring).extrude(.063).translate((0,0,h)))
border=union(edges)-mesh(26)
replace(26,mesh(26)+border)
# Recessed courtyard window perimeter and longitudinal divisions below south ledge.
w=[]
for z in (26.4,28.23,30.25):w.append(block(-23,-16.95,z,23,-16.86,z+.07))
for x in np.arange(-22.8,23,1.52):w.append(block(x-.035,-16.95,26.4,x+.035,-16.86,30.34))
replace(92,mesh(92)+union(w))
assert (mesh(58)^mesh(28)).volume()<1e-5 and (mesh(61)^mesh(28)).volume()<1e-5
