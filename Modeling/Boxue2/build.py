import bpy,math,json,struct,collections,os
from math import sin,cos,radians,hypot,atan2
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
bpy.ops.wm.read_factory_settings(use_empty=True)
palette=dict(Ivory='e7e6df',Quartz='c6afa1',Seam='87746c',Soffit='aaa299',Shadow='30383d',Pane='40585f',Alu='a7aba5',Steel='455254',Screen='25252b',Ledge='f4f2ed',Plinth='736968',Roof='b7b9b7',Letters='485652',Entry='40565b')
geo=collections.defaultdict(list)
def face(m,*v):geo[m].append(v)
def solid(m,p,b,t):
 assert b<t
 if sum(x*d-y*c for (x,y),(c,d) in zip(p,p[1:]+p[:1]))<0:p=p[::-1]
 a=[(x,y,b) for x,y in p];u=[(x,y,t) for x,y in p]
 for j in range(len(p)):face(m,a[j-1],a[j],u[j],u[j-1])
 if len(p)==4:face(m,*u);face(m,*a[::-1])
 else:
  for tri in tessellate_polygon([[Vector(v) for v in u]]):
   face(m,*(u[i] for i in tri));face(m,*(a[i] for i in reversed(tri)))
def edge(a,b):
 x,y=a;dx=b[0]-x;dy=b[1]-y;L=hypot(dx,dy);c=dx/L;s=dy/L
 def f(m,l,r,h,k,d,e):
  assert l<r and d<e
  solid(m,[(x+c*i+s*j,y+s*i-c*j) for i,j in [(l,d),(r,d),(r,e),(l,e)]],h,k)
 return L,f
def box(m,l,r,b,t,d,e):solid(m,[(l,d),(r,d),(r,e),(l,e)],b,t)
a=radians(13.5)
p=[(x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)) for x,y in json.load(open('BuildingDatabase.json',encoding='utf8'))[12]['FootprintXZ_m']['coordinates'][0]]
cx=20.64;cy=343.58;R=37.94
def arc(i,d=0):
 a=radians(i*9.89)
 return cx+(R+d)*sin(a),cy+(R+d)*cos(a)
H=23.4;W=19.5
# Body recessed behind the gallery. Preserve the survey jogs of both wings.
inner=[arc(i/4,3.55) for i in range(40,-41,-1)]
p[1]=(p[1][0],338.48);p[36]=(p[36][0],338.65)
inner[0]=arc(9.80,3.55);inner[-1]=arc(-9.80,3.55)
# Split the body at both jambs, including the rear wall.
def cross(a,b,x):
 return (x,a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]))
def half(poly,sign):
 x=cx+sign*5.96
 out=[]
 for a,b in zip(poly[-1:]+poly[:-1],poly):
  if (a[0]<x)!=(b[0]<x):out.append(cross(a,b,x))
  if sign*(b[0]-x)>0:out.append(b)
 return out
for sign in (-1,1):solid('Ivory',half(p[1:37]+inner,sign),0,13.2)
solid('Ivory',p[1:37]+inner,13.2,W)
box('Soffit',cx-6.5,cx+6.5,13.2,13.48,382.4,385.2)
for sign in [-1,1]:
 u=cx+sign*6.46
 box('Quartz',u-.5,u+.5,0,13.3,381.15,385.15)
solid('Roof',p[1:37]+inner,W,W+.09)
def windows(f,l,r,b,t,n,d=0):
 f('Shadow',l,r,b,t,d,d+.045)
 f('Pane',l+.06,r-.06,b+.06,t-.06,d+.045,d+.073)
 for j in range(n+1):
  u=l+.032+(r-l-.064)*j/n
  f('Steel',u-.032,u+.032,b,t,d+.073,d+.13)
 for h in (b,t-.064,b+(t-b)*.69):f('Steel',l,r,h,h+.064,d+.074,d+.14)
for j in range(3,34):
 L,f=edge(p[j+1],p[j])
 f('Ledge',-.035,L+.035,W-.32,W+.23,-.12,.23)
 if j!=18:f('Plinth',0,L,0,.44,0,.08)
 if L<4:continue
 n=round(L/4.5)
 for k in range(5):
  if j==18 and k<4:continue
  for i in range(n):windows(f,i*L/n+.45,(i+1)*L/n-.45,k*W/5+.87,k*W/5+3.29,4)
