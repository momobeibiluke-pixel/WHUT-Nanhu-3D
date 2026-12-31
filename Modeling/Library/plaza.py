"""Blender background build. North plaza sign, estimated dimensions in metres."""
from pathlib import Path
import bpy, struct
from math import pi

root = Path(__file__).resolve().parents[2]
out = root / 'Build/Plaza'
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
parts = [[], [], []]
for name, rgb in [('Granite', (.025,.042,.055)), ('Base', (.25,.26,.27)), ('Brass', (.72,.49,.21))]:
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb,1)

def collect(obj, slot):
    obj.data.materials.append(bpy.data.materials[['Granite','Base','Brass'][slot]])
    bpy.context.view_layer.update()
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    mesh.calc_loop_triangles()
    for tri in mesh.loop_triangles:
        for i in reversed(tri.vertices):
            x,y,z = obj.matrix_world @ mesh.vertices[i].co
            parts[slot].append((x,z,y))
    evaluated.to_mesh_clear()

def block(name, width, depth, level, height, bevel, slot):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,level+height/2))
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = (width, depth, height)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    mod = obj.modifiers.new("Edge", "BEVEL")
    mod.width, mod.segments = bevel, 3
    collect(obj, slot)

block("Footing", 7.85, 1.62, -.54, .66, .028, 1)
block("Plinth", 7.48, 1.32, .12, .19, .017, 0)
block("Panel", 7.05, .90, .31, 1.27, .016, 0)
block("Coping", 7.14, .96, 1.58, .085, .012, 0)
font = bpy.data.fonts.load('C:/Windows/Fonts/simkai.ttf')
# Seen from the north, screen right is -X. Seat the back of the relief in the slab.
for i,ch in enumerate('博学广场'):
    curve = bpy.data.curves.new(ch,'FONT')
    curve.body,curve.font,curve.size = ch,font,.99
    curve.align_x,curve.align_y = 'CENTER','CENTER'
    curve.extrude,curve.resolution_u = .018,5
    obj = bpy.data.objects.new(ch, curve)
    bpy.context.collection.objects.link(obj)
    obj.rotation_euler = (pi/2,0,pi)
    obj.location = ((1.5-i)*.99,.467,.93)
    collect(obj, 2)
with (out/'marker.bin').open('wb') as f:
    for points in parts:
        f.write(struct.pack('<i',len(points)))
        for pt in points:
            f.write(struct.pack('<3f',*pt))
print('Plaza faces', [len(p)//3 for p in parts])
bpy.ops.wm.save_as_mainfile(filepath=str(out/'marker.blend'))
