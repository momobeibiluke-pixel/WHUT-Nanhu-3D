"""Blender background review. Run from repository root, see PROGRESS.md."""
import bpy,sys,math,struct,json
from pathlib import Path
import numpy as np
from mathutils import Vector
root=Path.cwd()
args=sys.argv[sys.argv.index('--')+1:]
out=root/'Reviews'/args[0]
views={'01-front':(0,4),'02-back':(180,4),'03-west':(-90,5),'04-east':(90,5),'05-oblique':(-32,19),'06-aerial':(38,55)}
def material(name,rgb):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);return m
def render(label,hi=False,campus=False,base=0):
 sc=bpy.context.scene
 folder=out/label;folder.mkdir(exist_ok=True,parents=True)
 points=np.array([tuple(o.matrix_world@Vector(v)) for o in sc.objects if o.type=='MESH' and not o.hide_render for v in o.bound_box])
 low=points.min(0);high=points.max(0);center=(low+high)/2;size=max(high-low)
 print('BOUNDS',label,low,high,flush=True)
 for m in bpy.data.materials:
  if m.name=='Nanhu shared glass':
   m.use_nodes=False;m.diffuse_color=(.165,.267,.334,1)
 if not sc.world:sc.world=bpy.data.worlds.new('Sky')
 sc.world.color=(.46,.54,.63)
 if campus:bpy.ops.mesh.primitive_plane_add(size=size*30,location=(*center[:2],min(low[2],0)-.04))
 if campus:bpy.context.object.data.materials.append(material('Review ground',(.52,.56,.59)))
 camera=bpy.data.cameras.new('Review');cam=bpy.data.objects.new('View',camera);sc.collection.objects.link(cam);sc.camera=cam
 camera.type='ORTHO';camera.clip_end=size*25
 sc.render.resolution_percentage=100;sc.render.resolution_x=3200 if hi else 1920;sc.render.resolution_y=1800 if hi else 1080
 if campus:sc.render.resolution_x=3600;sc.render.resolution_y=3600
 sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.render.image_settings.color_mode='RGB'
 sc.view_settings.view_transform='Standard'
 sc.render.engine='BLENDER_WORKBENCH'
 sh=sc.display.shading;sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='WORLD';sh.show_shadows=campus;sh.show_specular_highlight=False;sh.background_type='WORLD'
 sc.view_settings.exposure=.28;sc.display.render_aa='16';sc.display.matcap_ssao_distance=min(1.2,size*.02)
 for slug,(angle,elev) in (views.items() if not campus else [('01-campus',(-24,57)),('02-plan',(0,90))]):
  path=folder/(slug+'.jpg')
  if path.exists() and "--resume" in args:continue
  a=math.radians(angle+base);p=math.radians(elev)
  ray=Vector((math.sin(a)*math.cos(p),-math.cos(a)*math.cos(p),math.sin(p)))
  rot=(-ray).to_track_quat('-Z','Y') if elev!=90 else Vector((0,0,-1)).to_track_quat('-Z','Y')
  if elev==90:rot.identity()
  axes=np.array(rot.to_matrix())
  loc=points@axes
  scale=np.ptp(loc,axis=0);mid=axes@((loc.min(0)+loc.max(0))/2)
  cam.location=Vector(mid)+ray*size*2;cam.rotation_euler=rot.to_euler()
  camera.ortho_scale=max(scale[0],scale[1]*sc.render.resolution_x/sc.render.resolution_y)*1.125
  sc.display.light_direction=(.45,.53,-.72)
  sc.render.filepath=str(path);bpy.ops.render.render(write_still=True)
if args[1] in ('main','both'):
 for label,path in [('Library','Modeling/Library/V27/NanhuLibrary.blend'),('Boxue','Modeling/Boxue2/Boxue.blend')]:
  bpy.ops.wm.open_mainfile(filepath=str(root/path),load_ui=False)
  render(label,True)
if args[1] in ('campus','both'):
 import collections
 groups=collections.defaultdict(list)
 with open(args[2],'rb') as f:
  while (x:=f.read(4)):
   key=f.read(int.from_bytes(x,'little')).decode()
   *c,n=struct.unpack('<4fi',f.read(20));v=np.fromfile(f,'<f4',3*n).reshape(-1,3)
   if n and not (key=="Site" and np.ptp(v[:,0])>1500 and np.ptp(v[:,2])>30):groups[key].append((v,c))
 def scene(keys):
  bpy.ops.wm.read_factory_settings(use_empty=True)
  for key in keys:
   for v,c in groups[key]:
    mesh=bpy.data.meshes.new(key)
    mesh.vertices.add(len(v));mesh.vertices.foreach_set('co',v.ravel())
    mesh.loops.add(len(v));mesh.loops.foreach_set('vertex_index',np.arange(len(v),dtype=np.int32))
    mesh.polygons.add(len(v)//3);mesh.polygons.foreach_set('loop_start',np.arange(0,len(v),3,dtype=np.int32))
    mesh.update(calc_edges=True)
    obj=bpy.data.objects.new(key,mesh);bpy.context.collection.objects.link(obj)
    rgb=[k**2.2 for k in c[:3]] if c[3]>.55 else [.145,.245,.32]
    mesh.materials.append(material('Surface',rgb))
  bpy.context.view_layer.update()
 records=[]
 for key,parts in groups.items():
  if key=='Site':continue
  code=key.split()[0];folder={'NH-R20963987':'Library','NH-W240370956':'Boxue'}.get(code,code)
  h=float(np.ptp(np.concatenate([v[:,2] for v,c in parts])))
  records.append([key,folder if h>.5 else None,round(h,2)])
 (out/'buildings.json').write_text(json.dumps(records,ensure_ascii=False,indent=1),encoding='utf8')
 scene(groups);render('Campus',True,True)
 for key,label,h in records:
  if label and label.startswith('NH-'):
   scene([key]);render(label,base=129.55 if label=='NH-GATE-XC' else -13.5)

