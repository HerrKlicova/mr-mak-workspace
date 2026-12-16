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
for v in parts['Piernas'].data.vertices:
 t=max(0,min(1,(.445-v.co.z)/.048))
 v.co.y+=t*(.031-v.co.y)*.24
for n in ['Hanger','Rivet','Clasp']:bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
pivot=bpy.data.objects['Lantern pivot']
pivot.location=(-.194,-.163,1.131)
pivot.rotation_euler.y=0
pivot.rotation_euler.x=0
pivot.rotation_euler.z=-.7
pivot.parent=parts['Cinturon']

s.render.resolution_x=720;s.render.resolution_y=720
def view(n,loc,z,size):
 o=s.camera;o.location=loc;o.rotation_euler=(Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.ortho_scale=size;s.render.filepath=os.path.abspath(n+'.png')
 bpy.ops.render.render(write_still=True)

body.shape_key_add(name='Basis')
key=body.shape_key_add(name='Hald under armour')
key.value=1
def lerp(z,rows):
 for a,b in zip(rows,rows[1:]):
  if z<=b[0]:
   t=max(0,(z-a[0])/(b[0]-a[0]))
   return [i+(j-i)*t for i,j in zip(a[1:],b[1:])]
 return rows[-1][1:]
for v in key.data:
 x,y,z=v.co;u=abs(x);sign=1 if x>0 else -1
 if z<.94:
  cx,tx,ty,scale=lerp(z,[(0,.2,.17,-.043,.61),(.16,.19,.165,-.007,.59),(.4,.175,.165, .012,.37),(.55,.153,.151,.014,.43),(.75,.122,.124,.014,.61),(.94,.1,.093,0,.72)])
  v.co=(sign*(tx+(u-cx)*scale),y*scale+ty,z*.975+.022)
 elif u>.245 and 1.24<z<1.53:
  v.co=(x*.935,y*.42-.019,1.394+(z-1.4)*.43)
 else:
  f=lerp(z,[(.94,.76),(1.2,.72),(1.43,.74),(1.55,.8),(1.8,.78)])[0]
  v.co=(x*f,y*f,z)

frame=bpy.data.objects['Hald_Frame']
bpy.context.view_layer.update()
for ob in list(pivot.children):
 for v in ob.data.vertices:
  t=min(1,max(0,(.224-v.co.z)/.057))
  v.co.y-=.051*t
others=[o for o in pivot.children if o!=frame]
world=frame.matrix_world.copy()
frame.parent=parts['Cinturon'];frame.matrix_world=world
for o in others:
 w=o.matrix_world.copy();o.parent=frame;o.matrix_world=w
bpy.data.objects.remove(pivot,do_unlink=True)
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True);bpy.context.view_layer.objects.active=body
view('v3_back',(-2,5,1.15),.95,2.1)
view('v3_side',(-5,-.4,1.1),.94,2.1)
view('v3_belt',(-3,-4,1.35),1,.86)
view('v3_boot',(0,-5,.34),.305,.75)
view('Hald_v3',(0,-6,.925),.925,2.1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_v3.blend'))
