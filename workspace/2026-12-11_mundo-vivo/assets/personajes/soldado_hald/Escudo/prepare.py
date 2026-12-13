import bpy,os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='original.glb')
o=next(x for x in bpy.context.scene.objects if x.type=='MESH')
mat=o.data.materials[0]
image=next(n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE').image
o.parent=None
o.name=o.data.name='SM_Escudo_Hald'
for v in o.data.vertices:
 v.co=(v.co-Vector((0,.062,.544)))*.75
o.data.update()
mat.name='M_Escudo_Hald'
mat.node_tree.nodes.clear()
tex=mat.node_tree.nodes.new('ShaderNodeTexImage')
tex.image=image
shader=mat.node_tree.nodes.new('ShaderNodeBsdfPrincipled')
output=mat.node_tree.nodes.new('ShaderNodeOutputMaterial')
tex.location=(-500,0);output.location=(400,0)
mat.node_tree.links.new(tex.outputs['Color'],shader.inputs['Base Color'])
mat.node_tree.links.new(shader.outputs[0],output.inputs[0])
bpy.ops.object.select_all(action='DESELECT')
o.select_set(True);bpy.context.view_layer.objects.active=o
image.scale(2048,2048)
image.file_format='PNG'
image.filepath_raw=os.path.abspath('T_Escudo_Hald.png')
image.save()
bpy.ops.export_scene.fbx(filepath=os.path.abspath(o.name+'.fbx'),use_selection=True,object_types={'MESH'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,path_mode='STRIP')
bpy.ops.export_scene.gltf(filepath=os.path.abspath(o.name+'.glb'),use_selection=True,export_animations=False)
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Escudo_Hald.blend'))
