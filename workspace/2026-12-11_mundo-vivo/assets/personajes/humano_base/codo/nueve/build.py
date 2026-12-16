import bpy,math,sys,bmesh,numpy as np
from pathlib import Path
from mathutils import Vector as V,Matrix,Quaternion as Q
from math import radians as rad
p=Path(__file__).parent
src=(p.parent/'sexta/build.py').read_text(encoding='utf-8-sig')
exec(src[src.index("bpy.ops.wm.open_mainfile"):src.index('for key in list')])
o.hide_render=True;o.hide_set(True)
with bpy.data.libraries.load(str(p.parent/'septima/Hand-Reference.blend')) as (s,t):t.objects=['mesh_Hand_Nails_R']
o=t.objects[0];sc.collection.objects.link(o);o.hide_set(False);o.parent=rig;o.matrix_parent_inverse=Matrix.Identity(4)
for m in o.modifiers:
 if m.type=='ARMATURE':m.object=rig
d=np.load(p.parent/'octava/rig.npz');fit=np.load(p/'tight.npz');names=list(d['names']);parents=d['parent']
scale=.97
R=Matrix(((0,-1,0),(0,0,-1),(1,0,0))).to_4x4()
origin=rig.data.bones['Hand_R'].head_local+V((-.026,0,0))
def convert(m):
 a=R@Matrix(m);a.translation=origin+a.translation*scale;return a
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
eb=rig.data.edit_bones
for i,n in enumerate(names):
 b=eb.new(n);b.head=(0,0,0);b.tail=(0,.01,0);b.matrix=convert(d['rest'][i]);b.parent=eb[names[parents[i]]] if i else eb['Hand_R']
 if i not in (0,25) and 'Tip' not in n:b.length=np.linalg.norm(d['rest'][i+1,:3,3]-d['rest'][i,:3,3])*scale
bpy.ops.object.mode_set(mode='OBJECT')
bm=bmesh.new();bm.from_mesh(o.data)
cap={v for v in bm.verts if v.co.y<-.022}
bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v in cap for v in f.verts)],context='FACES')
for v in bm.verts:
 v.co=origin+(R@v.co)*scale
 if v in cap:v.co.x=-.831
bm.to_mesh(o.data);bm.free()
for v in o.data.vertices:
 t=min(1,max(0,(v.co.x+.864)/.028));t=t*t*(3-2*t)
 if not t:continue
 wi=o.vertex_groups["Wrist_R"].index
 for g in v.groups:g.weight*=1-t
 o.vertex_groups[wi].add([v.index],t,"ADD")
for v in fore.data.vertices:
 t=max(0,min(1,(-v.co.x-.65)/.174));v.co.y*=1-.47*t**.68;v.co.z=1.407+(v.co.z-1.407)*(1-.26*t**.68)
 if t>.999:v.co.x=-.815
upper=bpy.data.objects['Humano_Arm_R'];upper.hide_set(False);upper.hide_render=False
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);fore.select_set(True);upper.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.join()
bm=bmesh.new();bm.from_mesh(o.data)
bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if v.co.x>-.82],dist=.00001)
edges=[e for e in bm.edges if e.is_boundary and all(-.832<v.co.x<-.814 for v in e.verts)]
print('EDGE',len(edges))
print('BRIDGE',len(bmesh.ops.bridge_loops(bm,edges=edges)['faces']))
for _ in range(6):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if -.833<v.co.x<-.76],factor=.45,use_axis_x=True,use_axis_y=True,use_axis_z=True)
bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
bm.to_mesh(o.data);bm.free();o.data.update()
o.name='Humano_XR_Right'
o.data.materials.clear()
mat=bpy.data.materials.new('Skin | trial');mat.use_nodes=True;bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(.51,.274,.149,1);bs.inputs['Roughness'].default_value=.56
o.data.materials.append(mat)
for f in o.data.polygons:f.use_smooth=True;f.material_index=0
if o.data.has_custom_normals:bpy.ops.mesh.customdata_custom_splitnormals_clear()
group=o.vertex_groups.new(name="Blend wrist")
for v in o.data.vertices:
 group.add([v.index],max(0,min(1,(v.co.x+.884)*33,(-v.co.x-.67)*12)),"REPLACE")
mod=o.modifiers.new("Soften junction","SMOOTH");mod.vertex_group=group.name;mod.factor=.42;mod.iterations=3
nail=mat.copy();nail.name="Nail plate";nail.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value=(.62,.335,.225,1)
o.data.materials.append(nail)
bm=bmesh.new();bm.from_mesh(o.data)
left=set(bm.verts)
while left:
 v=left.pop();group={v};queue=[v]
 while queue:
  for ed in queue.pop().link_edges:
   for q in ed.verts:
    if q in left:left.remove(q);group.add(q);queue.append(q)
 print("PART",len(group))
 if len(group)<90:
  for v in group:
   for face in v.link_faces:face.material_index=1
