from extract import *
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
im=Image.new('RGB',(3000,2860),'#f4f7f6');d=ImageDraw.Draw(im)
navy='#12374a';teal='#007970'
@lru_cache(None)
def font(n,b):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',n)
def txt(x,y,t,size=28,c=navy,b=False,anchor='lt'):
 d.text((x,y),t,font=font(size,b),fill=c,anchor=anchor)
x1,y1,x2,y2=B.bounds
scale=min(2070/(x2-x1),2360/(y2-y1))
def xy(x,y):return (132+(x-x1)*scale,264+(y2-y)*scale)
def draw(g,fill,stroke,w):
 if g.geom_type=='Polygon':
  pts=[xy(*v) for v in g.exterior.coords];d.polygon(pts,fill=fill)
  if stroke:d.line(pts,stroke,w)
  for hole in g.interiors:d.polygon([xy(*v) for v in hole.coords],'#f9faf6',stroke)
 elif g.geom_type=='LineString':d.line([xy(*v) for v in g.coords],stroke,w)
 elif g.geom_type=='Point':
  x,y=xy(g.x,g.y);d.ellipse((x-4,y-4,x+4,y+4),fill=stroke)
 elif hasattr(g,'geoms'):
  for a in g.geoms:draw(a,fill,stroke,w)
d.rectangle((0,0,3000,179),navy);txt(95,48,'武汉理工大学  /  南湖校区     建筑与地理数据核查',61,'white',True)
txt(2900,76,'01    ·    OSM    /    2026.12.26',32,'#95dcd0',True,'rt')
d.rectangle((70,222,2230,2690),'#e9eff0')
draw(B,'#ffffff',navy,5)
for k,color,edge,w in [('Green','#bbdbbe','#9dc8aa',2),('Sports','#e4dbcc','#bda78f',2),('Plazas','#f7e6be','#dcc69a',3),('Water','#71c5ee','#3685aa',3),('Roads','#d7dfe3','#b5c1c9',8),('Paths','#e6dfcf','#b3967a',3)]:
 for f in layers[k]:draw(project(shape(f['geometry'])),color,edge,w)
colors=['#284d6b','#059583','#db7723','#9075a7','#a5a6aa']
def cat(r):return 4 if r['Scope']=='界外贴边' else 3 if r['Scope']=='顶棚单列' else 2 if not r['OriginalName'] else 1 if 'GIS' in r['ReferenceSources'] else 0
for r in db:draw(project(shape(r['Footprint'])),colors[cat(r)],navy,2)
used=[]
for r in db:
 x,y=xy(x0+r['Position']['x'],y0+r['Position']['z'])
 for radius in range(0,250,10):
  opts=[(round(x+radius*math.cos(j*.39)),round(y+radius*math.sin(j*.39))) for j in range(16)]
  ok=next(((a,b) for a,b in opts if all(abs(a-u)>47 or abs(b-v)>31 for u,v in used)),None)
  if ok:break
 a,b=ok;used.append(ok)
 if radius>10:d.line((x,y,a,b),navy,3)
 d.rounded_rectangle((a-22,b-14,a+22,b+14),7,'white',navy,1);txt(a,b,str(r['MapNo']),20,navy,True,'mm')
txt(2154,274,'N',33,navy,True,'mt');d.polygon([(2154,312),(2135,380),(2154,362),(2173,380)],navy)
d.rectangle((160,2615,160+100*scale,2623),navy);txt(160,2632,'100 m',24)
d.rectangle((2270,222,2930,2690),'white')
def heading(y,t):txt(2312,y,t,35,teal,True)
heading(272,'01    核查范围')
txt(2312,358,'95   个界内建筑候选',44,navy,True)
txt(2312,453,'1.086 km²   ·   OSM 校区面',32)
txt(2312,520,'非权属边界，未作实地测量',29)
heading(659,'02    名称与归属')
for i,(n,col) in enumerate(zip(['仅 OSM 有名','名称交叉核对','待核名','顶棚单列','界外贴边'],colors)):
 yy=755+74*i;d.rectangle((2312,yy,2350,yy+36),col);txt(2382,yy,n,30);txt(2860,yy,str(sum(cat(r)==i for r in db)),31,navy,True,'rt')
heading(1190,'03    优先核查建筑')
for j,r in enumerate([a for a in db if a['Priority']=='P1']):
 yy=1280+j*71;txt(2312,yy,str(r['MapNo']).zfill(2),30,teal,True);txt(2410,yy,r['BuildingName'],30)
heading(1860,'04    地物图例')
for j,(t,c) in enumerate([('道路','#b5c1c9'),('步行及慢行','#b3967a'),('水面','#71c5ee'),('绿地与公园','#bbdbbe'),('广场与步行面','#f7e6be'),('运动场地','#e4dbcc')]):
 yy=1940+j*65;d.rectangle((2312,yy,2350,yy+31),c);txt(2382,yy,t,27)
txt(2312,2425,'图中编号对应清单 MapNo。',28);txt(2312,2490,'空白处表示缺少该类记录，',28);txt(2312,2540,'无法据此判定现场为空地。',28)
txt(86,2753,'© OpenStreetMap contributors   ·   ODbL 1.0   ·   www.openstreetmap.org/copyright',30)
txt(2910,2753,'WGS 84 / UTM 50N    ·    EPSG:32650    ·    内部核查',29,navy,False,'rt')
im.save('Overview.png')
im.resize((900,858),Image.Resampling.LANCZOS).save('Reports/Preview.png')
