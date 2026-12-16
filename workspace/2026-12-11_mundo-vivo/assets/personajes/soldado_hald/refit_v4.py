import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
from math import copysign
def smooth(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def profile(z,rows):
 for a,b in zip(rows,rows[1:]):
  if z<=b[0]:
   t=max(0,(z-a[0])/(b[0]-a[0]))
   return [i+(j-i)*t for i,j in zip(a[1:],b[1:])]
 return rows[-1][1:]
body=parts['Cuerpo']
key=body.data.shape_keys.key_blocks[1]
for v,p in zip(body.data.vertices,key.data):
 x,y,z=v.co
 if z>.72:continue
 a=smooth((z-.085)/.09)*(1-smooth((z-.49)/.23))
 cx,tx,ty=profile(z,[(0,.195,.165,.027),(.2,.193,.165,.03),(.32,.182,.165,.04),(.4,.17,.165,.046),(.49,.165,.155,.04),(.65,.135,.13,.01)])
 p.co=p.co.lerp(Vector((copysign(tx+(abs(x)-cx)*.84,x),(y-.074)*.86+ty,z+.008)),a)
for v in parts['Piernas'].data.vertices:
 x,y,z=v.co
 if z>.515:continue
 cx,cy,w,d=profile(z,[(.35,.165,.04,1.52,1.74),(.4,.165,.039,1.69,1.84),(.43,.162,.044,1.54,1.47),(.46,.158,.046,1.23,1.15),(.49,.155,.05,1.06,1.05),(.515,.155,.05,1,1)])
 v.co.x=copysign(cx+(abs(x)-cx)*w,x)
 v.co.y=(y-cy)*d+cy+.007*smooth((.5-z)/.08)
for v in parts['Botas'].data.vertices:
 x,y,z=v.co
 w,d,dy=profile(z,[(0,.96,1,0),(.09,.95,1,0),(.15,.98,1.02,0),(.2,1.13,1.33,-.007),(.24,1.26,1.45,-.005),(.28,1.29,1.49,.001),(.32,1.2,1.41,.006),(.35,1.31,1.57,.009),(.397,1.34,1.59,.01)])
 v.co.x=copysign(.165+(abs(x)-.165)*w,x)
 v.co.y=(y-.038)*d+.038+dy
 v.co.z=z-.014*smooth((y+.12)/.15)*smooth(z/.055)*(1-smooth((z-.09)/.105))
s.render.resolution_x=s.render.resolution_y=560
def view(n,loc,z,size):
 o=s.camera;o.location=loc;o.rotation_euler=(Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.ortho_scale=size;s.render.filepath=os.path.abspath(n+'.png')
 bpy.ops.render.render(write_still=True)

for v,p in zip(body.data.vertices,key.data):
 x,y,z=v.co
 if z>1.55:
  a=smooth((z-1.55)/.065)
  f=smooth((z-1.62)/.035)*(1-smooth((z-1.68)/.05))*smooth((-y-.025)/.035)
  p.co=p.co.lerp(Vector((x*(.89+.31*f),y*(.83+.18*f)-.023,z+.035-.029*smooth((z-1.69)/.11))),a)
  if z>1.61:
   p.co.x=max(-.085,min(.085,p.co.x))
   p.co.y=max(-.106+.038*smooth((abs(p.co.x)-.045)/.038),p.co.y)
g=body.vertex_groups.new(name='Covered by trousers')
g.add([v.index for v in body.data.vertices if .29<v.co.z<.63],1,'REPLACE')
mod=body.modifiers.new('Hide covered skin','MASK');mod.vertex_group=g.name;mod.invert_vertex_group=True
bpy.ops.object.light_add(type='AREA',location=(0,-1.7,1.67))
fill=bpy.context.object;fill.name='Portrait fill';fill.data.energy=19;fill.data.size=.6;fill.rotation_euler.x=math.pi/2
view('eyes',(0,-4,1.71),1.71,.32)
view('helmet_side',(-4,-2,1.71),1.71,.36)
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True);bpy.context.view_layer.objects.active=body
view('leg_side',(-6,0,.33),.33,.75)
view('leg_back',(1,6,.34),.34,.75)
view('leg_front',(0,-6,.34),.34,.75)
view('Hald_v4',(0,-6,.925),.925,2.1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_v4.blend'))