# Classroom wings, deep continuous reveals and three-storey fins.
for side,l,r,y in [(-1,-53.27,-28.4,340.36),(1,70.02,95.44,340.59)]:
 L,f=edge((l,y),(r,y))
 f('Ivory',0,L,0,W,-.25,.04)
 f('Ledge',0,L,W-.98,W+.23,-.3,1.29)
 for b,t in [(0,.44),(3.55,4.62),(15.33,16.42)]:f('Ivory',0,L,b,t,0,1.24)
 for i in [0,L-2.18]:
  f('Ivory',i,i+2.18,0,W,.04,1.29)
 for k in range(5):
  b,t=[(.44,3.55),(4.62,7.21),(8.26,11.12),(12.02,15.33),(16.42,18.52)][k]
  for i in range(4):
   w=(L-4.36)/4;u=2.18+w*i
   windows(f,u,u+w,b,t,5,.05)
   if k in (0,4):f('Ivory',u-.19,u+.19,b,t,.16,1.14)
 for i in range(14):
  u=2.26+(L-4.52)*i/13
  f('Ledge',u-.345,u+.345,4.62,15.33,.08,1.23)
 for i in range(1,10):
  x=.27 if side<0 else L-2.07
  f('Seam',x,x+1.8,i*1.82,i*1.82+.035,1.29,1.305)
# Granite-clad stair towers, inset slot and high square opening
for s,l,r,y in [(-1,-28.41,-16.67,336.99),(1,57.93,70.04,337.16)]:
 L,f=edge((l,y),(r,y))
 u=L/2
 a,b=(0,L-2.33) if s<0 else (2.33,L)
 f('Quartz',a,b,0,H,-10,-.91)
 f('Quartz',0,L,0,H,-.91,-.72)
 for lo,hi in [(0,u-.95),(u+.95,L)]:f('Quartz',lo,hi,0,H,-.72,.24)
 for lo,hi in [(0,2.1),(14.95,17.55),(19.25,H)]:f('Quartz',u-.95,u+.95,lo,hi,-.72,.24)
 f('Plinth',0,L,0,.48,.24,.29)
 for i in range(1,20):
  z=H*i/20
  for v,w in ([(0,u-.95),(u+.95,L)] if 2.1<z<14.95 or 17.55<z<19.25 else [(0,L)]):f('Seam',v,w,z,z+.018,.24,.25)
 for i in range(1,10):
  v=L*i/10;f('Seam',v,v+.016,0,H,.24,.251)
 for lo,hi in [(2.1,14.95),(17.55,19.25)]:
  f('Shadow',u-.95,u+.95,lo,hi,-.72,-.63)
  if lo<3:
   for z in [4.55,9.05,13.55]:f('Steel',u-.95,u+.95,z,z+.13,-.63,-.31)
  f('Soffit',u-.98,u+.98,lo-.09,lo,-.61,.28)
 for z in [0,6.48,18.52,H-.96]:f('Quartz',0,L,z,z+(.96 if z>22 else .56),-7.22,-.91)
 f('Quartz',0,L,H-.18,H,-10,.24)
font=bpy.data.fonts.load('C:/Windows/Fonts/simkai.ttf')
for x,y in [(-18.5,336.73),(59.94,336.90)]:
 for i,ch in enumerate('博学楼'):
  c=bpy.data.curves.new(ch,'FONT');c.body=ch;c.font=font;c.align_x='CENTER';c.align_y='CENTER';c.size=1.9;c.extrude=.07;c.resolution_u=5
  o=bpy.data.objects.new(ch,c);bpy.context.collection.objects.link(o);o.location=(x,y,20.96-i*1.76);o.rotation_euler.x=math.pi/2
  bpy.context.view_layer.update()
  m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();m.calc_loop_triangles()
  for tri in m.loop_triangles:face('Letters',*(tuple(o.matrix_world@m.vertices[v].co) for v in tri.vertices))
  bpy.data.objects.remove(o,do_unlink=True)
