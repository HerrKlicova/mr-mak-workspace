import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
body=parts['Cuerpo']
body.hide_set(False);body.hide_render=False
for v in parts['Botas'].data.vertices:
 x,y,z=v.co
 v.co.x=.76*x+math.copysign(.165*.24,x)
 v.co.y=.032+(y-.032)*(.87-.07*min(1,z/.22))
for n in ['Hanger','Rivet','Clasp']:bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
pivot=bpy.data.objects['Lantern pivot']
pivot.location=(-.243,-.034,1.127)
pivot.rotation_euler.y=.185
pivot.rotation_euler.z=1.57
pivot.parent=parts['Cinturon']

s.render.resolution_x=720;s.render.resolution_y=720
def view(n,loc,z,size):
 o=s.camera;o.location=loc;o.rotation_euler=(Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.ortho_scale=size;s.render.filepath=os.path.abspath(n+'.png')
 bpy.ops.render.render(write_still=True)

for a in s.objects:
 if a.type=='MESH':a.hide_render=a!=body
view('base_check',(0,-6,.925),.925,2.1)
for a in s.objects:
 if a.type=='MESH':a.hide_render=False
view('check_full',(0,-6,.925),.925,2.1)

