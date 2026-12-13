def setbone(n,q):
 b=P[n]; R=b.bone.matrix_local.to_quaternion()
 par=rot.get(b.parent.name,Quaternion())
 local=R.inverted() @ par.inverted() @ q @ R
 b.rotation_mode='QUATERNION'
 if local.dot(b.rotation_quaternion)<0:local.negate()
 b.rotation_quaternion=local
 b.keyframe_insert(data_path='rotation_quaternion',frame=frame)
 rot[n]=q
def aim(n,v):
 b=P[n].bone;setbone(n,(b.tail_local-b.head_local).rotation_difference(v))
from pathlib import Path
import bpy, math, json, os
import numpy as np
from mathutils import Vector, Matrix, Quaternion
root=Path(__file__).resolve().parent
s=bpy.context.scene
s.render.fps=30
s.render.fps_base=1
rig=bpy.data.objects['Humano']
P=rig.pose.bones
rot={}
bpy.context.preferences.filepaths.save_version=0
# source, action, period bounds, controller speed, contact fraction
clips=[(1,'Correr',21,25,3.05,.29),(2,'GuardiaAdelante',59,70,.70,.59),(3,'GuardiaAtras',70,86,.52,.60),(4,'GuardiaIzquierda',36,43,.48,.60),(5,'GuardiaDerecha',36,43,.48,.60),(6,'Esprint',19,24,4.35,.235)]
def smooth(x):
 x=min(1.,max(0.,x))
 return x*x*(3-2*x)
