import bpy,math,sys,json
from mathutils import Vector as V,Matrix
from pathlib import Path
p=Path(__file__).parent
sc=bpy.context.scene
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
sc.cycles.device='GPU';sc.render.use_persistent_data=True;sc.cycles.samples=6
cam=sc.camera
ver='8' if 'V8' in bpy.data.filepath else '6'
def render(n):
 sc.render.filepath=str(p/f'frames/v{ver}_{n:04d}.png');bpy.ops.render.render(write_still=True)
sc.render.resolution_x=800;sc.render.resolution_y=640
if '--all' in sys.argv:
 for f in range(1,275):sc.frame_set(f);render(f)
cam.animation_data_clear();cam.data.animation_data_clear()
for f in ([190] if '--all' in sys.argv else [54,190]):
 sc.frame_set(f)
 for i in range(120 if '--all' in sys.argv else 8):
  a=i*math.tau/(120 if '--all' in sys.argv else 8)
  z=V((-math.cos(a),-.8,-math.sin(a))).normalized()
  x=V((0,1,0));y=z.cross(x).normalized();x=y.cross(z).normalized()
  cam.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()
  cam.location=V((-.918 if ver=='8' else -.884,-.008,1.376))+.7*z;cam.data.ortho_scale=.234 if ver=='8' else .212
  if '--all' in sys.argv:render(275+i)
  else:
   sc.render.resolution_percentage=38;sc.render.filepath=str(p/f'orb{f}_{i}.png');bpy.ops.render.render(write_still=True)
