import bpy,os,math,bmesh,importlib
from mathutils import Vector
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
import glob
for old in list(s.objects):
 if old.type=='MESH':bpy.data.objects.remove(old,do_unlink=True)
for path in glob.glob('SK_Hald_*_color.glb'):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(path))
 o=bpy.context.object
 bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
 bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS')
 o.name=path[:-4]
 assert o.data.uv_layers and o.active_material
 print('COLOR',o.name,tuple(round(d,3) for d in o.dimensions),len(o.data.loop_triangles))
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


assert len(pieces)==9
bpy.ops.import_scene.gltf(filepath=os.path.abspath('SK_Hald_Farol_Eugenio.glb'))
for ob in bpy.context.selected_objects:
 if not ob.parent:ob.location+=Vector((.255,-.27,.816))
s.render.engine='CYCLES'
s.cycles.samples=6
s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.camera.rotation_euler=(math.pi/2,0,0)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_Tripo.blend'))
render('tripo-color')
