"""Export the built Kitbah floor (Anawin Kitbah Room.blend) for the three.js walk-through.

Run:  blender -b "<3D Room>/Anawin Kitbah Room.blend" -P export_glb.py -- <3D Web folder>
Writes floor.glb (doors open, as in renders 5-11) and scene.json (viewpoints from the render cameras, lamp spots).
Every object gets extras.grp = its Blender collection, so the page can hide ceilings and walls.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:]
OUT = ARGS[0]
DRACO = 'nodraco' not in ARGS          # the claude.ai artifact host cannot fetch the Draco decoder
os.makedirs(OUT, exist_ok=True)
D = bpy.data

# the closed doors are only for renders 1-4; the walk-through shows them open
for c in D.collections:
    if c.name.startswith('Room doors shown closed'):
        for o in list(c.all_objects):
            D.objects.remove(o, do_unlink=True)


def show(lc):
    lc.exclude = False
    lc.hide_viewport = False
    for ch in lc.children:
        show(ch)


show(bpy.context.view_layer.layer_collection)
for c in D.collections:
    c.hide_render = c.hide_viewport = False
    for o in c.objects:
        o['grp'] = c.name
for o in D.objects:
    o.hide_render = o.hide_viewport = False
    o.hide_set(False)


def y_up(v):
    """Blender z-up (x, y, z) to glTF / three.js y-up (x, z, -y)."""
    return [round(v.x, 4), round(v.z, 4), round(-v.y, 4)]


views, lamps = [], []
for o in D.objects:
    if o.type == 'CAMERA':
        fwd = o.matrix_world.to_3x3() @ Vector((0, 0, -1))
        p = o.matrix_world.translation
        views.append({'name': o.name, 'pos': y_up(p), 'target': y_up(p + fwd * 5),
                      'ortho': o.data.type == 'ORTHO', 'fov': round(math.degrees(o.data.angle_y), 2)})
    elif o.type == 'LIGHT':
        L = o.data
        lamps.append({'name': o.name, 'type': L.type, 'pos': y_up(o.matrix_world.translation),
                      'power': round(L.energy, 2), 'color': [round(c, 3) for c in L.color],
                      'reach': round(L.cutoff_distance, 2) if getattr(L, 'use_custom_distance', False) else None})
views.sort(key=lambda v: int(v['name'].split()[0]) if v['name'].split()[0].isdigit() else 99)

# text and curves become meshes (glTF has no text)
bpy.ops.object.select_all(action='DESELECT')
curves = [o for o in D.objects if o.type in ('FONT', 'CURVE')]
for o in curves:
    o.select_set(True)
if curves:
    bpy.context.view_layer.objects.active = curves[0]
    bpy.ops.object.convert(target='MESH')
bpy.ops.object.select_all(action='DESELECT')

for o in [o for o in D.objects if o.type in ('LIGHT', 'CAMERA')]:
    D.objects.remove(o, do_unlink=True)

tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in D.objects if o.type == 'MESH')
glb = os.path.join(OUT, 'floor.glb' if DRACO else 'floor-plain.glb')
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', export_apply=True, export_extras=True,
                          export_cameras=False, export_lights=False, export_yup=True,
                          export_draco_mesh_compression_enable=DRACO, export_draco_mesh_compression_level=7)
with open(os.path.join(OUT, 'scene.json'), 'w', encoding='utf-8') as f:
    json.dump({'views': views, 'lamps': lamps}, f, indent=1)
print(f'EXPORT objects={len(D.objects)} tris={tris} views={len(views)} lamps={len(lamps)} '
      f'glb={os.path.getsize(glb) / 1e6:.1f} MB')
