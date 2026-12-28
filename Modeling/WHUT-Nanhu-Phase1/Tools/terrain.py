import rasterio as rio, numpy as np,gzip,json
from pathlib import Path
from rasterio.transform import from_origin
from rasterio.windows import Window
from pyproj import Transformer
root=Path('Assets/Source')
raw=np.frombuffer(gzip.open('Work/N30E114.hgt.gz').read(),dtype='>i2').reshape(3601,3601)
a=raw[1730:1790,1150:1210].astype('int16')
with rio.open(root/'Terrain/Nanhu_DEM.tif','w',driver='GTiff',height=60,width=60,count=1,dtype='int16',crs='EPSG:4326',transform=from_origin(114+1149.5/3600,31-1729.5/3600,1/3600,1/3600),nodata=-32768) as dst:dst.write(a,1)
print(a.min(),a.max(),flush=True)
item=next(x for x in json.load(open('Work/stac.json'))['features'] if x['id']=='S2A_50RKU_20261007_0_L2A')
(root/'Satellite/scene.json').write_text(json.dumps(item,ensure_ascii=False),encoding='utf8')
url=item['assets']['visual']['href']
import subprocess,io
from PIL import Image
def readpart(start,length):
 b=subprocess.check_output(['curl.exe','--max-time','50','--retry','2','-fsSL','--range',f'{start}-{start+length-1}',url])
 assert len(b)==length
 return b
header=readpart(0,32768)
tags=Image.open(io.BytesIO(header)).tag_v2
with rio.MemoryFile() as mem:
 mem.write(header)
 with mem.open() as hdr:
  x,y=(~hdr.transform)*Transformer.from_crs(4326,hdr.crs,always_xy=True).transform(114.328,30.5111)
 for j in range((round(y)-100)//1024,(round(y)+99)//1024+1):
  for k in range((round(x)-100)//1024,(round(x)+99)//1024+1):
   i=j*11+k
   offset=tags[324][i]
   mem.seek(offset-4)
   mem.write(readpart(offset-4,tags[325][i]+8))
 mem.seek(0)
 with mem.open() as src:
  c,r=(~src.transform)*Transformer.from_crs(4326,src.crs,always_xy=True).transform(114.328,30.5111)
  w=Window(round(c)-100,round(r)-100,200,200)
  rgb=src.read([1,2,3],window=w)
  print(rgb.shape,rgb.mean(),flush=True)
  assert rgb.mean()>1
  with rio.open(root/'Satellite/WHUT_S2_20261007.tif','w',driver='GTiff',height=200,width=200,count=3,dtype='uint8',crs=src.crs,transform=src.window_transform(w),photometric='RGB') as dst:dst.write(rgb)