# Concentric floor plates and cap. Each slab shares the end section of the next.
def strip(m,i,j,d,e,b,t):
 for k in range(i*4,j*4):
  solid(m,[arc(k/4,d),arc((k+1)/4,d),arc((k+1)/4,e),arc(k/4,e)],b,t)
strip('Quartz',-10,10,-.19,3.68,H-.95,H)
strip('Soffit',-10,10,3.54,3.81,W,H-.95)
strip('Roof',-10,10,.02,3.72,H,H+.055)
for i in range(-10,10):
 L,f=edge(arc(i),arc(i+1))
 f('Shadow',-.5,L+.5,13.35 if i in (-1,0) else 0,H-.95,-3.75,-3.27)
 for k in range(5):
  if i in (-1,0) and k<3:continue
  b=k*4.5
  windows(f,-.23,L+.23,b+.25,b+4.22,6,-3.27)
  strip('Soffit',i,i+1,.66,3.78,b,b+.23)
  if k and i not in (-1,0):
   strip('Ivory',i,i+1,.58,.9,b-.26,b+1.04)
   for h in [1.09,1.29]:f('Steel',0,L,b+h,b+h+.055,-.74,-.61)
   for j in range(9):
    u=L*j/8;f('Steel',u-.023,u+.023,b+1.04,b+1.34,-.71,-.64)
 if i not in (-1,0):
  for z in [4.52,18.5]:
   f('Ledge',0,L,z-.38,z+.74,-.63,-.43)
   for h in (.84,1.17):f('Alu',0,L,z+h,z+h+.056,-.56,-.47)
   for j in range(10):
    v=L*j/9;f('Steel',v-.023,v+.023,z+.74,z+1.22,-.575,-.49)
  for j in range(18):
   h=7.02+j*.676
   f('Alu',-.04,L+.04,h,h+.135,-.45,-.12)
  for j in [1,2]:
   u=j*L/3;f('Steel',u-.027,u+.027,6.99,18.63,-.42,-.36)
 else:
  if i==-1:
   box('Screen',cx-6.06,cx+6.06,14.08,22.48,380.68,381.32)
   for v in [-6.08,6.08]:box('Steel',cx+v-.062,cx+v+.062,14.05,22.45,380.59,381.33)
  if i==-1:
   box('Quartz',cx-6.29,cx+6.29,13.2,14.1,380.53,382.42)
   box('Steel',cx-6.2,cx+6.2,14.08,14.21,380.49,380.69)
for i in range(-9,10):
 if i==0:continue
 x,y=arc(i);u,v=arc(i+.01)
 _,f=edge((x,y),(u,v));f('Quartz',-.54,.54,.01,H,-1.55,.52)
 f('Plinth',-.555,.555,0,.44,-1.56,.535)
 for j in range(1,20):
  b=j*H/20;f('Seam',-.54,.54,b,b+.018,.52,.535)
# Export the evaluated mesh in the campus coordinate system, preserving surface orientation.
out=open('mesh.bin','wb')
for key,faces in geo.items():
 idx={v:i for i,v in enumerate(dict.fromkeys(v for q in faces for v in q))}
 me=bpy.data.meshes.new(key);me.from_pydata([(x,y,z*1.17) for x,y,z in idx],[],[tuple(idx[v] for v in q) for q in faces]);me.update()
 obj=bpy.data.objects.new(key,me);bpy.context.collection.objects.link(obj)
 mat=bpy.data.materials.new(key);mat.diffuse_color=(*[(v/255)**2.2 for v in bytes.fromhex(palette[key])],1);me.materials.append(mat)
 me.calc_loop_triangles()
 out.write(struct.pack('<16s8si',key.encode(),palette[key].encode(),len(me.loop_triangles)*3))
 out.write(b''.join(struct.pack('<3f',x-cx,z,y-cy) for tri in me.loop_triangles for x,y,z in (me.vertices[i].co for i in reversed(tri.vertices))))
out.close()
for font in list(bpy.data.fonts):
 if font.users==0:bpy.data.fonts.remove(font)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Boxue.blend'),compress=True)
