import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
for o in s.objects:
 if o.type in ('ARMATURE','MESH'):o.select_set(True)
 if o.type=='MESH' and o.data.shape_keys:
  bpy.context.view_layer.objects.active=o
  bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
  bpy.ops.object.modifier_apply(modifier='Hide covered skin')
bpy.context.view_layer.objects.active=bpy.data.objects['Humano']
bpy.ops.export_scene.gltf(filepath=os.path.abspath('Hald_Rig_QA.glb'),use_selection=True,export_animations=True,export_animation_mode='ACTIVE_ACTIONS',export_frame_range=True,export_force_sampling=True)

