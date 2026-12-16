import bpy,os,math,bmesh,importlib
from mathutils import Vector
from mathutils import Matrix,Quaternion
from pathlib import Path
import json
s=bpy.context.scene
rig=bpy.data.objects['Humano']
root=Path('D:/MundoVivo/Mocap/HaldTripo')
model='gvhmr'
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
  aim('Shoulder_'+side,Vector((d,0,-.12)))
  aim('UpperArm_'+side,limb('Arm','ForeArm')+Vector((.085*d,0,0)))
  aim('LowerArm_'+side,limb('ForeArm','Hand'))
  aim('Hand_'+side,limb('ForeArm','Hand'))
  aim('UpperLeg_'+side,limb('UpLeg','Leg'))
  aim('LowerLeg_'+side,limb('Leg','Foot'))
  aim('Foot_'+side,limb('Foot','ToeBase'))
act=rig.animation_data.action;act.name='Hald_'+model+'_capture'
s.frame_set(1)
s.camera.location=(-2.85,-5,1.55)
s.camera.rotation_euler=(Vector((0,0,.91))-s.camera.location).to_track_quat('-Z','Y').to_euler()
s.camera.data.ortho_scale=2.18
s.render.resolution_x=s.render.resolution_y=368
s.cycles.samples=3
s.render.use_persistent_data=True
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_'+model+'.blend'))
for i in [1,20,45,79]:
 s.frame_set(i)
 s.render.filepath=str(root/f'{model}_{i}.png')
 bpy.ops.render.render(write_still=True)

