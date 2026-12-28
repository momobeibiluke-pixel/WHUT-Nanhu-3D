# Mapped sports polygons. Surface markings are illustrative.
sports=list(layer('Sports'));stats=collections.Counter()
for n,(g,att) in enumerate(sports):
 t=att['tags'];k=t.get('sport')
 if t['leisure']=='track':
  face(g,'Track',-.055)
  for d in [0,1.3,2.6,3.9]:
   ring=Polygon(g.interiors[0]).buffer(d).boundary.buffer(.056).intersection(g)
   face(ring,'Mark',-.04)
  if n==50:face(Polygon(g.interiors[0]),'Field',-.12)
 elif t['leisure']=='pitch':
  face(g,dict(tennis='Clay',basketball='Court',soccer='Field',badminton='Field',volleyball='Sand')[k],-.06)
  c=list(g.minimum_rotated_rectangle.exterior.coords)
  a,b=max(zip(c,c[1:]),key=lambda p:math.dist(*p))
  L=math.dist(a,b);dx=(b[0]-a[0])/L;dz=(b[1]-a[1])/L
  W=g.minimum_rotated_rectangle.area/L
  def spot(x,z):return g.centroid.x+x*L*dx-z*W*dz,g.centroid.y+x*L*dz+z*W*dx
  def stripe(x1,z1,x2,z2):return LineString([spot(x1,z1),spot(x2,z2)]).buffer(.07)
  lines=[g.buffer(-.24).boundary.buffer(.07),stripe(0,-.5,0,.5)]
  if k in ('basketball','soccer'):
   lines.append(g.centroid.buffer(W*.12).boundary.buffer(.07))
   for sign in [-1,1]:
    for v in [-.15,.15]:lines.append(stripe(sign*.5,v,sign*.32,v))
    lines.append(stripe(sign*.32,-.15,sign*.32,.15))
  else:
   for sign in [-1,1]:
    lines.extend([stripe(-.49,.38*sign,.49,.38*sign),stripe(.27*sign,-.38,.27*sign,.38)])
   lines.append(stripe(-.27,0,.27,0))
  face(s.union_all(lines).intersection(g),'Mark',-.044)
 else:continue
 stats[k]+=1;finish('Site-'+k+'-'+str(n))
# Seed forest canopy symbols only in forest polygons; mask buildings, circulation, water and pitches.
forest=s.union_all([g for g,t in layer('Green') if t['tags'].get('landuse')=='forest'])
mask=s.union_all([shape(b['FootprintXZ_m']).buffer(4) for b in D]+[g.buffer(4) for cat in ['Roads','Water','Sports','Plazas'] for g,t in layer(cat)]+[g.buffer(2.5) for g,t in layer('Paths')])
land=forest.intersection(next(layer('Boundary'))[0]).difference(mask).buffer(-2.65)
s.prepare(land);rng=random.Random(803);trees=0
for x0 in range(-610,660,7):
 for z0 in range(-730,750,7):
  x=x0+rng.uniform(-1.25,1.25);z=z0+rng.uniform(-1.25,1.25)
  if not s.contains_xy(land,x,z) or rng.random()<.15:continue
  r=rng.uniform(1.75,2.6);h=rng.uniform(5,8.4);trees+=1
  m=rng.choice(['Leaf','Sage','Fir'])
  for j in range(6):
   def v(i,R,y):return (x+R*math.cos(i*pi/3),y,z+R*math.sin(i*pi/3))
   for k,r1,r2,y1,y2 in [('Bark',.14,.10,-.62,h*.49),('Fir',.14,r,h*.32,h*.56),(m,r,r*.79,h*.56,h*.84),(m,r*.79,.01,h*.84,h)]:
    quad(k,v(j,r1,y1),v(j,r2,y2),v(j+1,r2,y2),v(j+1,r1,y1))
finish('Site-Forest')
print(stats,trees,count)
f.close()

