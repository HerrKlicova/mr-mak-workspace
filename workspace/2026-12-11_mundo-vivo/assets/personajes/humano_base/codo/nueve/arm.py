import bpy,sys,math,bmesh,numpy as np
from pathlib import Path
from mathutils import Matrix as M,Vector as V,Quaternion as Q
from math import radians as rad
p=Path(__file__).parent;sc=bpy.context.scene;ob=bpy.data.objects
rig=ob['Humano'];r=rig.pose.bones;o=ob['Humano_XR_Right'];cam=sc.camera;tool=ob['Martillo']
sc.frame_set(1)
def show(obj):
 obj.hide_viewport=False;obj.hide_render=False;obj.hide_set(False)
show(rig);show(o);show(ob['Humano_Head']);show(ob['Humano_Torso'])
for n in ('Humano_Thigh_L','Humano_Thigh_R'):show(ob[n])
# Mirror the relaxed XR geometry for the support side, with a fixed local finger pose.
left=o.copy();left.data=o.data.copy();sc.collection.objects.link(left);left.animation_data_clear()
for m in list(left.modifiers)[1:]:left.modifiers.remove(m)
bpy.context.view_layer.update()
ev=left.evaluated_get(bpy.context.evaluated_depsgraph_get());xyz=[v.co.copy() for v in ev.data.vertices]
for v in left.data.vertices:
 if v.co.x<-.815:
  v.co=xyz[v.index]
  for g in v.groups:g.weight=0
  left.vertex_groups['Hand_R'].add([v.index],1,'REPLACE')
 v.co.x*=-1
print('GROUPS',[g.name for g in left.vertex_groups]);print('LEFT',[(v.index,v.co[:],[(left.vertex_groups[g.group].name,g.weight) for g in v.groups if g.weight>.01]) for v in left.data.vertices if .83<v.co.x<.85][:3])
for g in left.vertex_groups:
 if g.name.endswith('_R'):g.name='swap'+g.name[:-2]+'_L'
for g in list(left.vertex_groups):
 if g.name.startswith('swap'):
  n=g.name[4:]
  if n in left.vertex_groups:left.vertex_groups[n].name='Unused_'+n
  g.name=n
 if g.name=='Finger folds':g.name='Fixed left'
bpy.ops.object.select_all(action='DESELECT')
for x in [o,left,ob['Humano_Torso'],ob['Humano_Thigh_L'],ob['Humano_Thigh_R']]:x.select_set(True)
bpy.context.view_layer.objects.active=o;bpy.ops.object.join()
cloth=o.data.materials[0].copy();cloth.name='Shorts';cloth.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.044,.076,.124,1)
o.data.materials.append(cloth)
trunk=o.data.materials[0].copy();trunk.name="Waist";o.data.materials.append(trunk)
bm=bmesh.new();bm.from_mesh(o.data)
bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if abs(v.co.x)<.49],dist=.00003)
bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
for face in bm.faces:
 face.smooth=True
 if face.calc_center_median().z<1.15:face.material_index=len(o.data.materials)-1
 elif abs(face.calc_center_median().x)<.82:face.material_index=0
bm.to_mesh(o.data);bm.free();o.data.update()
vg=o.vertex_groups.new(name="Arm transitions")
for v in o.data.vertices:
 x=abs(v.co.x)
 if v.co.z>1.24:
  vg.add([v.index],max(math.exp(-((x-.568)/.061)**2),.72*math.exp(-((x-.263)/.065)**2)),"REPLACE")
mod=o.modifiers.new("Arm transitions","SMOOTH");mod.vertex_group=vg.name;mod.factor=.38;mod.iterations=3;o.modifiers.move(len(o.modifiers)-1,len(o.modifiers)-2)
nt=trunk.node_tree
geo=nt.nodes.new("ShaderNodeNewGeometry");zpos=nt.nodes.new("ShaderNodeSeparateXYZ");nt.links.new(geo.outputs["Position"],zpos.inputs[0])
ramp=nt.nodes.new("ShaderNodeValToRGB");rr=ramp.color_ramp;rr.interpolation="CONSTANT"
rr.elements[0].color=(.039,.061,.092,1);rr.elements[1].position=.9;rr.elements[1].color=(.51,.274,.149,1)
rr.elements.new(.874).color=(.066,.093,.132,1)
remap=nt.nodes.new("ShaderNodeMath");remap.operation="MULTIPLY";remap.inputs[1].default_value=.86;nt.links.new(zpos.outputs[2],remap.inputs[0]);nt.links.new(remap.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],nt.nodes.get("Principled BSDF").inputs["Base Color"])
print('MATERIALS',[m.name for m in o.data.materials])
print('IMAGES',[(i.name,i.size[:]) for i in bpy.data.images][:8])
for x in sc.objects:
 if x.type=='LIGHT':x.hide_render=True
