from pathlib import Path
import json,math,random,struct
from shapely.geometry import shape,Polygon,box as rect,Point
from shapely.affinity import rotate,translate
from shapely import constrained_delaunay_triangles,orient_polygons
exec((Path(__file__).parent/'library.py').read_text(encoding='utf-8-sig').split('# Main volumes')[0].replace('Library.bytes','Garden.bytes'))
db=json.load(open('BuildingDatabase.json',encoding='utf8'))
p=rotate(translate(shape(db[42]['FootprintXZ_m']),-44.43,-92.47),13.5,origin=(0,0))
core=rect(-X,-Z,X,Z)
exclude=core.buffer(.8).union(rect(-14,-60,14,-Z)).union(rect(-33,Z,33,60))
random.seed(141)
def crown(x,y,z,r):
 for k in range(7):
  def v(j,rad,h):return (x+rad*r*cos(j*2*pi/7),y+h*r,z+rad*r*sin(j*2*pi/7))
  q('Leaves',v(k,.35,0),v(k,.93,.51),v(k+1,.93,.51),v(k+1,.35,0))
  q('Sage',v(k,.93,.51),v(k,.55,1.09),v(k+1,.55,1.09),v(k+1,.93,.51))
  q('Sage',v(k,.55,1.09),v(k,.02,1.34),v(k+1,.02,1.34),v(k+1,.55,1.09))
for j,y in enumerate([1.25,2.55,3.85,5.1,6]):
 a=Polygon(p.exterior).buffer(-j*2.85,join_style=2).union(core).intersection(p)
 b=Polygon(p.exterior).buffer(-(j+1)*2.85,join_style=2).union(core).intersection(p) if j<4 else core
 band=a.difference(b).difference(exclude).buffer(-.56,join_style=2)
 for t in constrained_delaunay_triangles(band).geoms:
  for x,z in list(orient_polygons(t,exterior_cw=True).exterior.coords)[:3]:G['Lawn'].extend((x,y+.025,z))
 for x in range(-55,56,2):
  for z in range(-51,52,2):
   a=x+random.random();b=z+random.random()
   if band.contains(Point(a,b)):
    crown(a,y+.02,b,random.uniform(.32,.62))
flush('Terrace beds')
box('Paving',-4.6,4.6,-Z-1.6,-Z+.4,5.77,6.72)
box('Shade',-4,4,-Z-1.48,-Z+.13,5.67,5.9)
for sign in [-1,1]:
 for j in range(5):
  x=sign*9.7;z=-Z-15.6+j*3
  box('Wood',x-.1,x+.1,z+.2,z+2.3,j*1.2+2.56,j*1.2+2.77)
  box('Cap',x-.08,x+.08,z+.45,z+2.27,j*1.2+2.48,j*1.2+2.56)
for j in range(36):
 a=-Z-15.7+j*.42
 box('Stone',-10.67,10.67,a-.035,a+.04,(j+1)/6-.046,(j+1)/6+.005)
flush('Approach')
f.close()
print(count)

