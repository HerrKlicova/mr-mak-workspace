import bpy as b, os,sys,mathutils as m,math
s=b.context.scene
rig=next(o for o in s.objects if o.type=='ARMATURE')
old=set(s.objects)
clip=sys.argv[-1]
b.ops.import_scene.fbx(filepath=os.path.expanduser('~/.codex/worktrees/t010/mundo-vivo/Assets/unity-ready/soldado_hald/Animaciones/A_Humano_'+clip+'.fbx'))
src=next(o for o in set(s.objects)-old if o.type=='ARMATURE')
print('ACTION',src.animation_data.action.name,src.animation_data.action.frame_range)
for o in set(s.objects)-old:o.hide_render=True
rig.animation_data_create()
rig.animation_data.action=src.animation_data.action
rig.animation_data.action_slot=src.animation_data.action_slot
s.frame_set(5)
for ob in [rig,src]:
 print(ob.name,ob.data.pose_position,list(ob.pose.bones.keys())[:14])
 for f in (5,20):
  s.frame_set(f)
  for k in ('UpperArm_L','Hand_L','Foot_L'):
   if k in ob.pose.bones: print(k,ob.matrix_world@ob.pose.bones[k].head)
