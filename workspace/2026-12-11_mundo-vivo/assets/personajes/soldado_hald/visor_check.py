import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
body=parts['Cuerpo']
helm=parts['Cabeza']
s.render.resolution_x=s.render.resolution_y=560
def view(n,loc,z,size):
 o=s.camera;o.location=loc;o.rotation_euler=(Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.ortho_scale=size;s.render.filepath=os.path.abspath(n+'.png')
 bpy.ops.render.render(write_still=True)

view('visor',(0,-4,1.71),1.71,.32)
helm.hide_render=True
body.data.shape_keys.key_blocks[1].value=0
view('headraw',(0,-4,1.71),1.71,.32)
for z in range(1680,1755,5):
 print(z,[round(helm.ray_cast((x,-1,z/1000),(0,1,0))[1].y*1000) for x in [.015,.03,.045,.06,.075]])
