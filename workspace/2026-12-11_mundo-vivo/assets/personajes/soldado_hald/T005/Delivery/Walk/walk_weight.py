import bpy,os,math,bmesh,importlib
from mathutils import Vector
from mathutils import Matrix,Quaternion
from pathlib import Path
import json
s=bpy.context.scene
rig=bpy.data.objects['Humano']
root=Path('D:/MundoVivo/Mocap/HaldTripo')
model='flowhmr'
data=json.loads((root/f'Hald_{model}.json').read_text())
rig.animation_data_clear()
P=rig.pose.bones
for b in P:b.matrix_basis=Matrix.Identity(4)
s.frame_start=1;s.frame_end=len(data)
s.render.fps=30
rot={}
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

vec=Vector(data[-1]['Hips'])-Vector(data[0]['Hips'])
turn=Matrix.Rotation(-math.pi/2-math.atan2(vec.y,vec.x),3,'Z')
for frame,raw in enumerate(data,1):
 p={n:turn@Vector(v) for n,v in raw.items()}
 hips=p['Hips']
 yaw=(p['LeftUpLeg']-p['RightUpLeg']).to_2d()
 yaw=math.atan2(yaw.y,yaw.x)
 shift=Vector((.018*math.sin(yaw),0,hips.z-.995))
 P['Hips'].location=P['Hips'].bone.matrix_local.to_3x3().inverted()@shift
 P['Hips'].keyframe_insert(data_path='location',frame=frame)
 setbone('Hips',Quaternion((0,0,1),yaw))
 chest=p['LeftArm']-p['RightArm']
 tilt=Vector((0,0,1)).rotation_difference(p['Neck']-hips)
 setbone('Spine',Quaternion().slerp(tilt,.45))
 setbone('Chest',tilt@Quaternion((0,0,1),math.atan2(chest.y,chest.x)))
 setbone('Neck',tilt)
 setbone('Head',Quaternion((0,0,1),.3*math.atan2(chest.y,chest.x)))
 for side,d,n in [('L',1,'Left'),('R',-1,'Right')]:
  def limb(a,b):return (p[n+b]-p[n+a]).normalized()
  chest_q=rot['Chest']
  across=Vector((d,0,0))
  drive=limb('Arm','ForeArm').y
  clav=chest_q@Vector((d,0,-.12))+Vector((0,.36*drive,-.14*drive))
  setbone('Shoulder_'+side,(chest_q@across).rotation_difference(clav)@chest_q)
  aim('UpperArm_'+side,limb('Arm','ForeArm')+Vector((.085*d,0,0)))
  aim('LowerArm_'+side,limb('ForeArm','Hand'))
  aim('Hand_'+side,limb('ForeArm','Hand'))
  aim('UpperLeg_'+side,limb('UpLeg','Leg'))
  aim('LowerLeg_'+side,limb('Leg','Foot'))
  aim('Foot_'+side,limb('Foot','ToeBase'))
act=rig.animation_data.action;act.name='Hald_'+model+'_capture'
s.frame_set(1)

# Add a stance-driven pelvic shift without changing the existing ankle path.
for frame in range(1,len(data)+1):
 s.frame_set(frame)
 phase=math.tau*(frame-53)/40
 weight=math.cos(phase)
 shift=P['Hips'].bone.matrix_local.to_3x3()@P['Hips'].location
 shift.x+=.035*weight
 shift.y+=.006*math.sin(2*phase)
 shift.z-=.006
 world={b.name:b.matrix.to_quaternion()@b.bone.matrix_local.to_quaternion().inverted() for b in P}
 anchors={side:(P['Foot_'+side].head.copy(),P['LowerLeg_'+side].head.copy()) for side in ('L','R')}
 pelvis=world['Hips']@Quaternion((0,1,0),-.055*weight)@Quaternion((0,0,1),.044*math.sin(phase))
 P['Hips'].location=P['Hips'].bone.matrix_local.to_3x3().inverted()@shift
 P['Hips'].keyframe_insert(data_path='location',frame=frame)
 setbone('Hips',pelvis)
 setbone('Spine',pelvis.slerp(world['Chest'],.49))
 setbone('Chest',world['Chest'])
 for side in ('L','R'):
  A='UpperLeg_'+side;B='LowerLeg_'+side
  foot,k0=anchors[side]
  origin=P['Hips'].bone.head_local
  hip=origin+shift+pelvis@(P[A].bone.head_local-origin)
  v=foot-hip; e=v.normalized()
  L=P[A].bone.length;M=P[B].bone.length
  length=min(v.length,L+M-.00001)
  if v.length>length+.0001:print('CLAMP',frame,side,v.length-length)
  k=(length*length+L*L-M*M)/(2*length)
  pole=k0-hip
  pole=(pole-e*pole.dot(e)).normalized()
  knee=hip+e*k+pole*math.sqrt(max(0,L*L-k*k))
  aim(A,knee-hip);aim(B,foot-knee)
  setbone('Foot_'+side,world['Foot_'+side])
s.frame_set(1)

bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('WalkWeight.blend'))
import bpy,os,math,bmesh,importlib
from mathutils import Vector
from pathlib import Path
s=bpy.context.scene
rig=bpy.data.objects['Humano']
s.frame_start=1;s.frame_end=41;s.render.fps=30
# One stride between consecutive left contacts. Crossfade around the cut.
bones=[b for b in rig.pose.bones if not b.name.startswith('DYN_')]
poses={}
for t in range(39,87):
 s.frame_set(t)
 poses[t]=[(b.location.copy(),b.matrix_basis.to_quaternion()) for b in bones]
rig.animation_data_clear()
prev={}
for i in range(41):
 t=43+i
 u=(i+4)/8 if i<4 else (i-36)/8 if i>=36 else 0
 u=u*u*(3-2*u)
 for j,b in enumerate(bones):
  a,q=poses[t+40 if i<4 else t][j]
  z,r=poses[t-40 if i>=36 else t][j]
  b.rotation_mode='QUATERNION'
  v=q.slerp(r,u)
  if b.name in prev and prev[b.name].dot(v)<0:v.negate()
  prev[b.name]=v
  b.rotation_quaternion=v;b.location=a.lerp(z,u)
  b.keyframe_insert(data_path='rotation_quaternion',frame=1+i)
  b.keyframe_insert(data_path='location',frame=1+i)
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.fbx(filepath=os.path.abspath('HaldFlowCycle.fbx'),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)


