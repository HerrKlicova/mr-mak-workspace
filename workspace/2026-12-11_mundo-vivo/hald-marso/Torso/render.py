import bpy,os
from pathlib import Path
from mathutils import Vector
dst=Path(os.environ['REVIEW'])/'Torso';dst.mkdir(exist_ok=True)
o=bpy.data.objects['Hald_Torso_New']
assert len(o.data.polygons)==5460 and len(o.data.uv_layers)==1
mat=o.active_material
nodes=[n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and n.outputs[0].is_linked]
assert len(nodes)==5
for node in nodes:
 im=node.image
 print('MAP',node.name,list(im.size),bool(im.packed_file),im.colorspace_settings.name)
 assert im.packed_file and list(im.size)==[4096,4096]
 im.filepath_raw='//Maps/'+node.name+'.png';im.packed_files[0].filepath=im.filepath_raw
center=sum((o.matrix_world@Vector(v) for v in o.bound_box),Vector())/8
s=bpy.context.scene
s.world=bpy.data.worlds.new('Studio');s.world.color=(.28,.30,.34)
bpy.ops.object.camera_add();cam=s.camera=bpy.context.object
cam.data.type='ORTHO';cam.data.ortho_scale=1.04
for offset,power in [((-3,-4,4),460),((3,-2,2),210),((2,2,3),340)]:
 bpy.ops.object.light_add(type='AREA',location=center+Vector(offset))
 l=bpy.context.object;l.data.energy=power;l.data.size=3
 l.rotation_euler=(center-l.location).to_track_quat('-Z','Y').to_euler();l.hide_set(True)
s.render.engine='CYCLES';s.cycles.samples=6;s.render.resolution_x=1100;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';cam.hide_set(True)
bpy.ops.object.select_all(action='DESELECT')
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  a=area.spaces.active;a.overlay.show_overlays=False;a.shading.type='MATERIAL';a.region_3d.view_distance=1.6;a.region_3d.view_location=center;a.region_3d.view_rotation=Vector((0,1,0)).to_track_quat('-Z','Y')
for side,y in [('Front',-4),('Back',4)]:
 cam.location=center+Vector((.85,y,.86))
 cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(dst/(side+'.png'))
 if y<0:bpy.ops.wm.save_as_mainfile(filepath=str(dst/'Hald_Torso_New.blend'))
 bpy.ops.render.render(write_still=True)
print('COMPLETE')
