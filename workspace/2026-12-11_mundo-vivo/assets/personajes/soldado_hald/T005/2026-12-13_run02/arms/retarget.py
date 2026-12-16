import bpy,os,math,bmesh,importlib
from mathutils import Vector
from mathutils import Matrix,Quaternion
from pathlib import Path
import json
s=bpy.context.scene
rig=bpy.data.objects['Humano']
root=Path(__file__).resolve().parent
model='flowhmr'
data=json.loads((root.parent/f'Hald_{model}.json').read_text())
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
  # Follow torso yaw and add clavicle travel correlated with arm swing.
  upper=(limb('Arm','ForeArm')+Vector((.12*d,0,0))).normalized()
  lower=limb('ForeArm','Hand')
  # Centre the running swing between forward reach and rear extension.
  shift_y=upper.y-(.48 if d<0 else .32)
  clavicle=(rot['Chest']@Vector((d,0,-.115))+Vector((0,.34*shift_y,-.11*shift_y))).normalized()
  # Carry chest orientation through to the clavicle rather than cancelling it.
  lateral=Vector((d,0,0))
  basis=rot['Chest']
  setbone('Shoulder_'+side,(basis@lateral).rotation_difference(clavicle)@basis)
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
  aim('UpperLeg_'+side,limb('UpLeg','Leg'))
  aim('LowerLeg_'+side,limb('Leg','Foot'))
  aim('Foot_'+side,limb('Foot','ToeBase'))
act=rig.animation_data.action;act.name='Hald_'+model+'_capture'
s.frame_set(1)
import numpy as np
# Match positions and velocities around the seam of a full stride.
def relative(f,k):
 return np.array(data[f][k])-np.array(data[f]['Hips'])
samples=np.array([[relative(f,side+key) for side in ['Left','Right'] for key in ['Foot','Leg','ToeBase','Hand','ForeArm']] for f in range(len(data))])
score,a,n=min((np.mean((samples[i-3:i+4]-samples[i+n-3:i+n+4])**2),i,n) for i in range(34,len(data)-44) for n in range(21,26))
print('LOOP',a,n,score**.5)
print('TRAVEL',vec,'mean speed',vec.length*30/(len(data)-1))
# Save the full candidate separately from the short clip.
act.use_fake_user=True
act.name='Run02_full_30fps'
s.frame_set(a+1)
bones=[b for b in P if not b.name.startswith('DYN_')]
poses={}
for t in range(a-3,a+n+4):
 s.frame_set(t+1)
 poses[t]=[(b.location.copy(),b.matrix_basis.to_quaternion()) for b in bones]
rig.animation_data_clear()
prev={}
for i in range(n+1):
 off=i-n if i>=n-3 else i
 phase=min(1,max(0,(off+3)/6))
 phase=phase*phase*(3-2*phase)
 for j,b in enumerate(bones):
  loc,q=poses[a+off][j]
  if off<=3:
   prior,r=poses[a+off+n][j]
   loc=prior.lerp(loc,phase)
   q=r.slerp(q,phase)
  if b.name in prev and prev[b.name].dot(q)<0:q.negate()
  prev[b.name]=q
  b.rotation_mode='QUATERNION'
  b.rotation_quaternion=q
  b.location=loc
  b.keyframe_insert(data_path='rotation_quaternion',frame=1+i)
  b.keyframe_insert(data_path='location',frame=1+i)
s.frame_start=1
s.frame_end=n+1
s.frame_set(1)
rig.animation_data.action.name='A_Humano_Correr'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Hald_Run02.blend'))
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.fbx(filepath=str(root/'A_Humano_Correr.fbx'),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)
