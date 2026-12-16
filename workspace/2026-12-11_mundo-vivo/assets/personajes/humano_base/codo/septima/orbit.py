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

rig=bpy.data.objects['Humano'];arm=rig.pose.bones
sc.render.resolution_x=352;sc.render.resolution_y=320;sc.cycles.samples=4
import math
for f in [1,70,126,190]:
 sc.frame_set(f)
 for j in range(1,4):
  b=arm[f'Thumb_{j}_R']
  print('AXIS',f,b.name,tuple(round(x*1000) for x in b.head),tuple(round(x*1000) for x in b.tail),tuple(round(math.degrees(x),1) for x in b.matrix_basis.to_euler()))
 for i in range(8):
  a=i*math.pi/4
  pos=(math.cos(a),-.84,math.sin(a))
  angle(pos,(-.877,-.036,1.37),.163)
  sc.render.filepath=str(p/f'v7-{f}-{i}.png');bpy.ops.render.render(write_still=True)