def light(pos,power,size,rgb):
 bpy.ops.object.light_add(type='AREA',location=pos);x=bpy.context.object;x.data.energy=power;x.data.shape='DISK';x.data.size=size;x.data.color=rgb
 x.rotation_euler=(V((-.21,-.15,1.28))-x.location).to_track_quat('-Z','Y').to_euler()
light((-1.5,-1.7,2.4),97,1.58,(1,.86,.75));light((1.1,-.8,1.6),59,1.5,(.85,.88,1));light((-.45,.85,2.2),122,1.1,(.74,.84,1));light((-1,-.5,.4),22,1,(1,.74,.6))
sc.frame_set(190);anchor=r['Hand_R'].matrix.inverted()@tool.matrix_world
tool.animation_data_clear();cam.animation_data_clear();cam.data.animation_data_clear()
sc.frame_end=390
def rot(k,t):return M.Rotation(rad(t),4,k)
def orient(b,A,f):
 q=b.bone.matrix_local.to_quaternion();h=q.inverted()@A.to_quaternion()@q
 if h.dot(b.rotation_quaternion)<0:h.negate()
 b.rotation_mode='QUATERNION';b.rotation_quaternion=h;b.location=(0,0,0);b.keyframe_insert('rotation_quaternion',frame=f,group=b.name)
def key(f):
 frames=[(1,0,12,0,0,0),(17,0,13,0,0,0),(48,7,69,2,-3,14),(74,10,89,6,-6,25),(112,20,46,3,-4,-12),(146,15,62,1,0,0),(192,15,62,1,0,0),(213,18,71,4,0,0),(245,33,102,8,-6,5),(256,34,104,9,-7,4),(273,32,49,6,6,0),(285,32,48,6,6,0),(315,35,102,9,-7,5),(331,31,49,6,6,0),(347,29,53,5,4,0),(383,4,25,0,-1,0),(390,4,25,0,-1,0)]
 for a,b in zip(frames,frames[1:]):
  if a[0]<=f<=b[0]:
   t=(f-a[0])/(b[0]-a[0]);t=t*t*(3-2*t)
   return [i+(j-i)*t for i,j in zip(a[1:],b[1:])]
def animate(f):
 sc.frame_set(f);sh,el,cl,wr,roll=key(f)
 orient(r["Head"],rot("X",5+10*math.sin(math.pi*f/390))@rot("Z",-14*math.sin(math.pi*f/390)),f)
 for side in ['R','L']:
  k=1 if side=='R' else -1
  if k<0:sh,el,cl,wr,roll=3,8+4*math.sin(f*.032),0,1,-7
  orient(r['Shoulder_'+side],rot('Z',k*cl)@rot('Y',k*cl*.33),f)
  orient(r['UpperArm_'+side],rot('Z',-k*2)@rot('X',-sh)@rot('Y',-k*82),f)
  orient(r['LowerArm_'+side],rot('Z',k*el)@rot('X',k*roll),f)
  orient(r['Hand_'+side],rot('Z',k*wr),f)
 bpy.context.view_layer.update()
 a=r['Hand_R'].matrix@anchor
 t=max(0,min(1,(f-109)/41));t=1-t*t*(3-2*t)
 a.translation+=r['Hand_R'].matrix.to_quaternion()@r['Hand_R'].bone.matrix_local.to_quaternion().inverted()@V((-.56,0,-1.05))*t
 tool.matrix_world=a
 for prop in ['location','rotation_quaternion']:tool.keyframe_insert(prop,frame=f)
 tool.hide_render=f<109;tool.keyframe_insert('hide_render',frame=f)
 u=max(0,min(1,(f-68)/190));u=u*u*(3-2*u)
 v=max(0,min(1,(f-314)/76));v=v*v*(3-2*v)
 az=rad(30+47*u-36*v)
 z=V((-math.sin(az),-math.cos(az),.145+.11*math.sin(math.pi*u))).normalized();y=V((0,0,1));x=y.cross(z).normalized();y=z.cross(x)
 c=V((-.085,-.16-.105*u+.13*v,1.222+.07*u-.065*v));cam.location=c+2.7*z;cam.rotation_quaternion=M((x,y,z)).transposed().to_quaternion()
 cam.data.ortho_scale=1.79-.19*u+.19*v
 for prop in ['location','rotation_quaternion']:cam.keyframe_insert(prop,frame=f)
 cam.data.keyframe_insert('ortho_scale',frame=f)
sc.render.resolution_x=1280;sc.render.resolution_y=900;sc.render.resolution_percentage=100
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
sc.cycles.device='GPU';sc.render.use_persistent_data=True;sc.cycles.samples=6
if '--all' in sys.argv:
 for f in range(1,391):animate(f)
 sc.frame_set(190);bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(p/'Arm-35.blend'))
else:
 sc.render.resolution_percentage=40
 for f in [1,54,112,150,190,250,280,390]:
  animate(f);bpy.context.view_layer.update();print('POS',f,r['LowerArm_R'].head,r['Hand_R'].head,tool.matrix_world.translation);sc.render.filepath=str(p/f'arm{f}.png');bpy.ops.render.render(write_still=True)



