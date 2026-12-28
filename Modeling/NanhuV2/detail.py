exec(open('../NanhuV2/derive.py',encoding='utf-8-sig').read().split('# DEM reference')[0])
rows=[];vs=[];seq=400
# thin facade screen for roof level, backed by cores
block(rect(0,0,1,.006),'Library',54.6,59.4)
block(rect(0,.994,1,1),'Library',54.6,59.4)
for n in range(56):
 X=169.5+8.66*n
 panel((X-2.45-162)/492,55.6,(X+2.45-162)/492,58.6,-.0006)
for j,gs in enumerate(gaps):
 for l,r in gs:
  panel((l-162)/492,11.5+4.8*j,(r-162)/492,16.08+4.8*j,-.0008)
rows.append(dict(key='glass2',label='Upper windows and galleries',group='Glass2',x=0,z=0,v=vs))
vs=[]
for j,gs in enumerate(gaps):
 for l,r in gs:
  for n in range(round((r-l)/9)+1):
   a=(l+(r-l)*n/round((r-l)/9)-162)/492
   panel(a,11.48+4.8*j,a+.0015,16.15+4.8*j,-.001)
for n in range(18):
 a=.351+n*.0175
 panel(a,6,a+.0018,11.4,-.0014)
for y0 in [7.8,10.8,16.2,21]:panel(.35,y0,.65,y0+.11,-.0015)
rows.append(dict(key='rails',label='Mullions diagram',group='Frames',x=0,z=0,v=vs))
# stair profile from south drawing; horizontal fit to OSM outer south edge
for n in range(1,21):
 a=-.205+(n-1)*.009
 block(rect(.338,a,.662,a+.009),'Steps',0,n*6/20)
block(rect(.338,-.025,.662,0),'Steps',0,6)
for a in [.338,.622]:
 for n in range(1,6):
  b=-.205+(n-1)*.036
  block(rect(a,b,a+.04,b+.036),'Frames',0,n*1.2+.1)
(U/'DetailData.json').write_text(json.dumps(dict(rows=rows)),encoding='utf8')
