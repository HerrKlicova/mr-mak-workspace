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
for i,pos in enumerate([(-.18,-.13,-1),(.26,-.12,-1),(-.39,.1,-1),(.05,-.3,-1)]):
 sc.frame_set(190)
 angle(pos,(-.88,-.012,1.373),.208)
 sc.render.filepath=str(p/f'ref{i}.png');bpy.ops.render.render(write_still=True)
angle((-.22,-.1,-1),(-.84,-.10,1.37),.56)
sc.render.filepath=str(p/'ref4.png');bpy.ops.render.render(write_still=True)
