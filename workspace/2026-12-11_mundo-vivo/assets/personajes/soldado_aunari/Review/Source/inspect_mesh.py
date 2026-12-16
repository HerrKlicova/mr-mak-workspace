import bpy as b, os,glob, mathutils as m
def bounds(o):
 p=[o.matrix_world@m.Vector(c) for c in o.bound_box]
 return [[round(fn(a),4) for a in zip(*p)] for fn in (min,max)]
for f in [os.path.expanduser('~/.codex/worktrees/t010/mundo-vivo/Assets/unity-ready/soldado_hald/SK_Hald_TPose.fbx')]+glob.glob('*.glb'):
 b.ops.wm.read_factory_settings(use_empty=True)
 if f.endswith('fbx'): b.ops.import_scene.fbx(filepath=f)
 else: b.ops.import_scene.gltf(filepath=os.path.abspath(f))
 for o in b.context.scene.objects:
  if o.type=='MESH':print('PART',f[-12:],o.name,len(o.data.polygons),bounds(o),len(o.data.uv_layers))
  if o.type=='ARMATURE':print('BONES',[a.name for a in o.data.bones][:24])
 for im in b.data.images:print('IMG',im.name,im.size[:])
