import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
def mat(name,c,rough=.4,metal=0,emit=0):
 a=bpy.data.materials.new(name)
 a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',(*c,1)),('Roughness',rough),('Metallic',metal),('Emission Color',(*c,1)),('Emission Strength',emit)]:p.inputs[k].default_value=v
 return a
def lathe(name,rows,a,N=32,cap=True):
 v=[]; f=[]
 for j,row in enumerate(rows):
  r,z,*x=row
  for i in range(N):
   t=i*math.tau/N
   h=z
   if name=='Wax' and j in [3,4,5]: h+=.004*math.sin(3*t)+.002*math.cos(5*t)
   if name=='Wax' and j==2:h-=.028*max(0,math.cos(4*t+.8))**12
   v.append((r*math.cos(t)+(x or [0])[0],r*math.sin(t),h))
   k=i+j*N;b=(i+1)%N+j*N
   if j:f.append((k-N,b-N,b,k))
 if cap:f.extend([tuple(reversed(range(N))),tuple(range(len(v)-N,len(v)))])
 m=bpy.data.meshes.new(name)
 m.from_pydata(v,[],f)
 o=bpy.data.objects.new(name,m)
 s.collection.objects.link(o)
 m.materials.append(a)
 for p in m.polygons:p.use_smooth=len(p.vertices)==4
 return o
bronze=mat('Burnished brass',(.24,.102,.034),.34,.72)
lathe('Socket',[(.091,.173),(.092,.188),(.088,.192),(.051,.193),(.046,.2),(.045,.209),(.042,.212)],bronze)
lathe('Wax',[(.036,.205),(.036,.265),(.039,.301),(.038,.314),(.035,.321),(.03,.319),(.017,.308),(.006,.307)],mat('Beeswax',(.94,.59,.22),.55,0,.19),48)
lathe('Wick',[(.002,.306),(.0016,.33,.002)],mat('Char',(.024,.01,.004)),8)
lathe('Flame',[(.003,.323),(.011,.331),(.013,.342),(.009,.354,.002),(.005,.365,.006),(.0003,.382,.004)],mat('Fire',(1,.23,.016),.4,0,9),16)
g=mat('Glass',(.22,.41,.48),.12)
p=g.node_tree.nodes.get('Principled BSDF')
p.inputs['Alpha'].default_value=.055
g.surface_render_method='BLENDED'
lathe('Glass',[(.093,.186),(.093,.445)],g,48,False)
bpy.ops.object.select_all(action='DESELECT')
for o in s.objects:
 if o.type=='MESH':
  o.select_set(True)
  o.scale*=.258
  o.location*=.258
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
base=os.path.abspath('SK_Hald_Farol_Multiview')
bpy.ops.export_scene.gltf(filepath=base+'.glb',use_selection=True,export_yup=True)
s.render.engine='CYCLES'
s.cycles.samples=6
s.cycles.use_denoising=True
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.075,.09,.13)
def point(o):o.rotation_euler=(Vector((0,0,.08))-o.location).to_track_quat('-Z','Y').to_euler()
for loc,w in [((.23,-.33,.33),5),((-.21,.24,.24),6)]:
 bpy.ops.object.light_add(type='AREA',location=loc)
 o=bpy.context.object;o.data.energy=w;o.data.size=.24;point(o)
bpy.ops.object.light_add(type='POINT',location=(0,0,.089))
o=bpy.context.object;o.data.energy=.17;o.data.color=(1,.34,.06);o.data.shadow_soft_size=.005
bpy.ops.object.camera_add(location=(.28,-.6,.194))
s.camera=o=bpy.context.object
point(o)
o.data.type='ORTHO';o.data.ortho_scale=.17
s.render.resolution_x=480;s.render.resolution_y=640;s.render.resolution_percentage=100
s.render.filepath=base+'.png'
bpy.ops.wm.save_as_mainfile(filepath=base+'.blend')
bpy.ops.render.render(write_still=True)
o.location=(-.36,.63,.21)
o.rotation_euler=(Vector((0,0,.129))-o.location).to_track_quat('-Z','Y').to_euler()
o.data.ortho_scale=.285
s.render.filepath=base+'_back.png'
bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=base+'.glb')
print([(a.name,len(a.data.polygons),round(a.dimensions.z,4),a.active_material.name) for a in s.objects if a.type=='MESH'])
