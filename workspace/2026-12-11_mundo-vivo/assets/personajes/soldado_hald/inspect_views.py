import bpy,math,os
s=bpy.context.scene
for o in s.objects:
 if o.type=='MESH':
  o.rotation_mode='XYZ'
  o.rotation_euler.z=math.pi/2 if 'Farol' not in o.name else 0
for o in s.objects:
 if o.type=='MESH':
  o.hide_render=not any(k in o.name for k in ['Brazos','Cuerpo'])
  o.location.x=-.74
  o.location.z=.15 if 'Brazos' in o.name else -.52
  from mathutils import Matrix
  o.rotation_euler=(Matrix.Rotation(math.pi/2,3,'X') @ Matrix.Rotation(-math.pi/2,3,'Z')).to_euler()
  o.location.z=.1 if 'Brazos' in o.name else -.1
s.camera.data.ortho_scale=.55
s.render.resolution_x=800
s.render.resolution_y=650
s.render.filepath=os.path.abspath('hands.png')
bpy.ops.render.render(write_still=True)