bm.to_mesh(o.data);bm.free()
sub=o.modifiers.new('Surface','SUBSURF');sub.levels=1;sub.render_levels=1
fold=o.vertex_groups.new(name="Finger folds")
for v in o.data.vertices:
 if v.co.x<-.905 and v.co.z<1.418 and not any(o.vertex_groups[g.group].name.startswith("Thumb") for g in v.groups):
  fold.add([v.index],max(0,min(1,(-v.co.x-.905)*65,(v.co.x+1.015)*65,(1.421-v.co.z)*85)),"REPLACE")
mod=o.modifiers.new("Fist folds","SMOOTH");mod.vertex_group=fold.name;mod.iterations=12;o.modifiers.move(len(o.modifiers)-1,len(o.modifiers)-2)
for f,value in [(1,0),(26,0),(39,.53),(83,.53),(100,0),(274,0)]:
 mod.factor=value;mod.keyframe_insert("factor",frame=f)
def localmat(mat,i):
 if not i:return Matrix.Identity(4)
 a=parents[i];return Matrix(d['rest'][i]).inverted()@Matrix(d['rest'][a])@Matrix(mat[a]).inverted()@Matrix(mat[i])
for i,n in enumerate(names):
 b=rig.pose.bones[n];b.rotation_mode='QUATERNION'
 op,cl,shaft,gr=[localmat(m,i).to_quaternion() for m in [*d['poses'],fit['mat']]]
 if i==2:
  u=Matrix(fit["mat"][2]).to_quaternion()
  gr=gr@u.inverted()@Q((0,0,1),rad(3.66))@u
 cl=op.slerp(cl,.84 if i<5 else .88)
 if i==1:cl=cl@Q((0,0,1),rad(14))
 if i in [6,11,16,21]:cl=op.slerp(cl,.99)
 if i in [7,12,17,22]:cl=op.slerp(cl,1.0)
 if i==3:cl=cl@Q((1,0,0),rad(-4))
 neutral=op.slerp(cl,.29 if i<10 else .36)
 if i==1:
  u=Matrix(d["rest"][1]).to_quaternion()
  op=u.inverted()@Q((0,0,1),rad(40))@u@op
 relax=neutral
 for f,q in [(1,relax),(33 if i<5 else 16,relax),(54,cl),(71 if i<5 else 79,cl),(113,op),(162 if i<5 else 150,op),(190,gr),(274,gr)]:
  if q.dot(b.rotation_quaternion)<0:q.negate()
  b.rotation_quaternion=q;b.keyframe_insert('rotation_quaternion',frame=f,group=n)
rig.animation_data.action.name='XR • Relax / fist / hammer'
def loc(x,y,z):return V((-float(x)*.001,float(y)*.001,1.407+float(z)*.001))
src=src.replace('rad(12),4','rad(4),4')
exec(src[src.index('# Rotate the forearm'):src.index('for k,c in enumerate(chains):',src.index('# Rotate the forearm'))])
bpy.ops.import_scene.fbx(filepath=str(p.parent/'septima/Martillo.fbx'))
tool=bpy.data.objects['Martillo']
for v in tool.data.vertices:v.co=tool.matrix_world@v.co-V((.002,0,0))
for v in tool.data.vertices:
 if v.co.z<.20 or (abs(v.co.z-.285)<.001 and math.hypot(v.co.x,v.co.y)<.024):
  v.co.x*=17.75/23;v.co.y*=17.75/23
tool.matrix_world=Matrix.Identity(4)
x,y,i,j=fit['x'][:4];axis=(R@V((i,j,1))).normalized()
tool.rotation_mode='QUATERNION';tool.rotation_quaternion=V((0,0,1)).rotation_difference(axis)
center=origin+scale*(R@V((x,y,0)))*.001
for f,z in [(1,-.72),(100,-.72),(150,0),(274,0)]:
 tool.location=center+V((z*.52,0,z));tool.keyframe_insert('location',frame=f)
exec(src[src.index('def material('):src.index('def measure(')])
exec(src[src.index('# Camera arc'):src.index('for args in')])
for args in [(1,(-.63,-1,.45),.31,(933,-5,-19),-14),(55,(-1,-.85,-.56),.251,(916,-2,-22),-10),(86,(-.69,-.61,-1),.253,(916,0,-22),0),(118,(-.69,-.65,-.54),.35,(930,-9,-30),4),(151,(-.83,-.55,-.48),.34,(930,-6,-32),4),(190,(-1,-.76,-.77),.248,(915,-6,-30),0),(214,(-.48,-.58,-1.1),.259,(920,-5,-30),-8),(238,(-.33,-.74,-1),.316,(920,-26,-25),5),(265,(-.38,-.7,-.94),.616,(925,-64,-34),12),(274,(-.38,-.7,-.94),.616,(925,-64,-34),12)]:shot(*args)
for ob in sc.objects:
 if ob.hide_render:ob.hide_set(True)
sc.frame_set(190)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Hand-V8-35.blend'))
sc.render.resolution_percentage=45;sc.cycles.samples=4
for f in [190,175,182,214,240,266]:
 sc.frame_set(f);sc.render.filepath=str(p/f'q{f}.png');bpy.ops.render.render(write_still=True)










