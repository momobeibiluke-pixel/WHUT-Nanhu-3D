"""Section-independent headroom and bearing checks on the actual Blender triangles, in m."""
import sys,csv,gzip,json
from pathlib import Path
exec(Path('Modeling/Library/V34/build.py').read_text().split('stage=sys.argv')[0])
from mathutils.bvhtree import BVHTree
from math import cos,sin,pi
stage=sys.argv[-1];original=stage=="before"
R=root/"Reviews/2026-12-30/Library-V35A"
H=[0,6,11.4,16.2,21,25.8,30.6,35.4,40.2,45,49.8]
dg=bpy.context.evaluated_depsgraph_get()
pts=[];tri=[];ids=[]
for i,o in sorted(O.items()):
 if i in [19,20,97,98,115,116]:continue
 # Include every mesh whose plan bounds meet the routes. Include non-colliding lights & frames.
 if not any(abs((o.matrix_world@Vector(p)).x)<36 for p in o.bound_box) and min((o.matrix_world@Vector(p)).x for p in o.bound_box)>34:continue
 me=o.evaluated_get(dg).data
 n=len(pts);me.calc_loop_triangles()
 pts.extend(o.matrix_world@p.co for p in me.vertices)
 tri.extend(tuple(n+k for k in f.vertices) for f in me.loop_triangles)
 ids.extend([i]*len(me.loop_triangles))
bvh=BVHTree.FromPolygons(pts,tri,all_triangles=True)
del pts,tri
up=Vector((0,0,1))
def check(x,y,h):
 p=Vector((x,y,h+.002))
 v,n,f,d=bvh.ray_cast(p,-up,1)
 below=ids[f] if f!=None else -1
 miss=abs(h-v.z) if v else 10
 v,n,f,d=bvh.ray_cast(p,up,62)
 above=ids[f] if f!=None else -1
 head=round(v.z-h,5) if v else 62
 # If first hit faces upwards the starting point is inside a solid.
 if n and n.z>.001:head=0
 return (below,round(miss,6),above,head)
results={};probes=[]
out=gzip.open(R/(stage+'-steps.csv.gz'),'wt',encoding='utf-8',newline='')
wr=csv.writer(out);wr.writerow('stair level part step X Z treadY supportID seatError_m overheadID net_m'.split())
def sample(key,k,part,j,x,y,h):
 below,miss,above,clear=check(x,y,h)
 probes.append((key,k,part,j,x,y,h,below,miss,above,clear))
 wr.writerow([key,k+1,part,j,round(x,5),round(y,5),round(h,5),below,miss,above,clear])
 r=results.setdefault((key,k+1,part),[0,0,0,100,None,None,None,None,0])
 r[0]+=1
 r[1]+=miss>.003
 r[2]+=clear<2.2
 r[-1]=max(r[-1],j)
 if clear<r[3]:r[3:8]=[clear,above,x,y,h]
