"""Orthographic physical cuts, extracted from Blender model solids, without camera occlusion."""
from pathlib import Path
exec(Path('Modeling/Library/V34/build.py').read_text().split('stage=sys.argv')[0])
import gzip
R=root/'Reviews/2026-12-30/Library-V35A'
tag=sys.argv[-1]
def world(i):return mesh(i).translate(tuple(O[i].location))
cuts={}
def cut(name,axis,at,bounds,indices):
 # axis 0: Z,Y | axis 1: X,Y | axis 2: X,Z. Variables shown in Unity X/Y/Z.
 x,y,X,Y=bounds
 mat=[[[0,1,0,0],[0,0,1,0],[1,0,0,0]],[[1,0,0,0],[0,0,1,0],[0,1,0,0]],[[1,0,0,0],[0,1,0,0],[0,0,1,0]]][axis]
 clip=md.CrossSection([np.array([(x,y),(X,y),(X,Y),(x,Y)])])
 layers={}
 for i in indices:
  if i not in O:continue
  s=(world(i).transform(mat).slice(at)^clip).simplify(.00005)
  if s.is_empty():continue
  layers[i]=[p.round(6).tolist() for p in s.to_polygons() if len(p)>2]
 cuts[name]=dict(axis=axis,at=at,rect=bounds,layers=layers)
at=[27,28,29,30,31,33,34,35,36,37,86,87,88,89,90,91,92,93,99]
core=[27,28,32,38,39,40,41,42,43,60,85,89,90,91,92,93,94,99]
portal=[13,27,28,43,63,64,65,67,71,100,101,102,112,113,114,*range(201,298)]
cut('A1',0,15.72,[-15.3,15.5,-5.48,26.91],at)
cut('A2',0,17.61,[-15.3,15.5,-5.48,26.91],at)
cut('A3',1,-11.98,[13.05,15.38,20.52,26.68],at)
cut('A4',0,-15.715,[5.8,4.7,15.4,27.5],at)
for x in [-27,27]:
 for z in [16.52,-14.88]:
  name='C'+('N' if z>0 else 'S')+('E' if x>0 else 'W')
  cut(name,1,z,[x-5.45,20.14,x+4.7,31.48],core)
cut('C0',1,16.52,[21.7,-1.1,31.6,55.82],core)
cut('C1',2,26.83,[21.56,12.37,31.99,19.66],core)
cut('C2',2,36.74,[-32.1,-19.7,-21.48,-12.55],core)
cut('P1',0,11.88,[-37,13.3,-25.3,26.2],portal)
cut('P2',2,19.69,[9.55,-36.73,14.55,-31.49],portal)
cut('P3',2,15.35,[9.55,-36.73,14.55,-31.49],portal)
cut('P4',0,11.1375,[-28.36,14.66,-26.24,16.56],portal)
cut('P5',0,5.1975,[-28.36,10.08,-24.9,11.94],portal)
cut('P6',2,19.69,[-14.55,-36.73,-9.55,-31.49],portal)
cut('S1',1,3.9,[24.08,5.40,29.47,22.82],[27,44,45,46,47,48])
cut('S2',0,14.25,[-14.65,-.45,14.2,6.86],[27,28,33,49,50,51,52,53,54,55,56])
cut('N1',0,.11,[31.3,-.6,46.06,9.71],[26,27,43,74,75,76,77,78,79,80,81,82,83,84])
cut('N2',1,41.41,[19.8,-.45,23.58,7.7],[26,27,74,75,77])
cut('R1',0,5.65,[-52.18,-.68,-35.49,7.15],[13,14,16,17,23,24,25,26])
cut('R2',0,-9.20,[-52.24,-.28,-50.66,.75],[13,14,16,17,23,24,25,26,68])
cut('G1',0,12.944,[-34.05,5.46,-25.95,13.29],portal)
cut('G2',0,1.10,[32.52,6.59,32.94,8.18],[74,75,79,80,81])
cut('D1',0,-19.58,[-10.8,25.28,-10.14,26.10],[86,87,88,89,90])
cut('D2',0,12,[-25.1,10.61,-22.54,11.57],[27,28,60,64,71,72])
cut('E1',2,32.1,[41.75,3.35,42.92,6.97],[6,7,104,105,106,107])
if not all(row['layers'] for row in cuts.values()):print('empty',[name for name,row in cuts.items() if not row['layers']])
(R/(tag+'-sections.json.gz')).write_bytes(gzip.compress(json.dumps(cuts,separators=(',',':')).encode(),mtime=0))
print(tag,len(cuts),'model sections')

