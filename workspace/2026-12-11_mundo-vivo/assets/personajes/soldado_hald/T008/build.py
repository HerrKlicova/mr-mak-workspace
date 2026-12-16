# [Codex] 15 Dec. Run in Blender 5.2 on the M4 capture master.
import bpy,sys,math,json,uuid,re
from pathlib import Path
from mathutils import Vector as V, Quaternion as Q, Matrix as M
from math import sin,cos,pi,radians as rad
s=bpy.context.scene
rig=bpy.data.objects['Humano'];P=rig.pose.bones
d=Path(__file__).parent
out=Path(sys.argv[-1])/'Animaciones'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
X=V((1,0,0));Z=V((0,0,1));F=V((0,-1,0))
def read(name,frames):
 rig.animation_data.action=bpy.data.actions['A_Humano_'+name]
 ans=[]
 for i in frames:
  s.frame_set(i)
  ans.append(({b.name:b.matrix.to_quaternion()@b.bone.matrix_local.to_quaternion().inverted() for b in P},P['Hips'].location.copy()))
 return ans
hold=read('BloqueoMantener',range(1,242))
def ease(t):
 t=max(0,min(t,1));return t*t*(3-2*t)
def interp(keys,t):
 for (i,a),(j,b) in zip(keys,keys[1:]):
  if t<=j:return a+(b-a)*ease((t-i)/(j-i))
 return keys[-1][1]
def arm(rot,side,u,l):
 axis=X if side=='L' else -X
 a=V(u).normalized();b=V(l).normalized()
 angle=math.degrees(a.angle(b))
 assert 6<angle<149,angle
 qa=axis.rotation_difference(a)
 qb=a.rotation_difference(b)@qa
 rot['UpperArm_'+side]=qa;rot['LowerArm_'+side]=qb;rot['Hand_'+side]=qb.copy()
def mix(a,b,t):return V(a).lerp(V(b),t)
def put(rot,loc,i):
 for b in P:
  if b.name.startswith(('DYN_','Socket_')) or not b.parent:continue
  R=b.bone.matrix_local.to_quaternion()
  q=R.inverted()@rot[b.parent.name].inverted()@rot[b.name]@R
  if q.dot(b.rotation_quaternion)<0:q.negate()
  b.rotation_mode='QUATERNION';b.rotation_quaternion=q;b.keyframe_insert('rotation_quaternion',frame=i+1)
 b=P['Hips'];b.location=loc;b.keyframe_insert('location',frame=i+1)
def export(name,N,loop,pose,fps=30):
 rig.animation_data_clear()
 for b in P:b.matrix_basis=M.Identity(4)
 s.render.fps=fps;s.render.fps_base=1;s.frame_start=1;s.frame_end=N+1
 for i in range(N+1):put(*pose(i,i/N),i)
 act=rig.animation_data.action;act.name='A_Humano_'+name;act.use_fake_user=True
 s.frame_set(1)
 path=out/(act.name+'.fbx')
 bpy.ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)
 meta=Path(str(path)+'.meta')
 template=(out/'A_Humano_BloqueoMantener.fbx.meta').read_text(encoding='utf8')
 guid=uuid.uuid5(uuid.NAMESPACE_URL,'mv/hald/'+act.name).hex
 template=re.sub('(?m)^guid: .*','guid: '+guid,template).replace('A_Humano_BloqueoMantener',act.name).replace('lastFrame: 241','lastFrame: '+str(N+1)).replace('loopTime: 1','loopTime: '+str(int(loop)))
 meta.write_bytes(template.encode())
 print('EXPORTED',name,N,fps)
def save(file,first):
 rig.animation_data.action=bpy.data.actions['A_Humano_'+first]
 s.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=str(d/(file+'.blend')))
def gesture(mode,i,t):
 if mode=='enter':w=ease(t);h=0;z=0
 if mode=='loop':w=1;h=sin(2*pi*t);z=0
 if mode=='exit':w=1-ease((i-6)/18);h=0;z=interp([(0,0),(3,0),(6,1),(15,.25),(24,0)],i)
 if mode=='reset':w=0;h=0;z=0
 base,loc=hold[round(120*(1-cos(2*pi*t)))]
 rot=base.copy()
 twist=Q(Z,rad(-20*w+1.1*h))
 for k in ('Chest','Shoulder_L','Shoulder_R'):rot[k]=twist@rot[k]
 rot['Spine']=Q(Z,rad(-14*w))@rot['Spine']
 rot['Head']=Q(Z,rad(4*w))@Q(X,rad(-5))
 if mode=='reset':
  f=interp([(0,0),(12,1),(22,.8),(37,.1),(46,.28),(55,0)],i)
  arm(rot,'L',(.09,-.74,-.70),(-.54,-1,.38))
  arm(rot,'R',(-.4,-.54,-.74),(.89,-.62,.31))
  arm(rot,'R',mix((-.4,-.54,-.74),(-.72,-.34,-.6),f),mix((.89,-.62,.31),(.95,-.05,-.32),f))
  rot['Head']=Q(X,rad(13*f-5))
 else:
  arm(rot,'L',mix((.09,-.74,-.70),(.03,-1,.37+.012*h),w),mix((-.54,-1,.38),(-.28,-1,.42+.012*h),w))
  arm(rot,'R',mix((-.4,-.54,-.74),(-.9,-.35,-.10),w),mix((.89,-.62,.31),(.96-.32*z,-.48+.38*z,.52+.01*h),w))
 return rot,loc
for name,n,mode in [('ArcoTensar',36,'enter'),('ArcoApuntar',72,'loop'),('ArcoSoltar',24,'exit'),('BallestaRecargar',55,'reset')]:
 export(name,n,mode=='loop',lambda i,t:gesture(mode,i,t))
save('T008','ArcoTensar')
