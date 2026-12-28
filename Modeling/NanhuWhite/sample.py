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
for i,b in enumerate(db,1):
 if b['Scope']!='界内候选':continue
 p=shape(b['FootprintXZ_m'])
 a=ar[s.contains_xy(p,x,y)]
 v=a[(a>0)&(a<200)]
 print(i,len(v),len(a),round(float(np.median(v)),1) if len(v) else '-',end=' / ')
