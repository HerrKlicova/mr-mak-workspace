"""Run in Blender 5.2 on the untouched T005/Delivery/Hald_M4_Loops.blend."""
import bpy,sys,json,math
from mathutils import Vector as V, Matrix as M,Quaternion as Q
from pathlib import Path
import numpy as np
base=Path(__file__).parent
out=base/'output';out.mkdir(exist_ok=True)
s=bpy.context.scene;rig=bpy.data.objects['Humano'];P=rig.pose.bones
s.render.fps=30;s.render.fps_base=1
rig.animation_data.action=bpy.data.actions['A_Humano_GuardiaAtras']
s.frame_set(11)
guard={b.name:b.matrix.to_quaternion()@b.bone.matrix_local.to_quaternion().inverted() for b in P}
anchor={k:P['Foot_'+k].head.copy() for k in 'LR'}
origin=P['Hips'].head.copy()
print('BASE',origin,anchor)
rig.animation_data_clear()
bpy.context.preferences.filepaths.save_version=0
for b in P:b.matrix_basis=M.Identity(4)
bpy.ops.object.select_all(action='DESELECT')
rig.select_set(True);bpy.context.view_layer.objects.active=rig
Z=V((0,0,1));X=V((1,0,0));F=V((0,-1,0))
def smooth(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def basis(x,z):
 z=z.normalized();y=z.cross(x).normalized();return M((y.cross(z),y,z)).transposed().to_quaternion()
def aim(k,v):
 b=P[k].bone;return (b.tail_local-b.head_local).rotation_difference(v)
def key(k,q):
 b=P[k];R=b.bone.matrix_local.to_quaternion()
 local=R.inverted()@rot.get(b.parent.name,Q()).inverted()@q@R
 if local.dot(b.rotation_quaternion)<0:local.negate()
 b.rotation_mode='QUATERNION';b.rotation_quaternion=local;b.keyframe_insert('rotation_quaternion',frame=frame);rot[k]=q
def hips(pos):
 b=P['Hips'];b.location=b.bone.matrix_local.to_3x3().inverted()@(pos-b.bone.head_local)
 b.keyframe_insert('location',frame=frame)
def legik(k,hip,foot,d):
 a='UpperLeg_'+k;b='LowerLeg_'+k
 L=P[a].bone.length;R=P[b].bone.length
 v=foot-hip;e=v.normalized();l=min(v.length,L+R-.0001)
 h=(l*l+L*L-R*R)/(2*l)
 pole=V((d*.14,-1,0));pole=(pole-e*e.dot(pole)).normalized()
 knee=hip+e*h+pole*math.sqrt(max(0,L*L-h*h))
 key(a,aim(a,knee-hip));key(b,aim(b,hip+e*l-knee));key('Foot_'+k,Q())
def source(name):
 data=json.loads((base/name/'Hald_flowhmr.json').read_text())
 axis=V(data[0]['LeftArm'])-V(data[0]['RightArm'])
 turn=M.Rotation(-math.atan2(axis.y,axis.x),3,'Z')
 return [{k:turn@V(v) for k,v in row.items()} for row in data]
def sample(t):
 j=int(t);u=t-j
 def f(i,k):return data[max(0,min(i,len(data)-1))][k]
 return {k:sum((f(j+i,k).lerp(f(j+i+1,k),u)*w for i,w in [(-1,.22),(0,.56),(1,.22)]),V()) for k in data[0]}
def torso(p,hip):
 return basis(p['LeftUpLeg']-p['RightUpLeg'],p['Spine1']-p['Hips']) if hip else basis(p['LeftArm']-p['RightArm'],p['Neck']-p['Spine1'])
import bmesh
plate=next(o for o in s.objects if o.type=='MESH' and o.name=='SK_Hald_Piernas_color')
bm=bmesh.new();bm.from_mesh(plate.data)
seen=set();ids=[]
for v in bm.verts:
 if v in seen:continue
 st=[v];vs=[]
 while st:
  a=st.pop()
  if a in seen:continue
  seen.add(a);vs.append(a)
  st.extend(e.other_vert(a) for e in a.link_edges)
 if max(a.co.x for a in vs)<0 and min(a.co.z for a in vs)>.45 and max(a.co.z for a in vs)<.63 and min(a.co.y for a in vs)<-.14:
  ids.extend(a.index for a in vs)
assert len(ids)==107,len(ids)
bm.free()
if not plate.data.shape_keys:plate.shape_key_add(name="Basis")
pad=plate.shape_key_add(name="HaldKneelR",from_mix=False)
rig['KneelFit']=0.0
drive=pad.driver_add('value').driver
drive.type='AVERAGE'
srcvar=drive.variables.new()
srcvar.type='SINGLE_PROP'
srcvar.targets[0].id=rig
srcvar.targets[0].data_path='["KneelFit"]'
def platefit(y,z,weight):
 # In the flexed pose, rotate the plate around its contact edge, then
 # convert back through the two-bone skinning matrix to bind space.
 a=(1-weight)*math.cos(.05)+weight*math.cos(1.46)
 b=(1-weight)*math.sin(.05)+weight*math.sin(1.46)
 h=a*(y-.535)-b*(z-.008)
 f=b*(y-.535)+a*(z-.008)
 c=math.cos(.7365);sn=math.sin(.7365)
 dh=c*(h+.157)-sn*(f+.052)-.1014-h
 df=sn*(h+.157)+c*(f+.052)-.106-f
 lining=smooth((h+dh+.094)/.046)
 dh+=.035*lining
 df-=.040*lining*smooth((f+df-.010)/.075)
 return ((a*dh+b*df)/(a*a+b*b),(a*df-b*dh)/(a*a+b*b))
for i in ids:
 v=plate.data.vertices[i];x,y,z=v.co
 dy,dz=platefit(z,-y,next((g.weight for g in v.groups if plate.vertex_groups[g.group].name=='LowerLeg_R'),0))
 pad.data[i].co+=V((0,-dz,dy))

def actor(t,w,fall):
 rig["KneelFit"]=0.0
 p=sample(t)
 delta=p['Hips']-start['Hips']
 pos=origin+V((max(-.06,min(.06,delta.x*.62)),max(-.045,min(.045,delta.y*.24)),max(-.115,min(.015,delta.z*.8))))*w
 if fall:pos=origin+V((0,0,delta.z*w))
 hip=torso(p,True);chest=torso(p,False)
 if not fall:
  hip=guard['Hips'].slerp(hip@torso(start,True).inverted()@guard['Hips'],w*.72)
  chest=guard['Chest'].slerp(chest@torso(start,False).inverted()@guard['Chest'],w*.88)
 else:
  hip=guard['Hips'].slerp(hip,w);chest=guard['Chest'].slerp(chest,w)
 # Preserve the take above the pelvis. Keep the front foot planted and fold the
 # right shin back. Stay on the right knee until recovery.
 if src=='herido':
  load=smooth((t-4)/19)*smooth((154-t)/24)
  brace=smooth((t-5)/21)*smooth((153-t)/25)
  chest=chest.slerp(Q(X,.47),.62*brace)
  hip=guard["Hips"].slerp(Q((0,1,0),.289)@Q((0,0,1),-.10),load)
  pos=origin.lerp(V((.014,.157,.478)),load)
 # Recover the missing side roll in the occluded final take.
 roll=Q((1,0,0),-.54*smooth((t-49)/32))@Q((0,1,0),1.48*smooth((t-49)/32)) if name=='MuerteC' else Q()
 key('Hips',roll@hip);key('Spine',roll@hip.slerp(chest,.43));key('Chest',roll@chest)
 head=Z.rotation_difference(p['Head']-p['Neck'])
 if fall:
  head=guard['Head'].slerp(chest.slerp(head,.48),w)
  if name=='MuerteC':
   axis=roll@head@Z
   target=axis.copy();target.z=-.66
   head=roll.inverted()@Q().slerp(axis.rotation_difference(target),smooth((t-62)/24))@roll@head
 else:head=guard['Head'].slerp(chest.slerp(head,.47),w*.56)
 key('Neck',roll@chest.slerp(head,.64));key('Head',roll@head)
 for side,d,n in [('L',1,'Left'),('R',-1,'Right')]:
  def limb(a,b):return (p[n+b]-p[n+a]).normalized()
  def blend(k,q,amount=1):key(k+'_'+side,roll@guard[k+'_'+side].slerp(q,w*amount))
  arm=limb('Arm','ForeArm');fore=limb('ForeArm','Hand')
  if name in ('MuerteC','MuerteA'):
   settle=smooth((t-52)/24)
   if name=='MuerteC':
    arm=arm.lerp(V((.08*d,-.61,-.77)).normalized(),.88*settle).normalized()
    fore=fore.lerp(V((-.08*d,-.88,.43)).normalized(),.83*settle).normalized()
   else:
    arm=arm.lerp(V((.82*d,-.56,-.1)).normalized(),.72*settle).normalized()
    fore=fore.lerp(V((-.37*d,-.92,-.06)).normalized(),.75*settle).normalized()
  if name=='MuerteC':
   relax=smooth((t-63)/25)
   # Let the upper arm settle on the outside of the curled torso.
   if side=='R':
    arm=arm.lerp(roll.inverted()@V((-.70,.42,-.57)).normalized(),relax).normalized()
    fore=fore.lerp(roll.inverted()@V((-.14,-.48,-.86)).normalized(),relax).normalized()
   else:
    arm=arm.lerp(roll.inverted()@V((-.72,-.60,-.32)).normalized(),relax).normalized()
    fore=fore.lerp(roll.inverted()@V((.28,-.96,-.08)).normalized(),relax).normalized()
  if src=='herido' and side=='L':
   arm=arm.lerp(V((.02,.02,-.99)).normalized(),brace).normalized()
   fore=fore.lerp(V((-.70,-.69,.20)).normalized(),brace).normalized()
  ref=chest@F
  bend=fore-arm*fore.dot(arm)
  normal=ref-arm*ref.dot(arm)
  if bend.length<.05:bend=normal
  tangent=bend.normalized().lerp(normal.normalized(),.18).normalized()
  x=d*arm;z=x.cross(-tangent).normalized()
  upper=M((x,z.cross(x),z)).transposed().to_quaternion()
  lower=Q(z,-d*arm.angle(fore))@upper
  clav=chest@(X*d)
  blend('Shoulder',clav.rotation_difference(clav.lerp(limb('Shoulder','Arm'),.34))@chest)
  amount=1 if fall or name.startswith('Golpe') and side=='R' else .58
  blend('UpperArm',upper,amount);blend('LowerArm',lower,amount);blend('Hand',lower,amount)
  a='UpperLeg_'+side;b='LowerLeg_'+side
  o=pos+hip@(P[a].bone.head_local-P['Hips'].bone.head_local)
  if src=='herido':
   # Keep the forward boot planted as the trailing knee descends.
   if d>0:
    legik(side,o,anchor[side],d)
   else:
    thigh=V((-.042,-.035,-.40))
    shin=V((-.041,.428,-.004))
    arc=math.sin(math.pi*load)
    key(a,guard[a].slerp(aim(a,thigh),load))
    key(b,Q(X,arc*(.06+.35*(1-load)**3))@guard[b].slerp(aim(b,shin),min(1,load+.37*arc)))
    key('Foot_'+side,guard['Foot_'+side].slerp(Q((1,0,0),2.52),load))
  elif fall:
   for part,u,v in [('UpperLeg','UpLeg','Leg'),('LowerLeg','Leg','Foot'),('Foot','Foot','ToeBase')]:
    seg=limb(u,v)
    if name=='MuerteC' and part!='Foot':
     world=roll@seg
     world.z+=( (-.25 if side=='L' else -.16) - world.z)*smooth((t-63)/26)
     seg=roll.inverted()@world.normalized()
    blend(part,aim(part+'_'+side,seg))
  else:legik(side,o,anchor[side],d)
 if src=='herido':
  rig["KneelFit"]=smooth((load-.45)/.45)
 rig.keyframe_insert(data_path='["KneelFit"]',frame=frame)
 hips(pos)
 if fall and w>0:
  s.frame_set(frame)
  dg=bpy.context.evaluated_depsgraph_get()
  lowest=10
  for obj in meshes:
   ob=obj.evaluated_get(dg);vs=ob.data.vertices
   pts=np.empty(len(vs)*3,dtype=np.float32);vs.foreach_get('co',pts)
   mat=np.array(ob.matrix_world)
   lowest=min(lowest,(pts.reshape(-1,3)@mat[2,:3]).min()+mat[2,3])
  pos.z+=float(.001-lowest)*min(1,w*4)
  if name in fixes:pos.z+=fixes[name][frame-1]
  hips(pos)
meshes=[a for a in s.objects if a.type=='MESH' and a.name.startswith('SK_') and not any(k in a.name for k in ('Tabardo','Cinturon','Bufanda'))]
# Local time in hundredths and FlowHMR frame number at 30 Hz.
clips=[
 ('Golpe1','combo',[(0,1,0),(13,17,1),(23,26,1),(30,29,.92),(55,32,0)]),
 ('Golpe2','combo',[(0,26,1),(13,31,1),(23,39,1),(30,41,.86),(55,42,0)]),
 ('Golpe3','combo',[(0,39,1),(18,65,1),(32,76,1),(42,81,1),(77,103,0)]),
 ('BloqueoEntrar','bloqueo',[(0,1,0),(35,25,1)]),
 ('BloqueoMantener','bloqueo',[(0,25,1),(100,55,1),(150,80,1),(240,25,1)]),
 ('BloqueoSalir','bloqueo',[(0,25,1),(6,105,1),(40,131,0)]),
 ('RecibirFrente','reaccion',[(0,0,0),(15,12,1),(28,20,.9),(58,48,0)]),
 ('RecibirEspalda','reaccion',[(0,61,0),(18,86,1),(32,96,.86),(63,136,0)]),
 ('CaerHerido','herido',[(0,0,0),(24,10,1),(108,39,1)]),
 ('HeridoSuelo','herido',[(0,39,1),(90,66,1),(125,77,1),(200,39,1)]),
 ('Levantarse','herido',[(0,39,1),(14,101,1),(122,139,1),(158,154,0)]),
 ('MuerteA','finala',[(0,24,0),(34,46,1),(126,81,1)]),
 ('MuerteB','finalb',[(0,20,0),(32,36,1),(150,83,1)]),
 ('MuerteC','finalc',[(0,25,0),(35,49,1),(148,92,1)])]
fixes=json.loads((base/'fixes.json').read_text()) if (base/'fixes.json').exists() else {}
s.render.fps=100
for name,src,keys in clips:
 assert (base/src/'Hald_flowhmr.json').exists()
 data=source(src);start=sample(0)
 rig.animation_data_clear()
 for bone in P:bone.matrix_basis=M.Identity(4)
 N=keys[-1][0];s.frame_start=1;s.frame_end=N+1
 for i in range(N+1):
  frame=i+1;rot={}
  for (a,x,wa),(b,y,wb) in zip(keys,keys[1:]):
   if i<=b:
    u=(i-a)/(b-a)
    if name in ('BloqueoMantener','HeridoSuelo'):u=smooth(u)
    t=x+(y-x)*u
    if name in ('Levantarse','BloqueoSalir') and a==0:t=x+(y-x)*smooth(u)
    actor(t,wa+(wb-wa)*smooth(u),src in ['herido','finala','finalb','finalc'])
    break
 act=rig.animation_data.action;act.name='A_Humano_'+name;act.use_fake_user=True
 s.frame_set(1)
 print('CLIP',act.name,N,flush=True)
 bpy.ops.export_scene.fbx(filepath=str(out/(act.name+'.fbx')),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Hald_M4_Captura.blend'))


