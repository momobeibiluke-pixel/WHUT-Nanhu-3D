"""Reconcile before and after evidence. No Unity or Blender invocation."""
from evidence import *
from catalog import cameras,groups,issues,photos,names
def read(n):return rows(R/(n+'.csv'))
def tag(a,b):
 u={a,b}
 if (a,b) in [(14,15),(14,18),(18,26)]:return 'X01'
 if (a,b) in [(56,57),(58,59),(58,61),(58,62)]:return 'X02'
 if u&set(range(104,112)):return 'E01'
 if u&{251,252}:return 'P04'
 if b>=261 or b==112:return 'P03'
 if u&set(range(33,38)):
  if u&{86,87,88}:return 'A05'
  if u&{89,90}:return 'A03'
  return 'A04'
 if u&set(range(38,44)):
  if u&{91,92,93,99}:return 'C05'
  if u&{60,43}:return 'C07'
  return 'C06'
 if u&set(range(44,49)):return 'S01'
 if u&set(range(49,56)):return 'S03'
 if u&{86,87,88}:return 'A05'
 if u&{89,90}:return 'A07'
 if u&{13,14,16,17,22,23,24,25}:return 'R01'
 if u&{29,30,31,28}:return 'G02'
 if u&{76,77,78,83}:return 'N03'
 if u&{79,80,81,82,84}:return 'N02'
 if u&{69,70,73}:return 'P06'
 if u&{71,72}:return 'D01'
 if u&{63,64,65}:return 'P05'
 if u&{91,92,93,94,95,96,99}:return 'D02'
 return 'G01'
def pair(r):return int(r['a']),int(r['b'])
def verify():
 a=read('before-intersections');b={pair(t):t for t in read('after-intersections')}
 assert len(a)==254 and len(b)==7 and set(b).issubset(map(pair,a))
 members={int(t['id']):t['object'] for t in read('after-objects')}
 index={t[0]:t for t in issues}
 areas={'X01':('地被与花池或平台压边共占局部体积。','植被与铺景保留，列入环境复核。'),'X02':('阅览家具或书架组合中存在背板、五金与主体相交。','保留家具组合，列入室内资产复核。')}
 pairs=[]
 for k,t in enumerate(a,1):
  x,y=pair(t);code=tag(x,y);after=b.get((x,y))
  assert (code in areas)==bool(after)
  if code in areas:why,action=areas[code]
  else:why,action=index[code][2:4]
  pairs.append([f'B{k:03}',x,members[x],y,members[y],*[t[key]for key in ('x0','z0','y0','x1','z1','y1')],t['overlap_m3'],after['overlap_m3'] if after else '<0.0000001',code,why,action,'保留复核' if after else '低于统计阈值'])
 table(R/'pair-audit.csv',['编号','ID-A','对象 A','ID-B','对象 B','原相交包围盒 X0','Z0','Y0','X1','Z1','Y1','修前 m³','修后 m³','关联工项','该组原问题','该组处理','本对象对复验'],pairs)
 table(R/'issues.csv',['编号','位置（米）','原问题与原因','处理','复验与限制','关联剖面','相机','数据文件'],issues)
 before=read('before-portal');after=read('after-portal');results=[]
 def key(r):return tuple(r[j]for j in ['link','member','seat'])
 for i,(u,t)in enumerate(zip(before,after),1):
  assert key(u)==key(t)
  allow=t['link']=='rear-frame-clearance'
  wanted=170 if allow else 0
  assert abs(float(t['nearest_mm'])-wanted)<.1 and float(t['clash_m3'])<1e-7
  results.append([f'P{i:03}',*key(t),members[int(t['member'])],members[int(t['seat'])],*[t[k] for k in ['minX','minZ','minY','maxX','maxZ','maxY']],u['nearest_mm'],t['nearest_mm'],u['clash_m3'],t['clash_m3'],('设计留距 170 mm' if allow else '接触'),'符合模型目标'])
 assert len(results)==153
 table(R/'portal-audit.csv',['编号','关系','构件','承托或邻件','名称','对方名称','构件 X0','Z0','Y0','X1','Z1','Y1','原间隙 mm','新间隙 mm','原交叠 m³','新交叠 m³','目标','复验'],results)
 for n in ('before','after'):
  a=read(n+'-objects')
  assert len(a)==182 and [int(t['id'])for t in a if t['status']!='No error']==[19,20,97,98,115,116]
  assert not any(int(t[k]) for t in a if t['status']=='No error' for k in ['badOrientation','duplicateFaces','boundaries'])
  levels=read(n+'-levels')
  print(n,len(levels),sum(int(t['samples'])for t in levels),sum(int(t['badSeat'])for t in levels),sum(int(t['low'])for t in levels),min(float(t['minNet_m'])for t in levels))
 a=read('after-bearings');assert len(a)==3119 and all(t['finding']=='SEATED'for t in a)
 a=read('after-contacts');assert len(a)==10927 and all(float(t['gap_m'])<=.001 for t in a)
 a=read('screen-seats');assert len(a)==820 and all(float(t['newGap_m'])==0 for t in a)
 assert len(read('after-stops'))==1144 and all(t['passed']=='True' for t in read('after-stops'))
 assert len(read('after-routes'))==64 and all(t['pass']=='True' and int(t['headHits'])==0 and float(t['minHeadroom'])>=2.8 for t in read('after-routes'))
 assert len(read('after-barriers'))==16 and all(t['passed']=='True' for t in read('after-barriers'))
 assert len(read('Walk/markers'))==802 and all(t['pass']==t['grounded']=='True' for t in read('Walk/markers'))
 for k in ('Core','Atrium','Reading','Spiral'):
  subset=[t for t in read('Walk/markers') if t['route'].startswith(k)]
  assert max(abs(float(t['Y'])-float(t['targetY'])) for t in subset)<(.1701 if k=='Spiral'else .0251)
 assert set(cameras)==set(t['id']for t in read('cameras')) and len(cameras)==95
 for t in issues:
  assert len(t)==8 and (R/'Sections'/(t[5]+'.svg')).is_file() and t[6] in cameras and (R/t[7]).is_file()
 print('OK',len(issues),'issues',len(pairs),'pairs',len(results),'portal links')
if __name__=='__main__':verify()
