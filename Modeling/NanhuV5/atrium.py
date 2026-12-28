from pathlib import Path
src=(Path(__file__).parent/'library.py').read_text(encoding='utf-8-sig')
exec(src.split('# Main volumes')[0].replace('Library.bytes','Atrium.bytes'))
import json
from shapely.geometry import shape,Polygon,box as rect
from shapely.affinity import rotate,translate
from shapely import constrained_delaunay_triangles,orient_polygons
db=json.load(open('BuildingDatabase.json',encoding='utf8'))
p=rotate(translate(shape(db[42]['FootprintXZ_m']),-44.43,-92.47),13.5,origin=(0,0))
core=rect(-X,-Z,X,Z)
for j,(lo,hi) in enumerate(zip([0,1.25,2.55,3.85,5.1],[1.25,2.55,3.85,5.1,6])):
 g=Polygon(p.exterior).buffer(-j*2.85,join_style=2).union(core).intersection(p).difference(rect(-23,-13.5,23,13.5))
 for t in constrained_delaunay_triangles(g).geoms:
  tri=list(orient_polygons(t,exterior_cw=True).exterior.coords)[:3]
  for x,z in tri:G['Stone'].extend((x,hi,z))
  for x,z in tri[::-1]:G['Stone'].extend((x,lo,z))
 for r in [g.exterior,*g.interiors]:
  for (a,b),(c,d) in zip(r.coords,r.coords[1:]):q('Stone',(a,lo,b),(c,lo,d),(c,hi,d),(a,hi,b))
flush('Open foundation')
# Lower atrium, section 44 and plans 32-36
for side in (0,1):
 box('Core',-X+4,X-4,-Z+4,-15,6,25.8)
 box('Core',-X+4,-24.5,-15,15,6,25.8)
 for floor in [6,11.4,16.2,21]:
  slab(-24.6,24.6,-15,-13.5,floor)
  slab(-24.6,-23,-13.5,13.5,floor)
  for i in range(-5,6):
   x=4.5*i
   box('Ivory',x-.18,x+.18,-14.24,-13.82,floor,floor+4.8)
  for i in range(-2,3):
   z=4.5*i
   box('Ivory',-23.6,-23.1,z-.2,z+.2,floor,floor+4.8)
  box('Wood',-23,23,-13.7,-13.52,floor,floor+.92)
  box('Wood',-23.2,-23,-13.5,13.5,floor,floor+.92)
  box('Paving',-23,23,-13.74,-13.49,floor+.92,floor+1.02)
  box('Paving',-23.25,-22.98,-13.5,13.5,floor+.92,floor+1.02)
  for k in range(4):
   box('Oak',-22.9,22.9,-14.99,-14.92,floor+.3+k*.92,floor+.99+k*.92)
 box('Core',-X+4,X-4,-Z+4,-18,25.8,30.25)
 box('Core',-X+4,-X+9,-18,18,25.8,30.25)
 slab(-38,38,-18,-13.5,25.82)
 slab(-38,-23,-13.5,13.5,25.82)
exec(src[src.index('for side in [0,1]:'):src.index("flush('Structure')")+len("flush('Structure')")])
side=0
# 1.5, 3, 4.5 m platforms. Horizontal limits diagrammatic.
for j,h in enumerate([1.5,3,4.5]):
 z=-13.5+j*9
 box('Paving',-23,23,z,z+9,0,h)
 for k in range(10):
  box('Oak',-6,6,z-2.5+k*.25,z-2.25+k*.25,h-1.5,h-1.5+.15*(k+1))
 for sign in [-1,1]:
  x=sign*14
  for l in range(4):
   box('Wood',x-6,x+6,z+1+l*1.5,z+1.4+l*1.5,h,h+.4)
   box('Oak',x-6,x+6,z+1+l*1.5,z+1.4+l*1.5,h+.4,h+.48)
flush('Stepped reading hall')
# Fabric baffles. No reproduction of printed decoration.
for i in range(-5,6):
 for j in range(-3,4):
  x=i*3.65;z=j*3.55
  for a,b in [(x-1.35,x+1.35)]:
   box('Fabric',a,b,z-1.35,z-1.31,20.98,25.4)
   box('Fabric',a,b,z+1.31,z+1.35,20.98,25.4)
  for dx in [-1.34,1.3]:box('Fabric',x+dx,x+dx+.04,z-1.31,z+1.31,20.98,25.4)
flush('Green baffles')
# Six floor skylight and perimeter
box('Diffuser',-23,23,-13.5,13.5,25.77,25.93)
for i in range(-15,16):
 a=i*1.525
 box('Frame',a-.05,a+.05,-13.5,13.5,25.46,26)
for i in range(-9,10):
 b=i*1.49
 box('Frame',-23,23,b-.045,b+.045,25.48,26.01)
for side in [0,1]:
 box('Frame',-23.2,23.2,-13.75,-13.62,26.92,27.03)
 box('Frame',-23.2,-23.06,-13.75,13.75,26.92,27.03)
 for i in range(-15,16):box('Frame',i*1.53-.04,i*1.53+.04,-13.75,-13.62,25.82,27)
 for i in range(-9,10):box('Frame',-23.2,-23.06,i*1.5-.04,i*1.5+.04,25.82,27)
flush('6F Skylight')
court=src[src.index('for side in [0,1]:',src.index('# Atrium roof')):src.index("flush('Court')")]
exec(court.replace('range(5)','range(6)').replace('30.6+4.8','25.8+4.8'))
flush('Upper open court')
f.close()
print(count,groups)

