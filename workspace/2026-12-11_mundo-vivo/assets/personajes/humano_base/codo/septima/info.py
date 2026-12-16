import bpy
for o in bpy.context.scene.objects:print('OBJ',o.name,o.dimensions[:],o.location[:])
with bpy.data.libraries.load(str(__import__('pathlib').Path(__file__).parent/'reference/animations_hand_r.blend')) as (src,dst):dst.actions=['Grip Shaft','Grip','Default pose']
a=next(o for o in bpy.context.scene.objects if o.type=='ARMATURE')
for k in dst.actions:
 print('CLIP',k.name,k.frame_range[:],len(k.slots))
for b in a.data.bones:
 if 'Thumb' in b.name or 'Wrist' in b.name or 'Index' in b.name:print('B',b.name,tuple(round(x*1000) for x in a.matrix_world@b.head_local),b.use_deform)
