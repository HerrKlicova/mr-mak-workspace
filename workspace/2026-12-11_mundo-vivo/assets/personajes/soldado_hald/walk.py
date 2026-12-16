import bpy,os,math,bmesh,importlib
from mathutils import Vector
from mathutils import Matrix,Quaternion
s=bpy.context.scene
rig=bpy.data.objects['Humano']
bpy.ops.import_scene.fbx(filepath='D:/MundoVivo/Mocap/WalkTest/Walk_GVHMR.fbx')
src=bpy.data.objects['Person 1']
def pt(n):return src.matrix_world@src.pose.bones[n].head
from pathlib import Path
import json
s.render.fps=30
turn=Matrix.Rotation(1.37,3,'Z')
data=[]
for i in range(42):
 s.frame_set(i+89)
 data.append({b.name:turn@(pt(b.name)-pt('Hips')) for b in src.pose.bones}|{'height':pt('Hips').z})
bpy.data.objects.remove(src,do_unlink=True)
rig.animation_data_clear()
P=rig.pose.bones
for b in P:b.matrix_basis=Matrix.Identity(4)
s.frame_start=1;s.frame_end=43
speed=.45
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
def sample(i,n):
 return sum([data[(i+k)%42][n]*w for k,w in [(-2,.1),(-1,.2),(0,.4),(1,.2),(2,.1)]],0. if n=='height' else Vector())
def smooth(x):
 x=min(1,max(x,0));return x*x*(3-2*x)
def leg(side,d,t):
 # Fit the swing to the captured near-side foot. Contact moves backward at controller speed.
 a=(t-5)%42; p=sample(a,'LeftFoot')
 u=max(0,(t-24)/18)
 m=math.sin(math.pi*u)**2
 y=(t-12)*speed/30-.63*smooth(u)
 y+=.22*m*(p.y+.055-y)
 x=d*(.133+m*.019)
 pitch=-.29*math.sin(2*math.pi*u)*math.sin(math.pi*u)
 z=.104+m*(.056+max(0,p.z+.9)*.62)+abs(math.sin(pitch))*.082
 foot=Vector((x,y,z))
 A='UpperLeg_'+side;B='LowerLeg_'+side
 hip=P[A].bone.head_local+shift
 v=foot-hip;length=v.length
 L=P[A].bone.length;M=P[B].bone.length
 e=v.normalized();k=(length*length+L*L-M*M)/(2*length)
 pole=Vector((d*.12,-1,0));pole=(pole-e*pole.dot(e)).normalized()
 knee=hip+e*k+pole*math.sqrt(max(0,L*L-k*k))
 aim(A,knee-hip);aim(B,foot-knee)
 setbone('Foot_'+side,Quaternion((1,0,0),pitch))
def arm(side,d,t):
 a=(t-5)%42
 # Oppose the leg by combining the two observed hand trajectories.
 hand=(sample(a,'LeftHand').y-sample(a,'RightHand').y)*.5
 swing=.56*hand+.247*math.cos((t-4)*math.tau/42)
 aim('Shoulder_'+side,Vector((d,-.06*d*math.sin(phase),-.135)))
 aim('UpperArm_'+side,Vector((d*.29,swing+.18,-1)))
 aim('LowerArm_'+side,Vector((d*.10,swing-.23,-1)))
 aim('Hand_'+side,Vector((d*.045,swing-.21,-1)))
for i in range(43):
 frame=i+1;t=i%42;phase=math.tau*t/42
 h=(sample(t-5,'height')+sample(t+16,'height'))*.5
 shift=Vector((.021*math.sin(phase),0,-.038+.010*math.sin(phase*2-1.6)+.19*(h-.979)))
 P['Hips'].location=P['Hips'].bone.matrix_local.to_3x3().inverted()@shift
 P['Hips'].keyframe_insert(data_path='location',frame=frame)
 setbone('Hips',Quaternion())
 neck=sample(t-5,'Neck')
 setbone('Spine',Quaternion((1,0,0),.038+.4*(.063-neck.y)))
 setbone('Chest',Quaternion((0,0,1),.093*math.cos(phase))*Quaternion((1,0,0),.065))
 setbone('Neck',Quaternion((0,0,1),.035*math.cos(phase)))
 setbone('Head',Quaternion((1,0,0),.026))
 for side,d,j in [('L',1,t),('R',-1,(t+21)%42)]:
  leg(side,d,j);arm(side,d,j)
act=rig.animation_data.action;act.name='A_Humano_Andar_GVHMR_QA'
for curve in act.layers[0].strips[0].channelbag(rig.animation_data.action_slot).fcurves:
 for key in curve.keyframe_points:key.interpolation='LINEAR'
s.frame_set(1)
s.camera.location=(2.5,-5,1.14);s.camera.rotation_euler=(Vector((0,0,.94))-s.camera.location).to_track_quat('-Z','Y').to_euler()
s.camera.data.ortho_scale=2.12
s.render.resolution_x=s.render.resolution_y=480
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_Walk_QA.blend'))
bpy.ops.export_scene.fbx(filepath=os.path.abspath('A_Humano_Andar_GVHMR_QA.fbx'),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)
s=bpy.context.scene
rig=bpy.data.objects['Humano'];P=rig.pose.bones
from pathlib import Path
import json
contacts={k:[] for k in 'LR'}
for i in range(43):
 s.frame_set(i+1)
 for side,j in [('L',i%42),('R',(i+21)%42)]:
  if j<=24:contacts[side].append(tuple(P['Foot_'+side].head-Vector((0,.015*j,0))))
 if i in [0,10,19,32]:
  s.camera.location=[(2.5,-5,1.15),(-5,0,1.1),(0,-5,1.15),(2,5,1.1)][[0,10,19,32].index(i)]
  s.camera.rotation_euler=(Vector((0,0,.94))-s.camera.location).to_track_quat('-Z','Y').to_euler()
  s.render.filepath=os.path.abspath('walk%d.png'%i);bpy.ops.render.render(write_still=True)
print('range',[[round(max(v)-min(v),6) for v in zip(*group)] for group in contacts.values()])
