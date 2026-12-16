import bpy
from pathlib import Path
p=Path(__file__).parent
sc=bpy.context.scene
tool=bpy.data.objects['Martillo']
for t,z in [(1,-.60),(96,-.60),(122,0),(274,0)]:
 tool.delta_location.z=z;tool.keyframe_insert('delta_location',frame=t)
sc.frame_set(190)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Hand-V6.blend'))
sc.frame_end=121
import bpy,sys,math
from pathlib import Path
from mathutils import Vector as V,Quaternion as Q,Matrix
p=Path(__file__).parent
sc=bpy.context.scene
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.get_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU';sc.render.use_persistent_data=True
cam=sc.camera
if '--fixed' in sys.argv:
 cam.animation_data_clear();cam.data.animation_data_clear()
 c=V((-.895,-.006,1.386));z=V((-.75,-.53,-1)).normalized();x=V((0,0,1)).cross(z).normalized()
 cam.rotation_quaternion=Matrix((x,z.cross(x),z)).transposed().to_quaternion()
 cam.location=c+.72*z;cam.data.ortho_scale=.291
 sc.render.resolution_x=800;sc.render.resolution_y=630;sc.cycles.samples=10
 sc.render.filepath=str(p/'frames'/'fixed_');sc.frame_end=202
else:sc.render.filepath=str(p/'frames'/'clean_')
bpy.ops.render.render(animation=True)

