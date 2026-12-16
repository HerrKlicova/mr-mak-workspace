import bpy as b,os
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.fbx(filepath=os.path.expanduser('~/.codex/worktrees/t010/mundo-vivo/Assets/unity-ready/soldado_hald/SK_Hald_TPose.fbx'))
rig=next(o for o in b.context.scene.objects if o.type=='ARMATURE')
for k in rig.data.bones:print(k.name,*[round(x,3) for x in rig.matrix_world@k.head_local])
print(rig.matrix_world)
