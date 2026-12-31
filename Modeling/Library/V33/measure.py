import sys,bpy,json,csv
from pathlib import Path
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
sys.path.insert(0,'Modeling/Library/V30')
from audit import objects
stage=sys.argv[-1]
D=Path("Reviews/2026-12-28/Library-V33")/stage
dg=bpy.context.evaluated_depsgraph_get()
M={}
for i,obj in objects.items():
 if i in (19,20,97,98,115,116,114):continue
 o=obj.evaluated_get(dg);m=o.data;m.calc_loop_triangles()
 pts=np.array([o.matrix_world@v.co for v in m.vertices])
 M[i]=pts[np.array([t.vertices[:] for t in m.loop_triangles])]
def cut(t,d,h):
 v=t[:,:,d];f=(v.min(1)<h)&(v.max(1)>h)
 t=t[f];q=t[:,[1,2,0]];a=(t[:,:,d]>h)!=(q[:,:,d]>h)
 t=t[a];q=q[a]
 return (t+(q-t)*((h-t[:,d])/(q[:,d]-t[:,d]))[:,None]).reshape(-1,2,3)
def draw(tag,d,h,bb,ids=None):
 a,b,c,e=bb
 paths=[]
 for i,t in M.items():
  if ids and i not in ids:continue
  edges=cut(t,d,h)
  color='#18596c' if i in (28,102,27,26,77,85,13,94) else '#b14a24' if i in (65,76,67,112,113) or i>=201 else '#1386bb' if i in (63,64,74,75,100,101,3,4,8,9,91,92) else '#7a8891'
  if not len(edges):continue
  v=edges[:,:,[0 if d!=0 else 1,1 if d==2 else 2]]
  v=v[(v[:,:,0].max(1)>a)&(v[:,:,0].min(1)<c)&(v[:,:,1].max(1)>b)&(v[:,:,1].min(1)<e)]
  if not len(v):continue
  line=''.join('M%.3f %.3fL%.3f %.3f'%(x,-y,X,-Y) for ((x,y),(X,Y)) in v)
  paths.append(f'<path stroke="{color}" d="{line}"/>')
 (D/(tag+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{int(1400*(e-b)/(c-a))}" viewBox="{a} {-e} {c-a} {e-b}"><g fill="none" stroke-width="{(c-a)*.00097}">'+''.join(paths)+'</g></svg>')
def spans(i,d,h,axis,mask):
 a=cut(M[i],d,h)
 a=a[mask(a)]
 groups=[]
 for l,r in sorted(zip(a[:,:,axis].min(1),a[:,:,axis].max(1))):
  if not groups or l>groups[-1][1]+.001:groups.append([l,r])
  else:groups[-1][1]=max(groups[-1][1],r)
 return np.round(groups,4)
allpts=lambda a:np.ones(len(a),bool)
if stage=='A':
 draw('plan',2,8.31,(-44,-36,44,36))
 for side in (-1,1):
  f=spans(65,2,8.31,1,lambda a:(a[:,:,0]*side>39).all(1))
  print('AXES',side,len(f),f.mean(1))
  assert len(f)==9 and np.allclose(f.mean(1),[-32.25,-24.75,-17.25,-9.75,-.75,8.25,17.25,24.75,32.25],atol=.001)
 draw('detail',1,2.13,(33,4,43,13))
elif stage=='B':
 draw('plan',2,15.47,(-14,-37,14,-25))
 draw('detail',0,-5.19,(-38,5,-23,16))
 draw('return',0,-11.87,(-37,12,-25,27))
elif stage=='C':
 draw('plan',2,2.11,(-43,-38,43,49))
 draw('detail',0,26.9,(28,-2,49,13))
 draw('center',0,.1,(28,-2,49,13))
elif stage=='D':
 draw('plan',2,27.1,(-37,-28,37,28))
 draw('detail',1,.17,(-43,0,43,61))
 draw('light',0,1.13,(-32,15,32,61))
 with (D/'slots.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['face','Z','outer segments','open intervals X or Y (m)'])
  for face,axis,s,depth in [('S',1,-1,35.7),('N',1,1,35.7),('W',0,-1,41.9),('E',0,1,41.9)]:
   for j in range(10):
    h=round(13.8+4.8*j,2)
    a=cut(M[102],2,h);g=[]
    for u,v in a:
     if max(u[axis]*s,v[axis]*s)<depth:continue
     if u[axis]*s<depth:u=u+(v-u)*(s*depth-u[axis])/(v[axis]-u[axis])
     if v[axis]*s<depth:v=v+(u-v)*(s*depth-v[axis])/(u[axis]-v[axis])
     g.append(sorted([u[1-axis],v[1-axis]]))
    groups=[]
    for l,r in sorted(g):
     if not groups or l>groups[-1][1]+.002:groups.append([l,r])
     else:groups[-1][1]=max(groups[-1][1],r)
    if face in 'SN' and j==9:assert len(groups)==57
    w.writerow([face,h,len(groups),' '.join('%.2f:%.2f'%(u[1],v[0]) for u,v in zip(groups,groups[1:]))])
print('SECTION OK',stage)
