from pathlib import Path
import bpy,sys
rig=bpy.data.objects['Humano']
out=Path(sys.argv[-1])
rig.animation_data_clear()
for a in list(bpy.data.actions):
 if not (out/(a.name+'.fbx')).exists():bpy.data.actions.remove(a)
assert len(bpy.data.actions)==14
rig.animation_data_create()
rig.animation_data.action=bpy.data.actions['A_Humano_Golpe1']
s=bpy.context.scene
s.frame_start=1;s.frame_end=241
s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
for o in s.objects:
 if o.type in ('ARMATURE','MESH'):o.select_set(True)
 if o.name=='SK_Hald_Piernas_color':continue
 if o.type=='MESH' and o.data.shape_keys:
  bpy.context.view_layer.objects.active=o
  bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
  if o.modifiers.get('Hide covered skin'):bpy.ops.object.modifier_apply(modifier='Hide covered skin')
bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.gltf(filepath=str(out/'A_Humano_M4.glb'),use_selection=True,export_animations=True,export_animation_mode='ACTIONS',export_frame_range=False,export_force_sampling=True,export_anim_slide_to_zero=True)
