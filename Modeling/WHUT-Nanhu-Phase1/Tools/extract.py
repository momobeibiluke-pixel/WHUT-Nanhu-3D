import json,collections
from shapely.geometry import Polygon,Point,LineString,shape,mapping
data=json.load(open('Assets/Source/GIS/osm.json',encoding='utf8'))
es=data['elements']
def coords(g):return [(i['lon'],i['lat']) for i in g]
b=next(e for e in es if e['id']==240494784)
border=Polygon(coords(b['geometry']))

import re,csv,math
from pathlib import Path
from pyproj import Transformer
from shapely.ops import transform,unary_union,polygonize
from shapely import make_valid,affinity
G=Path('Assets/Source/GIS')
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=1),encoding='utf8')
def table(p,rows):
 with open(p,'w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
  for row in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in row.items()})
tf=Transformer.from_crs(4326,32650,always_xy=True)
def project(g):return transform(tf.transform,g)
B=project(border)
x0,y0=[round(v) for v in B.centroid.coords[0]]
def local(g):return affinity.translate(project(g),-x0,-y0)
dump(G/'Origin.json',dict(epsg=32650,easting=x0,northing=y0,axes='X east, Z north; Y unverified',source=data['osm3s']))
layers=collections.defaultdict(list);db=[]
def put(k,g,p):
 if not g.is_empty:layers[k].append(dict(type='Feature',properties=p,geometry=mapping(g)))
def geom(e):
 t=e.get('tags',{})
 if e['type']=='node':return Point(e['lon'],e['lat'])
 if e['type']=='relation':
  if t.get('type')!='multipolygon':return
  def rings(role):
   lines=[LineString(coords(m['geometry'])) for m in e['members'] if m['role']==role and 'geometry' in m]
   return unary_union(list(polygonize(lines)))
  return rings('outer').difference(rings('inner'))
 c=coords(e['geometry'])
 if c[0]==c[-1] and (t.get('area')=='yes' or ('highway' not in t and not t.get('barrier'))):return make_valid(Polygon(c))
 return LineString(c)
alias={'新一教学楼':'博学主楼','新二教学楼':'博学东楼','新三教学楼':'博学西楼','新四教学楼':'博学北楼','武汉理工大学南湖校区图书馆':'南湖图书馆（心至楼）'}
for a,z in zip('一二三四五六七八','76543281'):alias['北'+a+'宿舍楼']='智园'+z+'舍'
for a,n in [('越',7),('慧',6),('智',11)]:
 for j in range(1,n+1):alias[f'{a}苑{j}舍']=f'{a}园{j}舍'
def use(s,t):
 for pat,key in [('图书馆','图书馆'),('宿舍|公寓|舍$','住宿'),('实验','实验教学'),('体育馆|游泳','体育'),('食堂','餐饮'),('超市','商业'),('办公','办公'),('博学','教学'),('立心|立功|立德|立行|立言','创新创业园楼宇'),('学院|物理|力学|化学|统计','院系楼')]:
  if re.search(pat,s):return key
 return {'dormitory':'住宿','guardhouse':'门卫','roof':'顶棚','stadium':'体育','school':'教育建筑','university':'高校建筑','college':'高校建筑'}.get(t['building'],'餐饮' if t.get('amenity')=='restaurant' else '待核')
