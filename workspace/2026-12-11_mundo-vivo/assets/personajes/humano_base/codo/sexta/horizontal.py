import bpy
from mathutils import Vector as V,Matrix
from pathlib import Path
p=Path(__file__).parent
sc=bpy.context.scene
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.get_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU';sc.render.use_persistent_data=True
cam=sc.camera
cam.animation_data_clear();cam.data.animation_data_clear()
def angle(pos,target,scale):
 c=V(target);z=V(pos).normalized();x=V((0,1,0));y=z.cross(x).normalized();x=y.cross(z).normalized()
 cam.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()
 cam.location=c+.72*z;cam.data.ortho_scale=scale
sc.render.resolution_x=720;sc.render.resolution_y=480
angle((-.23,-.26,-1),(-.882,-.012,1.377),.249)
sc.render.resolution_x=960;sc.render.resolution_y=720;sc.cycles.samples=10
sc.render.filepath=str(p/'frames'/'ref_');sc.frame_end=202
bpy.ops.render.render(animation=True)
angle((-.23,-.26,-1),(-.848,-.087,1.374),.57)
sc.frame_set(190);sc.render.filepath=str(p/'Horizontal.png');bpy.ops.render.render(write_still=True)