for sx in [-1,1]:
 for sz in [-1,1]:
  key='Core'+('S' if sz<0 else 'N')+('W' if sx<0 else 'E')
  for k in range(10):
   a,b=H[k],H[k+1];mid=(a+b)/2;n=round((mid-a)/.16)
   for s in [-1,1]:
    for j in range(n):
     for edge in [.16,.5,.84]:
      for dx in [-.46,0,.46]:
       u=(j+edge)/n
       sample(key,k,'out' if s<0 else 'back',j+1,sx*27-3.20+4.87*(u if s<0 else 1-u),sz*15.7+s*.82+dx,(a if s<0 else mid)+(j+1)*(mid-a)/n)
   for dx in [1.86,2.36,2.81]:
    for dz in np.linspace(-1.26,1.26,9):sample(key,k,'turn',1,sx*27+dx,sz*15.7+dz,mid)
  for k,h in enumerate(H):
   for dx in [-4.08,-3.90,-3.61]:
    for dz in np.linspace(-1.2,2.6,14):sample(key,k,'door',1,sx*27+dx,sz*(15.7+dz),h)
   for x in np.linspace(sx*27-3.90,sx*27,13):
    for z in (18.04,18.34,18.62):sample(key,k,'corridor',1,x,sz*z,h)
 key='Atrium'+('NW' if sx<0 else 'SE')
 for k in range(1,5 if original else 4):
  a,b=H[k],H[k+1];mid=(a+b)/2;n=round((mid-a)/.16)
  for side in [-1,1]:
   for j in range(n):
    for edge in [.16,.5,.84]:
     for dx in [-.558,0,.558]:
      u=(j+edge)/n
      sample(key,k,'out' if side<0 else 'back',j+1,sx*16.65+side*.935+dx,sx*(-13.5+5.2*(u if side<0 else 1-u)),(a if side<0 else mid)+(j+1)*(mid-a)/n)
  for y in [6.98,7.49,8.14]:
   for dx in np.linspace(-1.42,1.42,9):sample(key,k,'turn',1,sx*16.65+dx,-sx*y,mid)
  for dx in np.linspace(-1.42,1.42,9):
   for y in [13.91,14.24,14.64]:sample(key,k,'floor',1,sx*16.65+dx,-sx*y,b)
 kname='Spiral'+('E' if sx>0 else 'W')
 for k in range(1,4):
  a,b=H[k],H[k+1];n=round((b-a)/.16)
  for j in range(n):
   for edge in [.16,.5,.84]:
    for r in (1.08,1.52,1.67):
     t=.4+(2*pi-.8)*(j+edge)/n
     sample(kname,k,'arc',j+1,sx*26.6+r*cos(t),sx*3.9+r*sin(t),a+(b-a)*(j+1)/n)
  for t in [-.22,0,.22]:
   for r in [1.05,1.55,1.91,2.27]:sample(kname,k,'exit',1,sx*26.6+r*cos(t),sx*3.9+r*sin(t),b)
 key='Reading'+('E' if sx>0 else 'W')
 for k in range(3):
  for j in range(10):
   for x in [13.71,14.25,14.78]:
    for edge in [.16,.5,.84]:sample(key,k,'tier',j+1,sx*x,-13.5+9*k+.3*(j+edge),1.5*k+.15*(j+1))
  for y in np.linspace(-10.35,-5.65,20):
   for x in [13.71,14.25,14.78]:sample(key,k,'landing',1,sx*x,y+9*k,1.5*k+1.5)
  for x in np.linspace(.1,14.26,53):sample(key,k,'bay',1,sx*x,-5.65+9*k,1.5*k+1.5)
out.close()
with (R/(stage+'-levels.csv')).open('w',newline='') as f:
 w=csv.writer(f);w.writerow('stair level segment samples badSeat low minNet_m aboveID X Z Y ordinalMax'.split())
 for key,v in results.items():w.writerow([*key,*[round(n,5) if isinstance(n,float) else n for n in v]])
with (R/(stage+'-priority.csv')).open('w',newline='') as f:
 w=csv.writer(f);w.writerow('X Z Y supportID miss_m aboveID clearance_m note'.split())
 for x,y,h,t in [(15.72,-11.98,21.8 if original else 17.0,'tread'),(15.92,-7.60,23.4 if original else 18.6,'landing'),(17.61,-13.369,25.8 if original else 21,'upper')]+[(x,y,25.16,'core') for x in [25.2,-28.8] for y in [16.52,-14.88]]:
  w.writerow([x,y,h,*check(x,y,h),t])
bad=[r for r in probes if r[-1]<2.2 or r[8]>.003]
print('headroom',stage,len(probes),'flags',len(bad),'min',min(r[-1] for r in probes))
for k,d in list(__import__('collections').Counter((r[0],r[2],r[7],r[9]) for r in bad).items())[:20]:print(k,d)
print('priority',(R/(stage+'-priority.csv')).read_text())

