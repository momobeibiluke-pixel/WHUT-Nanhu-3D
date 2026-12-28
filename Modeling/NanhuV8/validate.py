import json,re,csv,numpy as np,shapely as s
from pathlib import Path
from shapely.geometry import shape,Polygon
from shapely.affinity import translate
a=Path(__file__).resolve().parents[2]/'Assets'
scene=(a/'NanhuDistrict.unity').read_text(encoding='utf8')
out=Path(__file__).parent
blocks=scene.split('--- !u!')
def coord(t):
 return [float(v) for v in re.search('m_LocalPosition: {x: (.*?), y: (.*?), z: (.*?)}',t).groups()]
T={};M={}
for t in blocks:
 if t.startswith('4 &'):
  oid=re.search('m_GameObject: {fileID: (.*?)}',t)[1]
  T[t.splitlines()[0][3:]]=(oid,coord(t),re.search('m_Father: {fileID: (.*?)}',t)[1])
 if t.startswith('33 &') and 'guid:' in t:
  M[re.search('m_Mesh: .*guid: (.*?),',t)[1]]=re.search('m_GameObject: {fileID: (.*?)}',t)[1]
def pos(id):
 z=np.array([0.,0.,0.])
 while id!='0':
  obj,v,id=T[id];z+=v
 return z
P={v[0]:pos(i) for i,v in T.items()}
report=[]
for b in json.load(open('BuildingDatabase.json',encoding='utf8')):
 if b['Scope']!='界内候选':continue
 key=b['BuildingID'];g=shape(b['FootprintXZ_m'])
 def mesh(p):

  guid=re.search('guid: (.*)',Path(str(p)+'.meta').read_text())[1]
  x,y,z=P[M[guid]]
  d=p.read_text();vs=np.frombuffer(bytes.fromhex(re.search('_typelessdata: (.*)',d)[1]),dtype='<f4').reshape(-1,6)
  idx=np.frombuffer(bytes.fromhex(re.search('m_IndexBuffer: (.*)',d)[1]),dtype='<u2')
  tri=vs[idx,:3].reshape(-1,3,3)
  pl=s.union_all([Polygon(q[:,[0,2]])for q in tri if np.ptp(q[:,1])<.0001 and abs(q[0,1])<.0001])
  from shapely.affinity import rotate
  return translate(rotate(pl,-13.5 if b['MapNo']==43 else 0,origin=(0,0)),x,z)
 if b['MapNo']==43:
  pl=s.union_all([mesh(next((a/'LibraryDetail').glob('*'+label+'*.asset'))) for label in ('01 Terrace ring','02 Slabs and galleries-Paving')])
 else:pl=mesh(a/'White'/(key+'.asset'))
 report.append([b['MapNo'],key,b['BuildingName'],round(g.area,2),round(s.hausdorff_distance(g.boundary,pl.boundary),6),round(g.symmetric_difference(pl).area,4)])
print(len(report),max(r[4] for r in report),max(r[5] for r in report))
with open(out/'Audit.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('编号 ID 名称 占地平方米 基础网格与GIS最大边界偏差米 差异面积平方米'.split());w.writerows(report)


