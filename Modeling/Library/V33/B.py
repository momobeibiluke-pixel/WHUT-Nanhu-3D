import csv
# World-space solids, preserving the existing Unity anchors.
def globalM(i):
 return mesh(i).translate(tuple(O[i].location))
def local(i,u,r):
 replace(i,u.translate(tuple(-v for v in O[i].location)),r)
# The glass was already punched. Only the transom and the 8 mm lining clash.
with (R/'clashes.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['beam','assembly','before overlap m3','after overlap m3'])
 for j in [63,64,71]:
  u=mesh(j);v=u
  for i in [251,252]:
   t=globalM(i);vol=(u^t).volume()
   if vol>1e-7:
    x,y,z,X,Y,Z=bounds(i)
    v=v-block(x-.003,-27,z-.002,X+.003,-26.45,Z+.002)
   w.writerow([i,j,round(vol,7),round((v^t).volume(),7)])
   assert (v^t).volume()<1.e-7
  if j!=63:replace(j,v)
# Inspect shared end planes before reducing the edge radius on exposed butt joints.
with (R/'joints.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['post','return','gap mm','normal top return','normal bottom post','old radius mm','new radius mm'])
 for i in range(201,218):
  j=i+80
  n=lambda k:max(p.normal.z for p in O[k].data.polygons)
  g=bounds(i)[2]-bounds(j)[5]
  assert abs(g)<.0001
  w.writerow([i,j,round(g*1000,3),n(j),min(p.normal.z for p in O[i].data.polygons),round(O[i].modifiers[0].width*1000,2),1.6])
  for k in [i,j]:
   O[k].modifiers.clear();edge(k,.0016,1);changed.add(k)
# Preserve the front row centreline. Adjust only the two extreme lower returns.
inset=.27
lip=.20
for side,i,j,k in [(-1,261,281,221),(1,276,297,233)]:
 x,y,z,X,Y,Z=bounds(i)
 local(i,block(x,y+inset,z,X,Y,Z),.004)
 # Bottom seat in front of the return. No change to the upper post height.
 u=globalM(j)
 u=u+mirror(11.508,12.252,-35.18-lip,-35.14,19.26,19.865,side)
 # Short rear shoulders as read behind the outer pendant in 010.
 u=u+mirror(12.246,12.54,-33.67,-33.13,19.39,20.11,side)
 local(j,u,.0016)
 v=globalM(k)+mirror(12.245,12.56,-33.64,-33.105,15.12,15.82,side)
 local(k,v,.003)
# Move the relief, edge and backing plate together; keep the unmodified relief outline.
for i in (67,113,114):
 for p in O[i].data.vertices:
  x,y,z=p.co
  if abs(x)>10.71 and y< -35.06 and 15<z<16:p.co.y+=inset
  if abs(x)>11.5 and 19.16<z<19.30:p.co.y-=lip
  if i==67 and 19.265<z<19.27:p.co.z=19.26
  if i==67 and 14.255<z<14.26:p.co.z=14.25
 O[i].data.update();changed.add(i)
assert all(sum(abs(q[2]-z)<.001 for q in B[67])==16 for z in [20.18,15.1])
# Camera intrinsics and manual picks in the original 1700 x 1211 image.
f=605.5/math.tan(math.radians(61.38/2))
with (R/'controls.csv').open('w',encoding='utf-8-sig',newline='') as file:
 w=csv.writer(file);w.writerow(['side','landmark','photo u','photo v','before u','before v','after u','after v','before err px','after err px'])
 for side in [-1,1]:
  for tag,x,y,z,dy,a,b in [('上首印',11.1375,-36.502,20.552,0,(119,249),(1538,245)),('底印',11.88,-34.808,19.21,-lip,(130,394),(1531,389)),('下首印',11.1375,-35.232,15.472,inset,(192,608),(1460,607)),('白墙内缘与横楣',12.922,-26.8,11.4,0,(267,915),(1393,915))]:
   xy=np.array(a if side<0 else b)
   def pt(Y):return np.array([829+side*x*f/(52.5+Y),1054-(z-7.88)*f/(52.5+Y)])
   u=pt(y);v=pt(y+dy)
   w.writerow([side,tag,*xy,*u.round(1),*v.round(1),round(np.linalg.norm(u-xy),1),round(np.linalg.norm(v-xy),1)])

