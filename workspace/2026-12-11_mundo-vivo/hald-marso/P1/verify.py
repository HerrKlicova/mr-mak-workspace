import bpy
parts=[o for o in bpy.context.scene.objects if o.name.startswith('SK_Hald_')]
assert len(parts)==9
for o in parts:
 assert any(m.type=='ARMATURE' and m.object for m in o.modifiers)
 assert len(o.data.uv_layers)==1
 images=[n.image for n in o.active_material.node_tree.nodes if n.type=='TEX_IMAGE']
 assert len(images)==3 and all(i.packed_file and list(i.size)==[2048,2048] for i in images)
 print(o.name,len(o.data.polygons),o.data.uv_layers.active.name)
print('HALD OK',sum(len(o.data.polygons) for o in parts))
from pathlib import Path
import os
for o in parts:
 for n in o.active_material.node_tree.nodes:
  if n.type=='TEX_IMAGE':
   i=n.image
   assert i.packed_file.data==(Path(os.environ['LOOK'])/'Prueba'/'Acabado'/Path(i.filepath).name).read_bytes()
print('27 PACKED MAPS IDENTICAL')
