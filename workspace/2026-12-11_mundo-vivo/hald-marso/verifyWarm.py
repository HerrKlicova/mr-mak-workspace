import bpy,os,json
from pathlib import Path
d=Path(os.environ['EX'])
s=bpy.context.scene
parts=[o for o in s.objects if o.name.startswith("SK_Hald_")]
assert len(parts)==9 and len([o for o in s.objects if o.type=='ARMATURE'])==1
expected=json.load(open(d/'model.json'))
for o in parts:
 assert len(o.data.polygons)==expected[o.name][0]
 assert any(mod.type=='ARMATURE' and mod.object for mod in o.modifiers)
 assert len(o.data.materials)==3
 assert o.data.materials[0].name.startswith('Warm') and o.data.materials[2].name.startswith('Marso')
 maps=[n.image for n in o.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE']
 assert len(maps)==5 and all(im.packed_file and list(im.size)==[4096,4096] for im in maps)
 assert all(n.image and n.image.packed_file for n in o.data.materials[1].node_tree.nodes if n.type=='TEX_IMAGE')
for o in s.objects:
 if o.type=='MESH':
  for m in o.data.materials:
   if m and m.node_tree:
    for n in m.node_tree.nodes:
     if n.type=='TEX_IMAGE':assert n.image and n.image.packed_file,(o.name,n.name)
print('VERIFIED',len(parts),'parts',len(bpy.data.images),'images',sum(len(o.data.polygons) for o in parts),'polygons')
