import bpy,os,math,bmesh,importlib
from mathutils import Vector
from pathlib import Path
import json,shutil,tempfile
s=bpy.context.scene
rig=bpy.data.objects['Humano']
out=Path('../../unity-ready/soldado_hald').resolve();out.mkdir(exist_ok=True,parents=True)
meshes=[o for o in s.objects if o.type=='MESH']
def stats():
 dg=bpy.context.evaluated_depsgraph_get()
 def bounds(o):
  pts=[o.matrix_world@v.co for v in o.data.vertices]
  return [round(f(k),5) for k in zip(*pts) for f in (min,max)]
 return {o.name:bounds(o.evaluated_get(dg)) for o in meshes}
for f in [1,16,31,46,61]:
 s.frame_set(f);print(f,stats()['SK_Hald_Brazos_color'])
s.frame_set(1)
rig.animation_data_clear()
for pb in rig.pose.bones:pb.matrix_basis.identity()
bpy.context.view_layer.update()
for o in meshes:
 if o.data.shape_keys:
  bpy.context.view_layer.update()
  bpy.context.view_layer.objects.active=o
  bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
  bpy.ops.object.modifier_apply(modifier='Hide covered skin')
  o.vertex_groups.remove(o.vertex_groups['Covered by trousers'])
 for node in o.active_material.node_tree.nodes:
  if node.type!='TEX_IMAGE' or not node.image:continue
  im=node.image
  if not node.outputs[0].is_linked:continue
  suffix='Albedo' if 'color' in o.name else im.name.split('.')[0]
  filename='T_Hald_'+(o.name.split('_')[2] if 'color' in o.name else 'Farol')+'_'+suffix
  im.file_format='PNG';im.filepath_raw=str(out/(filename+'.png'));im.save()
  if im.packed_file:im.unpack(method='USE_ORIGINAL')
  im.filepath=str(out/(filename+'.png'))
bpy.ops.object.select_all(action='DESELECT')
for o in meshes+[rig]:o.select_set(True)
bpy.context.view_layer.objects.active=rig
file=out/'SK_Hald_TPose.fbx'
bpy.ops.export_scene.fbx(filepath=str(file),use_selection=True,object_types={'ARMATURE','MESH'},use_mesh_modifiers=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,add_leaf_bones=False,path_mode='RELATIVE')
names=set(rig.data.bones.keys())
before=stats()
print('before',before['SK_Hald_Cuerpo_color'])
tmp=Path(tempfile.mkdtemp())/'test'
shutil.copytree(out,tmp)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(tmp/file.name),use_anim=False)
s=bpy.context.scene
rig=next(o for o in s.objects if o.type=='ARMATURE')
meshes=[o for o in s.objects if o.type=='MESH']
print('bones',len(rig.data.bones),names-set(rig.data.bones.keys()),'meshes',len(meshes))
after=stats()
print('after',after['SK_Hald_Cuerpo_color'])
print('missing',[(im.name,im.filepath) for im in bpy.data.images if im.source=='FILE' and not im.has_data and not Path(bpy.path.abspath(im.filepath)).exists()])
res={}
for o in meshes:
 bad=sum(abs(sum(g.weight for g in v.groups)-1)>.0001 or len(v.groups)>4 for v in o.data.vertices)
 assert any(m.type=='ARMATURE' and m.object==rig for m in o.modifiers)
 res[o.name]=[len(o.data.loop_triangles),bad,max(abs(a-b) for a,b in zip(before[o.name],after[o.name]))]
print(res);print([i.filepath for i in bpy.data.images if i.source=='FILE'][:2])
Path('fbx_check.json').write_text(json.dumps(res,indent=2))
