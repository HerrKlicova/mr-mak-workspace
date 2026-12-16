import bpy as b, os,sys,mathutils as m,math
s=b.context.scene
rig=next(o for o in s.objects if o.type=='ARMATURE')
old=set(s.objects)
clip=sys.argv[-1]
b.ops.import_scene.fbx(filepath=os.path.expanduser('~/.codex/worktrees/t010/mundo-vivo/Assets/unity-ready/soldado_hald/Animaciones/A_Humano_'+clip+'.fbx'))
src=next(o for o in set(s.objects)-old if o.type=='ARMATURE')
print('ACTION',src.animation_data.action.name,src.animation_data.action.frame_range)
for o in set(s.objects)-old:o.hide_render=True
s.frame_set(5)
for k in rig.pose.bones:
 if k.name in src.pose.bones:
  k.matrix=rig.matrix_world.inverted()@src.matrix_world@src.pose.bones[k.name].matrix
  b.context.view_layer.update()
cam=s.camera
for j,a in enumerate((0,.93)):
 d=m.Vector((math.sin(a),-math.cos(a),.075))
 cam.location=m.Vector((0,0,1))+d*5;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=2.2
 s.render.filepath=os.path.abspath(clip+str(j)+'.png')
 b.ops.render.render(write_still=True)

