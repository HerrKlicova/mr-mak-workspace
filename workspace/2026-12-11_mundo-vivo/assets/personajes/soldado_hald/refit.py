import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
def ramp(x):
 t=max(0,min(1,x));return t*t*(3-2*t)
for v in parts['Piernas'].data.vertices:
 x,y,z=v.co
 a=ramp((.495-z)/.105)
 v.co.z+=.091*ramp((z-.95)/.14)
 v.co.x=x+(math.copysign(.165,x)-x)*a*.23
 v.co.y=y*(1-.30*a)+.008*a-.016*ramp((z-.79)/.2)
for v in parts['Tabardo'].data.vertices:
 x,y,z=v.co
 a=ramp((z-.93)/.19)
 v.co.x=x*(.875+.16*a)
 v.co.y=y*((.68 if y<0 else .79)+(.33 if y<0 else .055)*a)
 v.co.z+=.072*a
for v in parts['Cinturon'].data.vertices:
 x,y,z=v.co
 v.co.y=y*(.89 if y<0 else .81)
 v.co.x*=.956
 v.co.z-=.018
def metal(n,c,m):
 b=bpy.data.materials.new(n);b.use_nodes=True
 p=b.node_tree.nodes.get('Principled BSDF')
 p.inputs[0].default_value=(*c,1);p.inputs['Metallic'].default_value=m
 return b
leather=metal('Umber leather',(.052,.026,.015),0)
brass=metal('Antique buckle',(.29,.145,.05),.78)
def block(name,pos,size,mat,r):
 bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
 o=bpy.context.object;o.name=name;o.dimensions=size
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(mat)
 b=o.modifiers.new('Edges','BEVEL');b.width=r;b.segments=3
 return o
bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=1,depth=.145,location=(0,0,1.116))
o=bpy.context.object;o.name='Waist lining';o.scale=(.161,.105,1);o.data.materials.append(leather)
bpy.ops.object.empty_add(type='PLAIN_AXES',location=(.283,-.169,1.073))
root=bpy.context.object;root.name='Lantern pivot';root.empty_display_size=.035
for o in list(s.objects):
 if o.name in ['Hald_Frame','Wick','Wax','Socket','Flame','Glass']:
  o.parent=root;o.location=(0,0,-.238);o.scale=(1,1,1)
root.scale=(1.44,)*3
strap=block('Hanger',(.243,-.154,1.098),(.109,.03,.032),leather,.007)
strap.rotation_euler.y=.55;strap.rotation_euler.z=-.34
block('Clasp',(.28,-.169,1.074),(.015,.039,.037),brass,.004)
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,location=(.23,-.168,1.107))
pin=bpy.context.object;pin.name='Rivet';pin.scale=(.008,.004,.008);pin.data.materials.append(brass)
bpy.ops.object.light_add(type='AREA',location=(2,3,2.4))
lamp=bpy.context.object;lamp.data.energy=310;lamp.data.size=3
lamp.rotation_euler=(Vector((0,0,1))-lamp.location).to_track_quat('-Z','Y').to_euler()
s.cycles.samples=4
s.render.resolution_x=720;s.render.resolution_y=720
def view(n,loc,z,size):
 o=s.camera;o.location=loc;o.rotation_euler=(Vector((0,0,z))-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.ortho_scale=size;s.render.filepath=os.path.abspath(n+'.png')
 bpy.ops.render.render(write_still=True)
view('fit_side',(5,-.4,1.15),.95,.8)
view('fit_rear',(2,5,1.25),1.05,.83)
view('fit_boot',(-4,3,.6),.39,.68)
view('fit_armor',(2,-5,1.3),.94,1.15)
view('Hald_v2',(0,-6,.925),.925,2.1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_v2.blend'))
