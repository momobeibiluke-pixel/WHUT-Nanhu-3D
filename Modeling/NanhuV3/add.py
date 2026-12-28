# Sports centre. Fit to the bright Sentinel roof pixels, not the outer parcel.
import rasterio
from statistics import median
init(83)
def xy(x,z):
 a,_,b=w(x,0,z);return 243528+a,3378456+b
with rasterio.open('Assets/Source/Satellite/WHUT_S2_20261007.tif') as d:
 points=[(x,z) for x in range(-210,-90,2) for z in range(-450,-320,2)]
 rp=[p for p,v in zip(points,d.sample([xy(*p) for p in points])) if v.mean()>200]
 cx,cz=[round(sum(t)/len(t)) for t in zip(*rp)];R=round((4*len(rp)/pi)**.5)
with rasterio.open('../NanhuWhite/CNBH_Nanhu.tif') as h:
 vh=[float(v[0]) for v in h.sample([xy(x,z) for x in range(cx-R,cx+R,10) for z in range(cz-R,cz+R,10) if hypot(x-cx,z-cz)<R]) if v[0]>0]
 print('Gym',cx,cz,R,median(vh),max(vh))
def ring(m,r1,y1,r2,y2):
 for j in range(120):
  def t(i,r,y):return (cx+cos(i*pi/60)*r,y,cz+sin(i*pi/60)*r)
  quad(m,t(j,r1,y1),t(j,r2,y2),t(j+1,r2,y2),t(j+1,r1,y1))
# Axisymmetric roof study
ring('ArenaGlass',R*.94,0,R*.94,5.4)
ring('Shade',R*.94,5.4,R,6)
ring('ArenaGlass',R,6,R*1.02,10.85)
for i in range(6):
 y=6+.93*i;r=R*(1+.004*i)
 ring('Steel',r+.32,y,r+.32,y+.16);ring('Steel',r+.32,y+.16,r-.1,y+.16)
for j in range(120):
 t=j*pi/60
 for r,y,h in [(R*.94,0,5.4),(R+.35,6,10.85)]:
  block('Frame',cx+cos(t)*r,cz+sin(t)*r,.26,.14,y,h,t)
ring('Zinc',R*1.025,10.85,R*1.025,11.24)
for i in range(12):
 a=i/12;b=(i+1)/12
 ring('Roof' if i%2 else 'Zinc',R*1.025*(1-a),11.24+.76*a*(2-a),R*1.025*(1-b),11.24+.76*b*(2-b))
# canopy bands on perimeter, with columns
for sign in [-1,1]:
 z=cz+sign*(R+5)
 block('Zinc',cx,z,2*R+10,7,4.6,5.4)
 for j in range(-5,6):block('Chalk',cx+j*R/5,z,.7,.7,0,4.6)
 for j in range(-9,10):block('Frame',cx+j*R/10,z+sign*3.52,.06,.09,4.6,5.39)
for j in range(-5,6):
 block('Chalk',cx+j*3,cz-R+1,.36,.55,0,4.7)
 block('Doors',cx+j*3,cz-R+1.3,2.8,.22,0,3.15)
finish()
# South gate pair. Estimate silhouette height from apparent roof proportions.
for i in [100,101]:
 init(i)
 g=rotate(shape(D[i-1]['FootprintXZ_m']),13.5,origin=(0,0));x,z=g.centroid.coords[0]
 W=g.bounds[2]-g.bounds[0];H=W*.78
 for m,a,b,y,h in [('Stone',.56,.52,0,.10),('ArenaGlass',.55,.51,.1,.68),('Chalk',.58,.54,.68,.76),('Granite',.46,.43,.76,.84),('Shade',.68,.67,.84,.87),('Zinc',1,1,.975,1)]:
  block(m,x,z,W*a,W*b,H*y,H*h)
 for j in range(4):
  def T(a,b,y):
   t=j*pi/2
   return x+W*(a*cos(t)-b*sin(t)),y*H,z+W*(a*sin(t)+b*cos(t))
  quad('Zinc',T(-.34,-.34,.87),T(-.5,-.5,.975),T(.5,-.5,.975),T(.34,-.34,.87))
  quad('Porcelain',T(-.275,-.259,.7),T(.275,-.259,.7),T(.275,-.259,.52),T(0,-.259,.34))
  quad('Porcelain',T(-.275,-.259,.7),T(0,-.259,.34),T(0,-.259,.34),T(-.275,-.259,.52))
  for k in range(1,8):
   a=-.275+k*.55/8
   quad('Frame',T(a,-.261,.1),T(a,-.261,.68),T(a+.004,-.261,.68),T(a+.004,-.261,.1))
 for k in range(5):block('Shade',x,z,W*.563,W*.526,H*(.13+.035*k),H*(.14+.035*k))
 finish()
# South inscription in central traffic island. North inscription separate.
init(100)
block('Stone',15.6,-624,17.7,1.25,0,2.95)
block('Hedge',15.6,-625.35,18,1.34,0,.75)
for j in range(12):block('Joint',7.1+j*1.55,-624.64,.025,.06,.74,2.95)
for x in [-.4,31.6]:
 block('ArenaGlass',x,-623,2.65,3.1,.5,2.7)
 block('Stone',x,-623,2.76,3.15,0,.55)
 block('Shade',x,-623,3.18,3.6,2.7,2.96)
finish()
init(0)
block('NorthStone',0,0,19,1.6,0,3)
for j in range(-6,7):block('Joint',1.5*j,-.82,.023,.04,.16,2.99)
block('Hedge',0,-1.46,18.8,1.2,0,.52)
for x in [-11.8,11.8]:
 block('Stone',x,0,3.2,3.5,0,.78)
 block('Doors',x,0,3.05,3.34,.78,3.1)
 block('Shade',x,0,3.52,3.86,3.1,3.35)
 for j in range(-2,3):block('Chalk',x+j*.69,-1.69,.055,.08,.77,3.11)
 for y in [2.55,2.78,2.97]:block('Chalk',x,-1.7,3.1,.09,y,y+.04)
finish()
print(len(out),sum(len(r['v'])//9 for r in out))
(U/'CampusData.json').write_text(json.dumps(dict(rows=out),separators=(',',':')),encoding='utf8')

