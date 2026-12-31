"""Before/after pairwise volumetric audit in library coordinates. Rotation-free rigid world transforms."""
from pathlib import Path
exec(Path('Modeling/Library/V34/build.py').read_text().split('stage=sys.argv')[0])
import csv,itertools
dest=Path('Reviews/2026-12-30/Library-V35A')
tag=sys.argv[-1]
geom={}
def rows(name,header):
 f=open(dest/(tag+'-'+name+'.csv'),'w',encoding='utf-8-sig',newline='')
 w=csv.writer(f); w.writerow(header.split());return f,w
fo,wo=rows('objects','id object vertices faces boundaries badOrientation duplicateFaces volume x0 z0 y0 x1 z1 y1 status')
for i,o in sorted(O.items()):
 me=o.data
 me.calc_loop_triangles()
 v=np.array([tuple(o.matrix_world@p.co) for p in me.vertices],dtype=np.float32)
 tri=np.array([tuple(f.vertices) for f in me.loop_triangles],dtype=np.uint32)
 try:m=M(md.Mesh(v,tri))
 except Exception:m=None
 bm=bmesh.new();bm.from_mesh(me)
 stats=[sum(not e.is_manifold for e in bm.edges),sum(not e.is_contiguous for e in bm.edges),len(tri)-len(set(tuple(sorted(t)) for t in tri))]
 bm.free()
 wo.writerow([i,o.name,len(v),len(me.polygons),*stats,round(m.volume(),7) if m else 0,*[round(float(x),5) for x in np.r_[v.min(0),v.max(0)]],str(m.status()) if m else "open"])
 if m and m.status()==md.Error.NoError:geom[i]=m
 else:print('invalid',i,flush=True)
fo.close()
f,w=rows('intersections','a b overlap_m3 x0 z0 y0 x1 z1 y1')
count=0
bounds={i:np.array(m.bounding_box()) for i,m in geom.items()}
for i,j in itertools.combinations(geom,2):
 a,b=bounds[i],bounds[j]
 if np.any(np.minimum(a[3:],b[3:])-np.maximum(a[:3],b[:3])<.00001):continue
 if i in [19,20,97,98,115,116] or j in [19,20,97,98,115,116]:continue
 ab=geom[i]^geom[j];vol=abs(ab.volume())
 if ab.status()!=md.Error.NoError:print('bad intersection',i,j,flush=True)
 if vol<1.e-7:continue
 w.writerow([i,j,round(vol,8),*[round(float(x),5) for x in ab.bounding_box()]])
 count+=1;f.flush()
f.close()
print('objects',len(geom),'clashes',count,flush=True)
