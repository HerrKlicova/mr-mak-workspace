# [Codex] Aunari amber pendant. Units in mm in profile tables, metres in Blender.
import bpy,math,sys
from math import sin,cos,pi,exp,atan2
from pathlib import Path
from mathutils import Vector
D=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.fps=24;s.frame_start=1;s.frame_end=96
s.world=bpy.data.worlds.new("Studio")
s.world.color=(.18,.19,.23)
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True
s.render.resolution_x=768;s.render.resolution_y=960;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
root=bpy.data.objects.new('SM_Aunari_Ambar',None)
s.collection.objects.link(root);root.empty_display_size=.01
def mat(name,col,metal,rough,alpha=1,glow=0):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*col,alpha)
 p=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',(*col,1)),('Roughness',rough),('Metallic',metal),('Alpha',alpha),('Emission Color',(*col,1)),('Emission Strength',glow)]:p.inputs[k].default_value=v
 return m
bronze=mat('Bronce',(.45,.185,.041),.88,.32)
gold=mat('Bordes',(.63,.371,.12),.83,.23)
dark=mat('Patina',(.061,.019,.005),.74,.4)
glass=mat('Cristal',(.9,.76,.53),.08,.085,.20)
liquid=mat('Ambar',(.92,.165,.003),.58,.22,1,.36)
foam=mat('Superficie',(1,.54,.04),.2,.15,1,.32)
back=mat('Azul',(.008,.022,.044),0,.87)
p=glass.node_tree.nodes.get('Principled BSDF')
p.inputs['Metallic'].default_value=.84
p.inputs['IOR'].default_value=1.48
p.inputs['Coat Weight'].default_value=1
p.inputs['Coat Roughness'].default_value=.06
nt=glass.node_tree
layer=nt.nodes.new('ShaderNodeLayerWeight')
ramp=nt.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].color=(.028,.028,.028,1)
ramp.color_ramp.elements[1].color=(.33,.33,.33,1)
nt.links.new(layer.outputs['Facing'],ramp.inputs[0]);nt.links.new(ramp.outputs[0],p.inputs['Alpha'])
def object_mesh(name,verts,faces,material):
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
 ob=bpy.data.objects.new(name,mesh);s.collection.objects.link(ob);ob.parent=root;mesh.materials.append(material)
 for f in mesh.polygons:f.use_smooth=True
 return ob
N=24
def lathe(name,rows,material,n=N,depth=1):
 verts=[(.001*r*cos(j*2*pi/n),.001*r*depth*sin(j*2*pi/n),.001*z) for z,r in rows for j in range(n)]
 faces=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]
 faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
 ob=object_mesh(name,verts,faces,material)
 for f in list(ob.data.polygons)[-2:]:f.use_smooth=False
 return ob
outer=[(-89,3),(-88,7),(-85,12),(-81,16),(-76,18.7),(-70,20),(-64,19.5),(-58,17.8),(-52,15),(-46,11.8),(-40,9),(-34,7.8),(-25,7.8)]
bottle=lathe('Cristal',outer,glass,depth=.74)
neck=lathe('Tapon',[(-33,8),(-32,9),(-30,9),(-29,8),(-21,8),(-20,10),(-18,10),(-16,8),(-13,6),(-12,4),(-9,3),(-7,3)],bronze,16)
neck.data.materials.append(gold);neck.data.materials.append(dark)
for f in neck.data.polygons:
 if f.index//16 in (1,5,6,8):f.material_index=1
 if f.index//16==3:f.material_index=2
for i in range(12):
 a=i*pi/6
 verts=[(.0083*cos(a+t),.0083*sin(a+t),z*.001) for t,z in [(0,-28.3),(.19,-25),(0,-21.7),(-.19,-25)]]
 object_mesh('Incrustacion',verts,[(0,1,2,3)],gold)
bpy.ops.mesh.primitive_torus_add(major_radius=.0075,minor_radius=.00185,major_segments=20,minor_segments=8,rotation=(pi/2,0,0))
ring=bpy.context.object;ring.name='Anilla';ring.parent=root;ring.data.materials.append(gold)
for f in ring.data.polygons:f.use_smooth=True
# Fluid volume ending in a planar cap, against the inside of the glass.
def radius(z):
 for (a,x),(b,y) in zip(outer,outer[1:]):
  if z<=b:return x+(y-x)*(z-a)/(b-a)-1.15
 return 6.6
