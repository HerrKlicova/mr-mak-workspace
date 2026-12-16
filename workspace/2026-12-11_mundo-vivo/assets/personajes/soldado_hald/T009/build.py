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
run=read('Esprint',range(1,21))
def line(var,t,cheer=0,wall=0):
 base,loc=hold[round(120*(1-cos(2*pi*t)))]
 rot=base.copy()
 wave=sin(t*2*pi)
 glance=sin(pi*t)**4
 yaw=[-15,19,-6][var]*glance
 breath=[1.6,2.1,1.9][var]*wave
 rot['Head']=Q(Z,rad(yaw))@Q(X,rad(-5+breath-14*cheer))
 rot['Neck']=Q(Z,rad(yaw*.35))@base['Neck']
 for k in ('Chest','Shoulder_L','Shoulder_R'):
  rot[k]=Q(Z,rad(yaw*.16))@Q(X,rad(.7*breath))@base[k]
 arm(rot,'L',mix((.32,-.14,-1),(.1,-.93,-.33),wall),mix((.16,-.87,-.52),(-.83,-.44,.50),wall))
 arm(rot,'R',mix((-.32,-.08-.04*wave,-1),(-.55,-.24,.89),cheer),mix((.06,-.72-.11*glance,-.61),(.04,-.05,1),cheer))
 # Each variant has a separate silhouette accent, returning to the same neutral stance.
 if not wall and not cheer:
  if var==0:arm(rot,'R',mix((-.32,-.08-.04*wave,-1),(-.54,-.22,-.86),glance),mix((.06,-.72,-.61),(.72,-.64,.35),glance))
  if var==1:arm(rot,'L',mix((.32,-.14,-1),(.48,-.4,-.79),glance),mix((.16,-.87,-.52),(-.65,-.67,.33),glance))
  if var==2:
   arm(rot,'R',mix((-.32,-.08-.04*wave,-1),(-.35,.26,-1),glance),mix((.06,-.72,-.61),(-.12,-.54,-.85),glance))
   rot['Head']=Q(X,rad(12*glance))@rot['Head']
 return rot,loc
for j,(name,n) in enumerate([('FilaA',89),('FilaB',107),('FilaC',127)]):
 export(name,n,True,lambda i,t:line(j,t))
export('MuroEntrar',21,False,lambda i,t:line(0,0,wall=ease(t)))
export('MuroMantener',81,True,lambda i,t:line(0,t,wall=1))
export('Vitorear',65,False,lambda i,t:line(2,t,cheer=interp([(0,0),(7,.05),(18,1),(29,.57),(38,1),(47,.89),(65,0)],i)))
def flee(i,t):
 base,loc=run[i];r=base.copy()
 r['Head']=Q(Z,rad(12+4*sin(2*pi*t)))@base['Head']
 for side,sign in [('L',1),('R',-1)]:
  axis=X*sign
  a=base['UpperArm_'+side]@axis
  b=base['LowerArm_'+side]@axis
  arm(r,side,(a.x+sign*.17,a.y,a.z),(b.x+sign*.19,b.y,b.z))
 return r,loc
export('Huir',19,True,flee)
save('T009','FilaA')
