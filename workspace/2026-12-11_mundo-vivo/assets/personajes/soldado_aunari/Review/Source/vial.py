import bpy as b, os
s=b.context.scene
v=b.data.objects['SM_Aunari_Ambar']
v.parent=None;v.location=(0,0,0);v.rotation_mode='XYZ';v.rotation_euler=(0,0,0)
b.context.view_layer.update()
for o in list(v.children):
 o.select_set(False)
 if o.name.startswith('Incrustacion') or o.name=='Tapon':o.select_set(True)
b.context.view_layer.objects.active=b.data.objects['Anilla']
b.data.objects['Anilla'].select_set(True)
for o in s.objects:
 if o.parent!=v:o.select_set(False)
b.ops.object.join()
b.ops.object.select_all(action='DESELECT')
for o in v.children:o.select_set(True)
v.select_set(True)
b.ops.export_scene.fbx(filepath=os.path.abspath('Game/SM_Aunari_Ambar.fbx'),use_selection=True,add_leaf_bones=False,bake_anim=False,path_mode='STRIP',apply_scale_options='FBX_SCALE_UNITS')
for name in ['Ambar_Color','Bronce_Color']:
 im=b.data.images[name]; im.filepath_raw=os.path.abspath('Game/T_'+name+'.png');im.file_format='PNG';im.save()