def generate(idx,key,lo,hi,speed,stance):
 global frame
 key='A_Humano_'+key
 raw=root/str(4 if idx==5 else idx)/'Hald_flowhmr.json'
 if not raw.exists():return
 data=json.loads(raw.read_text())
 lateral=idx in (4,5)
 running=idx in (1,6)
 direction=-1 if idx in (3,5) else 1
 rig.animation_data_clear()
 for b in P:b.matrix_basis=Matrix.Identity(4)
 x=np.mean([np.subtract(p['LeftArm'],p['RightArm'])[:2] for p in data],axis=0)
 x=x/np.linalg.norm(x)
 turn=Matrix.Rotation(-math.atan2(x[1],x[0]),3,'Z')
 track=[{k:turn@Vector(v) for k,v in p.items()} for p in data]
 def relative(p,k):return p[k]-p['Hips']
 samples=np.array([[relative(f,side+key) for side in ['Left','Right'] for key in ['Foot','Leg','ToeBase','Hand','ForeArm']] for f in track])
 score,start,N=min((np.mean((samples[i-3:i+4]-samples[i+n-3:i+n+4])**2),i,n) for n in range(lo,hi+1) for i in range(16,len(track)-n-10))
 def sample(t,k):
  j=t%period
  if j>period-4:j-=period
  v=track[start+j][k]-track[start+j]['Hips']
  if j<=3:
   prior=track[start+j+period]
   v=(prior[k]-prior['Hips']).lerp(v,smooth((j+3)/6))
  return v
 # Centre the first support on the lowest ankle passing under the pelvis.
 def cost(t):
  f=sample(t,'LeftFoot')
  return f.z+(abs(f.x-.16) if lateral else abs(f.y))*.43
 period=N
 zero=min(range(N),key=cost)
 N={2:44,3:52,6:19}.get(idx,period)
 print('BUILD',key,start,period,N,zero,speed,stance,round(score**.5,4))
 cor=root/(key+'.json')
 adj=json.loads(cor.read_text()) if cor.exists() else {}
 targets=[]
 for i in range(N+1):
  frame=i+1
  t=i%N
  src=t*period/N+zero
  j=int(src)
  p={k:sample(j,k).lerp(sample(j+1,k),src-j) for k in data[0]}
  phase=math.tau*t/N
  yaw=math.atan2(*(p['LeftUpLeg']-p['RightUpLeg']).yx)
  yaw=max(-.24,min(.24,yaw))
  # Maintain room for two-bone IK at contact.
  height=(-.089 if running else -.067)+(-.043 if running else .014)*math.cos(2*phase)
  sway=(.027 if not running else .014)*math.cos(phase)
  if idx==5:sway=-sway
  shift=Vector((sway,0,height+adj.get('hip',[0]*N)[t]))
  P['Hips'].location=P['Hips'].bone.matrix_local.to_3x3().inverted()@shift
  P['Hips'].keyframe_insert(data_path='location',frame=frame)
  setbone('Hips',Quaternion((0,0,1),yaw))
  chest=p['LeftArm']-p['RightArm']
  tilt=Vector((0,0,1)).rotation_difference(p['Neck'])
  setbone('Spine',Quaternion().slerp(tilt,.45))
  setbone('Chest',tilt@Quaternion((0,0,1),math.atan2(chest.y,chest.x)))
  setbone('Neck',tilt)
  setbone('Head',Quaternion((0,0,1),.3*math.atan2(chest.y,chest.x)))
  row=[]
  for side,d,n in [('L',1,'Left'),('R',-1,'Right')]:
   def limb(a,b):return (p[n+b]-p[n+a]).normalized()
   # Follow torso yaw and add clavicle travel correlated with arm swing.
   upper=(limb('Arm','ForeArm')+Vector((.12*d,0,0))).normalized()
   lower=limb('ForeArm','Hand')
   # Centre the running swing between forward reach and rear extension.
   shift_y=upper.y-(.48 if d<0 else .32)
   clavicle=(rot['Chest']@Vector((d,0,-.115))+Vector((0,.34*shift_y,-.11*shift_y))).normalized()
   # Carry chest orientation through to the clavicle rather than cancelling it.
   axis_arm=Vector((d,0,0))
   basis=rot['Chest']
   setbone('Shoulder_'+side,(basis@axis_arm).rotation_difference(clavicle)@basis)
   # Use one elbow plane for the two segments to avoid axial twist under flexion.
   bend=lower-upper*upper.dot(lower)
   ref=Vector((0,-1,0))
   projected=(ref-upper*ref.dot(upper)).normalized()
   if bend.length<.05:bend=projected
   tangent=bend.normalized().lerp(projected,.12).normalized()
   X=d*upper
   Z=X.cross(-tangent).normalized()
   Y=Z.cross(X).normalized()
   swing=Matrix((X,Y,Z)).transposed().to_quaternion()
   elbow=Quaternion(Z,-d*upper.angle(lower))
   setbone('UpperArm_'+side,swing)
   setbone('LowerArm_'+side,elbow@swing)
   setbone('Hand_'+side,elbow@swing)
   lead=(d==direction) if lateral else (d==1)
   phasefoot=(t/N+(0 if lead else .5)+stance/2)%1
   u=max(0,(phasefoot-stance)/(1-stance))
   wave=math.sin(math.pi*u)**2
   stride=direction*speed*N/30
   progress=stride*(phasefoot-stance/2-smooth(u))
   lift=wave*(.075 if not running else .25+.105*math.cos(math.pi*u))
   pitch=-.20*math.sin(2*math.pi*u)*math.sin(math.pi*u)
   if running:
    # High heel recovery and heel passing under the thigh before extension.
    pitch+=.86*wave*(1+.58*math.cos(math.pi*u))
    progress+=wave*(.13*math.cos(math.pi*u)-.055)
    lift+=wave*.34*(p[n+'Foot'].z+.54)
   if lateral:pitch*=.28
   x=d*(.205 if lateral else .142)
   y=.003
   if lateral:x-=progress
   else:y+=progress
   z=.1054+max(0,lift)+abs(math.sin(pitch))*.13
   foot=Vector((x,y,z))
   row.append([*foot,int(u==0)])
   if side in adj:foot+=Vector(adj[side][t])
   A='UpperLeg_'+side;B='LowerLeg_'+side
   origin=P['Hips'].bone.head_local
   hip=origin+shift+rot['Hips']@(P[A].bone.head_local-origin)
   v=foot-hip
   L=P[A].bone.length;M=P[B].bone.length
   length=min(v.length,L+M-.0001)
   e=v.normalized();k=(length*length+L*L-M*M)/(2*length)
   pole=Vector((d*.14,-1,0));pole=(pole-e*pole.dot(e)).normalized()
   knee=hip+e*k+pole*math.sqrt(max(0,L*L-k*k))
   aim(A,knee-hip);aim(B,hip+length*e-knee)
   setbone('Foot_'+side,Quaternion((1,0,0),pitch))
  if t==i:targets.append(row)
 (root/(key+'.targets')).write_text(json.dumps(targets))
 s.frame_start=1;s.frame_end=N+1
 s.frame_set(1)
 act=rig.animation_data.action
 act.name=key
 act.use_fake_user=True
 bpy.ops.object.select_all(action='DESELECT')
 rig.select_set(True);bpy.context.view_layer.objects.active=rig
 bpy.ops.export_scene.fbx(filepath=str(root/(key+'.fbx')),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)
for args in clips:generate(*args)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Hald_M4_Loops.blend'))