for e in es:
 t=e.get('tags',{});g=geom(e)
 if g is None or g.is_empty or not g.intersects(border):continue
 sid=e['type']+'/'+str(e['id']);url='https://www.openstreetmap.org/'+sid
 raw=t.get('name','');p=dict(OSM=sid,name=raw,source=url,tags=t)
 if e==b:put('Boundary',border,p);continue
 if t.get('building') and g.area:
  uid='NH-'+e['type'][0].upper()+str(e['id']);l=local(g);anchor=l.representative_point()
  cross=not border.covers(g);roof=t['building']=='roof'
  nm=alias.get(raw.replace(' ',''),raw) or '未核名·'+uid
  floor=int(t['building:levels']) if t.get('building:levels','').isdigit() else None
  src=[url];acc='OSM有名' if raw else 'OSM缺名'
  if raw.replace(' ','') in alias or raw in ['南湖体育馆','南湖游泳馆','智苑食堂','越苑食堂','南湖校区服务楼','立行楼','立德楼','立言楼','立功楼','立心楼']:
   src+=['GIS'];acc='名称交叉核对'
  if e['id']==20963987:floor=11;src+=['ARCH','LIB']
  typ=use(nm,t)
  status='界外贴边' if g.touches(border) else '跨界待查' if cross else '顶棚单列' if roof else '界内候选'
  rank='P0' if cross or roof or not raw else 'P1' if typ in ['教学','图书馆','体育'] else 'P2' if typ!='住宿' else 'P3'
  row=dict(BuildingID=uid,BuildingName=nm,BuildingType=typ,Position={'x':round(anchor.x,3),'y':None,'z':round(anchor.y,3)},Footprint=mapping(g),Height=None,FloorCount=floor,ModelPath=None,ReferenceSources=src,AccuracyLevel=acc+' / 轮廓未实测',OriginalName=raw,OSMType=t['building'],Scope=status,Area_m2=round(l.area,1),InsidePct=round(project(g.intersection(border)).area/l.area*100,2),Priority=rank,FloorSource='ARCH 地上层' if e['id']==20963987 else 'OSM 未复核' if floor else '',ProposedPath='Assets/Models/'+uid+'/'+uid+'.fbx')
  db.append(row);continue
 k=None
 if 'building:part' in t:k='Parts'
 elif 'entrance' in t or t.get('barrier')=='gate':k='Entrances'
 elif t.get('natural')=='water' or 'water' in t or 'waterway' in t:k='Water'
 elif t.get('place')=='square' or (g.area and t.get('highway')=='pedestrian'):k='Plazas'
 elif t.get('highway') in ['path','footway','pedestrian','steps','cycleway','bridleway']:k='Paths'
 elif 'highway' in t:k='Roads'
 elif t.get('natural') in ['wood','tree','tree_row','scrub','grassland'] or t.get('landuse') in ['forest','grass','meadow','village_green','flowerbed'] or t.get('leisure') in ['garden','park']:k='Green'
 elif t.get('leisure') in ['pitch','track','stadium','sports_centre']:k='Sports'
 elif t.get('barrier'):k='Barriers'
 elif raw or 'amenity' in t:k='POI'
 if k:
  clipped=g.intersection(border)
  if (g.area and not clipped.area) or (g.length and not clipped.length):continue
  put(k,clipped,p)
db.sort(key=lambda r:(-r['Position']['z'],r['Position']['x']))
for i,r in enumerate(db,1):
 r['MapNo']=i
 g=shape(r['Footprint']);r['FootprintXZ_m']=mapping(transform(lambda x,y:(round(x,3),round(y,3)),local(g)))
 put('Buildings',g,{k:v for k,v in r.items() if not isinstance(v,(dict,list))})
for k,fs in layers.items():dump(G/(k+'.geojson'),dict(type='FeatureCollection',features=fs))
dump('BuildingDatabase.json',db)
rows=[{k:v for k,v in r.items() if not k.startswith('Footprint')} for r in db]
table('BuildingDatabase.csv',rows)
table('Reports/界内建筑.csv',[r for r in rows if r['Scope']=='界内候选'])
table('Reports/待核清单.csv',[r for r in rows if not r['OriginalName'] or r['Scope']!='界内候选'])
table('Reports/建模优先级.csv',sorted([dict(Priority=r['Priority'],MapNo=r['MapNo'],BuildingID=r['BuildingID'],Name=r['BuildingName'],Action={'P0':'核名与边界确认，暂停建模','P1':'标志建筑先校平立剖及高度','P2':'校核用途、层高与立面','P3':'宿舍逐栋核号、分栋建LOD'}[r['Priority']]) for r in rows],key=lambda r:r['Priority']))
stats={k:len(v) for k,v in layers.items()}
print(stats, x0,y0,round(B.area),collections.Counter(r['Scope'] for r in db),collections.Counter(r['Priority'] for r in db))
print([(r['MapNo'],r['BuildingName'],r['InsidePct']) for r in db if r['Scope']=='跨界待查' or '图书馆' in r['BuildingName']])
print('name floor gis',[(sum(bool(r[k]) for r in db),sum(bool(r[k]) and r['Scope']=='界内候选' for r in db)) for k in ['OriginalName','FloorCount']],sum('GIS' in r['ReferenceSources'] for r in db))
print('lengths',[(k,round(unary_union([project(shape(f['geometry'])) for f in layers[k] if 'Line' in f['geometry']['type']]).length)) for k in ['Paths','Roads']])
assert len(db)==len(set(r['BuildingID'] for r in db))
assert all(shape(r['Footprint']).is_valid for r in db)
