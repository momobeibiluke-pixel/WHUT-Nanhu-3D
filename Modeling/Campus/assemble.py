"""Build a self-contained Blender campus from the main scene export.

blender -b --factory-startup -P Modeling/Campus/assemble.py -- Build/campus.bin
Input stores visible static meshes in world metres, already Y/Z swapped by CampusExport.
Keep the native library and Boxue sources separate for procedural edits.
"""
from pathlib import Path
import bpy, math, struct, sys, re
import numpy as np
from mathutils import Vector

src = Path(sys.argv[sys.argv.index('--') + 1])
out = Path('Build/Campus/Nanhu.blend').resolve()
out.parent.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = '南湖校区 · V1.0'
scene.unit_settings.system = 'METRIC'
groups = {}
materials = {}

def collection(label, parent):
    key = (parent.name, label)
    if key not in groups:
        group = bpy.data.collections.new(label)
        parent.children.link(group)
        groups[key] = group
    return groups[key]

def classify(path):
    parts = path.split('/')
    key = next((p for p in parts if p.startswith('NH-')), None)
    if key:
        section = '01 重点建筑' if key.startswith(('NH-R20963987 ', 'NH-W240370956 ')) else '02 校园建筑'
        return section, key
    layer = parts[0]
    if layer == 'Site V8':
        layer = 'Forest' if 'Forest' in parts[1] else 'Sports'
    label = {'Green':'绿地','Forest':'林木','Plazas':'广场','Paths':'步道','Roads':'道路',
             'Water':'水体','Sports':'运动场','Boundary':'校界','DEM':'高程参考','Podium':'基座'}
    return ('04 地理参考' if layer in ('Boundary','DEM') else '03 景观与场地'), label.get(layer,layer)

def text(f):
    return f.read(int.from_bytes(f.read(4),'little')).decode('utf8')

with src.open('rb') as f:
    while f.tell() < src.stat().st_size:
        path, mesh_name, mat_name = text(f), text(f), text(f)
        r,g,b,a,n,m = struct.unpack('<4fii',f.read(24))
        assert n>0 and m>0 and m%3==0
        xyz = np.fromfile(f,'<f4',3*n).reshape(-1,3)
        triangles = np.fromfile(f,'<i4',m).reshape(-1,3)
        assert len(triangles)*3==m and triangles.min()>=0 and triangles.max()<n
        mesh = bpy.data.meshes.new(mesh_name)
        mesh.vertices.add(n)
        mesh.vertices.foreach_set('co',xyz.ravel())
        mesh.loops.add(m)
        mesh.loops.foreach_set('vertex_index',triangles.ravel())
        mesh.polygons.add(m//3)
        mesh.polygons.foreach_set('loop_start',np.arange(0,m,3,dtype=np.int32))
        mesh.update(calc_edges=True)
        key = (mat_name,r,g,b,a)
        if key not in materials:
            mat = bpy.data.materials.new(mat_name)
            mat.diffuse_color = (*[max(v,0)**2.2 for v in (r,g,b)],1) if a>.55 else (.145,.245,.32,1)
            materials[key] = mat
        mesh.materials.append(materials[key])
        if path.endswith('/Boxue Plaza marker'):
            # CampusExport writes the first material. Recover the other two by submesh.
            asset = Path(__file__).resolve().parents[2]/'Assets/PlazaMarker.asset'
            counts = [int(v)//3 for v in re.findall(r'    indexCount: (\d+)', asset.read_text('utf8'))]
            assert len(counts)==3 and sum(counts)==len(mesh.polygons)
            for label, rgb in [('Footing',(.757,.769,.757)), ('Raised brass',(.737,.580,.373))]:
                mat = bpy.data.materials.new(label)
                mat.diffuse_color = (*[v**2.2 for v in rgb],1)
                mesh.materials.append(mat)
            mesh.polygons.foreach_set('material_index',np.repeat(np.arange(3,dtype=np.int32),counts))
        obj = bpy.data.objects.new(path.split('/')[-1],mesh)
        obj['Unity path'] = path
        obj['Unity mesh'] = mesh_name
        section, group = classify(path)
        container = collection(group,collection(section,scene.collection))
        container.objects.link(obj)
        if path.startswith("DEM/"):
            obj.hide_render = True
            obj.hide_viewport = True

bpy.context.view_layer.update()
points=np.array([tuple(v) for obj in scene.objects if not obj.hide_render for v in obj.bound_box])
center=Vector((points.min(axis=0)+points.max(axis=0))*.5)
size=max(np.ptp(points,axis=0))
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.clip_end=8000
            space.overlay.show_overlays=False
            space.shading.color_type='MATERIAL'
            space.shading.show_cavity=True
            view=space.region_3d
            view.view_perspective='ORTHO'
            view.view_distance=size*1.02
            view.view_location=center
            view.view_rotation=Vector((.25,1,-1.38)).to_track_quat('-Z','Y')
print('CAMPUS',len(scene.objects),sum(len(o.data.polygons) for o in scene.objects),len(groups),center,size)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
