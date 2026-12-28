import shapely as s,numpy as np,json,rasterio as rio,pathlib
from shapely.geometry import shape
from rasterio.windows import Window
out=pathlib.Path('../NanhuWhite')
db=json.load(open('BuildingDatabase.json',encoding='utf8'))
with rio.open('Work/height.tif') as src:
 w=Window(3200,16500,190,190)
 ar=src.read(1,window=w)
 tr=src.window_transform(w)
 with rio.open(out/'CNBH_Nanhu.tif','w',driver='GTiff',width=190,height=190,count=1,dtype='float32',transform=tr,crs=src.crs,compress='deflate') as dst:dst.write(ar,1)
y,x=np.indices(ar.shape)
x=tr.c+10*x+5-243528
y=tr.f-10*y-5-3378456
import shapely.affinity
import csv,pyproj,collections
from shapely.ops import transform
U=pathlib.Path(__file__).resolve().parents[2]/'Assets'
proj=pyproj.Transformer.from_crs(4326,32650,always_xy=True)
def layer(k):
 for f in json.load(open('Assets/Source/GIS/'+k+'.geojson',encoding='utf8'))['features']:
  yield s.affinity.translate(transform(proj.transform,shape(f['geometry'])),-243528,-3378456)
rows=[];report=[];seq=0
def mesh(poly,k,name,ht=0,key=None):
 global seq
 if poly.is_empty:return
 if poly.geom_type!='Polygon':
  for p in getattr(poly,'geoms',[]):mesh(p,k,name,ht)
  return
 seq+=1
 poly=s.orient_polygons(poly)
 xx,zz=poly.centroid.coords[0]
 vs=[]
 def tri(a,b,c):
  for X,Y,Z in [a,b,c]:vs.extend([round(X-xx,4),round(Y,3),round(Z-zz,4)])
 ts=s.constrained_delaunay_triangles(poly).geoms
 assert abs(sum(t.area for t in ts)-poly.area)<.01
 for t in ts:
  a,b,c=[(X,ht,Z) for X,Z in list(s.orient_polygons(t,exterior_cw=True).exterior.coords)[:3]]
  tri(a,b,c)
  if ht:tri((c[0],0,c[2]),(b[0],0,b[2]),(a[0],0,a[2]))
 if ht:
  for r in [poly.exterior,*poly.interiors]:
   for (X,Z),(A,B) in zip(r.coords,r.coords[1:]):
    tri((X,0,Z),(X,ht,Z),(A,ht,B));tri((X,0,Z),(A,ht,B),(A,0,B))
 rows.append(dict(key=key or 'site'+str(seq),label=name,group=k,x=xx,z=zz,v=vs))
for k in ['Boundary','Green','Sports','Water','Plazas','Roads','Paths']:
 for j,g in enumerate(layer(k)):mesh(g,k,k+str(j))
for i,b in enumerate(db,1):
 if b['Scope']!='界内候选':continue
 p=shape(b['FootprintXZ_m'])
 a=ar[s.contains_xy(p,x,y)]
 v=a[(a>0)&(a<200)]
 med=round(float(np.median(v)),1) if len(v) else None
 h=None;reason='覆盖不足或少于4个有效像元'
 if len(v)>=4 and len(v)>=.7*len(a):
  h=round(med);reason='CNBH 2020 遥感估算，取整米'
 if i==43:
  h=55.2;reason='二手资料待核，仅11层主体。基座高度未知'
  core=p.intersection(next(layer('Parts')))
  mesh(p.difference(core),'Podium','图书馆基座 高度未核')
  p=core
 if i==35:h=None;reason='1层超市与遥感值存疑'
 status='Pending' if not h else ('Reported' if i==43 else 'Estimated')
 key=b['BuildingID']
 mesh(p,status,key+' '+b['BuildingName']+(' 待测' if not h else ' 约'+str(h)+'m'),h or 0,key)
 report.append([i,key,b['BuildingName'],b['FloorCount'],b['FloorSource'],len(a),len(v),med,h,status,reason,'https://www.openstreetmap.org/'+('relation/' if key.startswith('NH-R') else 'way/')+key[4:]])
print(collections.Counter(r['group'] for r in rows))
assert len(set(r['key'] for r in rows))==len(rows) and len(report)==95
with open(out/'Buildings.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('编号 ID 名称 地上层数 层数来源 像元 有效像元 遥感中位数m 示意高度m 状态 依据 轮廓'.split());w.writerows(report)
(U/'MassData.json').write_text(json.dumps(dict(rows=rows),ensure_ascii=False),encoding='utf8')