def rim(angle):
 pts=[]
 for j in range(N):
  t=j*2*pi/N;z=-54
  for _ in range(12):z=-54+angle*cos(t)*radius(z)
  pts.append((.001*radius(z)*cos(t),.00074*radius(z)*sin(t),.001*z))
 return pts
body=lathe('Liquido',[(z,r-1.15) for z,r in outer[:6]]+[(-65,18),(-60,17),(-54,radius(-54))],liquid,depth=.74)
body.data.materials.append(foam);body.data.polygons[-1].material_index=1
def surface(k):
 points=rim(k)
 for j,(x,y,z) in enumerate(points):
  for m in range(3):
   h=-70+(z*1000+70)*(m+1)/3
   t=j*2*pi/N
   body.data.vertices[(6+m)*N+j].co=(.001*radius(h)*cos(t),.00074*radius(h)*sin(t),.001*h)
 body.data.update()
surface(0)
exec(compile((D/'materials.py').read_text('utf8'),'materials.py','exec'))
bpy.ops.object.select_all(action='DESELECT')
for ob in [root,*root.children]:ob.select_set(True)
bpy.context.view_layer.objects.active=root
print('TRIS',sum(len(o.data.loop_triangles) for o in root.children))
bpy.ops.export_scene.gltf(filepath=str(D/'Ambar.glb'),use_selection=True,export_format='GLB',export_animations=False)
body.shape_key_add(name='Basis')
keys=[]
for l in (-.43,-.30,-.15,.15,.30,.43):
 surface(l);k=body.shape_key_add(name='Nivel%+.2f'%l,from_mix=False)
 for v in body.data.vertices:k.data[v.index].co=v.co
 keys.append((l,k))
surface(0)
# Damped free-surface response to the motion of the suspension ring.
tilt=velocity=0
for frame in range(1,97):
 t=(frame-1)/24
 angle=.335*sin(5.1*t)*min(1,t*3)*exp(-max(0,t-1.35)*2.1)
 root.rotation_euler.y=angle;root.keyframe_insert('rotation_euler',frame=frame)
 for _ in range(8):
  velocity+=(155*(math.tan(angle)-tilt)-7*velocity)/192
  tilt+=velocity/192
 levels=[-.43,-.30,-.15,0,.15,.30,.43]
 for l,k in keys:
  a=levels.index(l);dist=abs(l-tilt)
  gap=abs(levels[min(6,a+1) if tilt>l else max(0,a-1)]-l)
  k.value=max(0,1-dist/gap) if gap else 1
  k.keyframe_insert('value',frame=frame)
s.frame_set(1)
# Use a constant clear-coat approximation for portable glTF glass.
glass.surface_render_method='BLENDED'
sock=glass.node_tree.nodes.get('Principled BSDF').inputs['Alpha']
link=sock.links[0].from_socket
glass.node_tree.links.remove(sock.links[0]);sock.default_value=.17
bpy.ops.export_scene.gltf(filepath=str(D/'Ambar-Motion.glb'),use_selection=True,export_format='GLB',export_animations=True,export_animation_mode='SCENE')
bpy.ops.export_scene.gltf(filepath=str(D/'Ambar.glb'),use_selection=True,export_format='GLB',export_animations=False)
glass.node_tree.links.new(link,sock)
def look(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(.02,-.35,.03))
cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.121;cam.data.clip_start=.001
look(cam,(0,0,-.04))
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,.06,0),rotation=(pi/2,0,0))
bpy.context.object.data.materials.append(back)
for xyz,w,size,color in [((-.085,-.078,.032),.42,.065,(1,.86,.66)),((.057,-.09,-.06),.18,.028,(.78,.88,1)),((.03,.026,-.036),.25,.04,(1,.79,.51))]:
 bpy.ops.object.light_add(type='AREA',location=xyz)
 ob=bpy.context.object;ob.data.energy=w;ob.data.shape='RECTANGLE';ob.data.size=size;ob.data.size_y=.105;ob.data.color=color
 look(ob,(0,0,-.049))
s.frame_set(1);s.render.filepath='//final/f'
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Ambar.blend'))
