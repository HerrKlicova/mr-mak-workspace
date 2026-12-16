import bpy,os,math
from mathutils import Vector as V
s=bpy.context.scene
s.world=bpy.data.worlds.new("Sky");s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.5,.57,.64,1)
bpy.ops.object.light_add(type='SUN');sun=bpy.context.object;sun.rotation_euler=(-.93,.43,-.35);sun.data.energy=3.4;sun.data.angle=.3
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
s.render.engine='CYCLES';s.cycles.samples=3;s.cycles.use_denoising=True;s.render.resolution_percentage=100;s.render.resolution_x=600;s.render.resolution_y=480;s.render.image_settings.file_format='PNG'
cam.data.ortho_scale=2.14
for f in [1,60,35]:
 s.frame_set(f);cam.location=(0 if f!=35 else 2.5,6,1.525 if f!=35 else 2.75);cam.rotation_euler=(V((0,0,1.525))-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=os.path.abspath('Check%d.png'%f);bpy.ops.render.render(write_still=True)
