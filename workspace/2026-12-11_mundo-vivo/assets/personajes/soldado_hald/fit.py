import bpy,math,os
from mathutils import Vector
s=bpy.context.scene
s.unit_settings.system='METRIC'
s.render.fps=30
bpy.context.preferences.filepaths.save_version=0
# Width, depth, height, center X/Y/Z, temporary material
fit={
'Cuerpo':(1.98,.33,1.8,0,0,.9,'skin'),
'Cabeza':(.255,.285,.28,0,-.01,1.715,'iron'),
'Bufanda':(.41,.36,.19,0,-.02,1.555,'red'),
'Torso':(.88,.405,.48,0,0,1.355,'iron'),
'Brazos':(1.99,.19,.19,0,0,1.405,'dark'),
'Cinturon':(.54,.44,.34,0,-.01,1.065,'brown'),
'Tabardo':(.64,.54,.715,0,-.028,.77,'red'),
'Piernas':(.495,.345,.74,0,0,.72,'dark'),
'Botas':(.57,.32,.397,0,-.045,.1985,'brown'),
'Farol':(.102,.09,.258,.255,-.27,.945,'gold')}
colors=dict(skin=(.47,.26,.16),iron=(.26,.24,.21),red=(.42,.045,.02),brown=(.14,.065,.028),dark=(.075,.064,.055),gold=(.65,.31,.05))
pieces={}
for o in list(s.objects):
 if o.type!='MESH':continue
 k=o.name.split('_')[2]
 pieces[k]=o
 w,d,h,x,y,z,c=fit[k]
 o.rotation_mode='XYZ'
 o.rotation_euler.z=-math.pi/2 if k!='Farol' else 0
 if k=='Tabardo':o.rotation_euler.z+=math.pi
 o.dimensions=(d,w,h) if k!='Farol' else (w,d,h)
 o.location=(x,y,z)
 bpy.ops.object.select_all(action='DESELECT')
 o.select_set(True)
 bpy.context.view_layer.objects.active=o
 bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
 mat=bpy.data.materials.new(k)
 mat.diffuse_color=(*colors[c],1)
 o.data.materials.append(mat)
 mat.use_nodes=True
 mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*colors[c],1)
 if k=='Cuerpo':
  o.hide_render=True
  o.hide_set(True)
 if k=='Torso':
  for v in o.data.vertices:
   v.co.y*=1-.27*max(0,min(1,(1.31-v.co.z)/.1))
 if k=='Tabardo':
  for v in o.data.vertices:
   if v.co.y<0:v.co.y-=.088*min(1,-v.co.y/.09)*max(0,min(1,(v.co.z-.65)/.25)*min(1,max(0,(1.13-v.co.z)/.15)))
 if k=='Brazos':
  for v in o.data.vertices:
   v.co.x=math.copysign(.22+.78*(abs(v.co.x)-.06)/.935,v.co.x)
s.camera.data.ortho_scale=2.18
s.camera.location=(0,-6,.925)
s.render.resolution_x=720
s.render.resolution_y=680
for a in s.objects:
 if a.type=='LIGHT':a.data.energy=650
def render(name):
 s.render.filepath=os.path.abspath(name+'.png')
 bpy.ops.render.render(write_still=True)


from mathutils import Matrix
def smooth(x):
 x=min(1,max(0,x))
 return x*x*(3-2*x)
for k in ['Brazos','Torso','Piernas','Botas','Tabardo','Cuerpo']:
 o=pieces[k]
 o.shape_key_add(name='Basis')
 key=o.shape_key_add(name='Fit test')
 for v in key.data:
  p=v.co
  side=1 if p.x>0 else -1
  if p.z>1.22 and k in ('Brazos','Torso','Cuerpo'):
   elbow=Vector((side*.565,0,1.405))
   shoulder=Vector((side*.225,0,1.435))
   w=smooth((abs(p.x)-.17)/.17)
   p[:]=elbow+Matrix.Rotation(-side*1.1*smooth((abs(p.x)-.5)/.13),3,'Z')@(p-elbow)
   p[:]=shoulder+Matrix.Rotation(side*.78*w,3,'Y')@(p-shoulder)
  elif k in ('Piernas','Botas','Tabardo','Cuerpo') and p.z<1.04:
   hip=Vector((.12,0,.94))
   w=smooth((1.04-p.z)/.23)*smooth((p.x+.035)/.09)
   if k=='Tabardo':w*=smooth((.05-p.y)/.18)*smooth((p.x+.2)/.3)
   p[:]=hip+Matrix.Rotation(-.55*w,3,'X')@(p-hip)
 for frame,val in [(1,0),(20,1),(40,0)]:
  key.value=val
  key.keyframe_insert('value',frame=frame)
s.frame_end=40
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_Fit.blend'))
render('fit')
s.frame_set(20)
s.camera.location=(3,-5,1.8)
s.camera.rotation_euler=(Vector((0,0,.92))-s.camera.location).to_track_quat('-Z','Y').to_euler()
render('bend')
