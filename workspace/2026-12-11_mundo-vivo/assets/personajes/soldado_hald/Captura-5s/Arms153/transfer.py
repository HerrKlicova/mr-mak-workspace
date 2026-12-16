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
def torso(p,hip):
 return basis(p['LeftUpLeg']-p['RightUpLeg'],p['Spine1']-p['Hips']) if hip else basis(p['LeftArm']-p['RightArm'],p['Neck']-p['Spine1'])

import uuid,re
d=base
task=sys.argv[-2]
out=Path(sys.argv[-1])/'Animaciones'
def write_clip(act,N,loop):
 path=out/(act.name+'.fbx')
 bpy.ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'ARMATURE'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=True,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False)
 meta=Path(str(path)+'.meta')
 template=(out/'A_Humano_BloqueoMantener.fbx.meta').read_text(encoding='utf8')
 guid=uuid.uuid5(uuid.NAMESPACE_URL,'mv/hald/'+act.name).hex
 template=re.sub('(?m)^guid: .*','guid: '+guid,template).replace('A_Humano_BloqueoMantener',act.name).replace('lastFrame: 241','lastFrame: '+str(N+1)).replace('loopTime: 1','loopTime: '+str(int(loop)))
 if name=='ArcoSoltar':
  template=template.replace('events: []',f"""events:
      - time: {4/N:.9f}
        functionName: SoltarFlecha
        data:
        objectReferenceParameter: {{instanceID: 0}}
        floatParameter: 0
        intParameter: 4
        messageOptions: 1""")
 meta.write_bytes(template.encode())

def load_take(src):
 rows=json.loads((d.parent/(src+'.json')).read_text())
 turn=Q(Z,math.pi)
 if src=='huir':
  axis=V(rows[143]['Hips'])-V(rows[118]['Hips'])
  turn=Q(Z,-math.pi/2-math.atan2(axis.y,axis.x))
 ref=Q(rows[0]['Look']).inverted()
 return [({k:turn@V(v) for k,v in row.items() if k!='Look'},turn@Q(row['Look'])@ref@turn.inverted()) for row in rows]
def take(i):
 a,b,c=[data[max(0,min(i+j,len(data)-1))] for j in (-1,0,1)]
 p={k:b[0][k]*.56+(a[0][k]+c[0][k])*.22 for k in b[0]}
 return p,b[1].slerp(a[1].slerp(c[1],.5),.44)
def mix(a,b,t):
 return ({k:v.lerp(b[0][k],t) for k,v in a[0].items()},a[1].slerp(b[1],t))
def solve(p,look):
 hip=torso(p,True);chest=torso(p,False)
 # Remove the per-take sagittal bias in world space before solving local joints.
 a,b={'esperaformacion':(7,25),'escudo':(11,26),'ballesta':(8,19),'vitorear':(-2,13),'huir':(3,8),'arco':(-6,4)}[src]
 hip=Q(X,math.radians(-a))@hip
 chest=Q(X,math.radians(-b))@chest
 diff=p['Hips']-start['Hips']
 pos=origin+V((np.clip(diff.x,-.075,.075),np.clip(diff.y,-.06,.06),np.clip(diff.z,-.12,.025)))
 if src=='huir':
  # First pass Unity skin minima in metres. Preserve both flight phases.
  measured=[.1142,.0727,.0571,.0626,.0691,.0720,.0735,.0815,.0992,.1217,.1645,.2262,.1658,.1272,.1026,.1019,.1177,.1268,.1262,.1214,.1269,.1334,.1612,.1821,.1742]
  j=i%25
  correction=measured[j]-.0015
  if 7<j<14:correction=.080+(.101-.080)*(j-7)/7
  if j>20 or j<2:correction=.1254+(.0556-.1254)*smooth(((j-20)%25)/7)
  pos=V((0,0,p['Hips'].z+.025-correction))
 hips(pos)
 key('Hips',hip);key('Spine',hip.slerp(chest,.43));key('Chest',chest)
 head=look
 if src=='arco':
  # Source helmet turns to screen right and returns after the gesture.
  j=left+i
  w=smooth((j-10)/40)*(1-smooth((j-105)/39))
  head=look.slerp(Q(Z,math.radians(69))@Q(X,math.radians(2)),.94*w)
 elif src=='ballesta':head=Q(X,math.radians(16))@head
 elif src=='huir':head=Q(Z,math.radians(-24))@head
 key('Neck',chest.slerp(head,.55));key('Head',head)
 for side,sign,n in [('L',1,'Left'),('R',-1,'Right')]:
  def limb(a,b):return (p[n+b]-p[n+a]).normalized()
  arm=limb('Arm','ForeArm');fore=limb('ForeArm','Hand')
  # Correct the depth bias against the raised glove in both peaks of the source.
  if src=='vitorear' and side=='R':
   lift=smooth((p['RightHand'].z-p['RightArm'].z+.09)/.34)
   tilt=Q(X,math.radians(-41)*lift)
   arm=tilt@arm;fore=tilt@fore
  # D-155. Match projected limb directions at reference landmarks.
  # Coordinates across the screen, toward camera, up. Keep underlying capture.
  j=left+i
  def fit(keys,weight):

   def unit(a):return V((a[0],-a[1],a[2])).normalized()
   for (u,m,n),(v,o,q) in zip(keys,keys[1:]):
    if j<=v:
     t=smooth((j-u)/(v-u))
     return tuple(raw.lerp(unit(x).lerp(unit(y),t).normalized(),weight).normalized() for raw,x,y in [(arm,m,o),(fore,n,q)])
   return arm,fore
  if src=='arco':
   if side=='R':
    # Wrist and elbow silhouettes, sampled from the 200 px reference strip.
    arm,fore=fit([(0,(-.1,.2,-1),(.2,.8,-.4)),(6,(-.6,.6,-.2),(.35,.25,1)),(11,(-.7,.3,.63),(.65,-.28,.8)),(17,(-.85,.3,.54),(.85,.06,.55)),(21,(-.8,.52,.45),(.95,.1,.25)),(30,(.65,.6,-.55),(.8,.3,-.48)),(39,(.26,.94,.06),(.95,-.14,-.12)),(48,(-.23,.86,.54),(.97,-.18,.14)),(58,(-.32,.81,.56),(.98,-.21,.13)),(92,(-.32,.81,.56),(.98,-.21,.13)),(101,(-.94,.04,.43),(.79,.61,.23)),(120,(-.94,.04,.43),(.79,.61,.23)),(130,(-.86,.31,-.27),(.8,.6,.05)),(141,(-.1,.2,-1),(.2,.8,-.4)),(154,(-.1,.2,-1),(.2,.8,-.4))],.84)
   else:
    arm,fore=fit([(0,(.35,.04,-1),(.79,.62,.06)),(16,(.35,.04,-1),(.79,.62,.06)),(30,(.76,.18,-.67),(.85,.48,-.18)),(40,(1,.14,-.25),(1,.19,-.12)),(50,(1,.15,.28),(1,.23,.30)),(120,(1,.15,.28),(1,.23,.30)),(132,(.72,.1,-.66),(.9,.48,-.05)),(144,(.35,.04,-1),(.79,.62,.06)),(154,(.35,.04,-1),(.79,.62,.06))],.79)
  if src=='ballesta':
   if side=='L':
    arm,fore=fit([(0,(.33,.2,-1),(.63,.75,-.26)),(30,(.53,.28,-1),(.63,.75,-.19)),(58,(.15,.42,-1),(-.12,.98,-.19)),(124,(.15,.42,-1),(-.12,.98,-.19)),(154,(.33,.2,-1),(.63,.75,-.26))],.63)
   else:
    arm,fore=fit([(0,(-.14,.3,-1),(.33,.56,-.74)),(10,(-.14,.3,-1),(.33,.56,-.74)),(21,(.23,.59,-.76),(.91,.39,.25)),(30,(.49,.72,-.49),(.77,.61,-.3)),(45,(.49,.72,-.49),(.77,.61,-.3)),(53,(.23,.65,-.72),(.86,.43,.12)),(62,(-.79,.4,-.45),(.98,.27,.15)),(70,(-.67,.33,-.65),(.67,.46,-.57)),(83,(-.43,.41,-.8),(.95,.34,-.1)),(97,(.23,.69,-.7),(.94,.33,.32)),(126,(.23,.69,-.7),(.94,.33,.32)),(142,(-.14,.3,-1),(.33,.56,-.74)),(154,(-.14,.3,-1),(.33,.56,-.74))],.58)
  if src=='escudo' and side=='L':
   arm,fore=fit([(0,(.17,.23,-1),(-.19,.99,.01)),(10,(.17,.23,-1),(-.19,.99,.01)),(28,(.1,.96,-.18),(-.86,.55,.03)),(110,(.1,.96,-.18),(-.86,.55,.03))],.82)
  if src=='esperaformacion' or (src=='escudo' and side=='R') or (src=='vitorear' and side=='L'):
   arm=arm.lerp(V((sign*.26,0,-1)).normalized(),.28).normalized()
   fore=fore.lerp(V((sign*.21,-.19,-1)).normalized(),.34).normalized()
  if src=='huir':
   fore=(fore+Z*.19).normalized()
   arm=(arm+X*sign*.11).normalized()
  if src=='vitorear' and side=='R':
   lift=smooth((p['RightHand'].z-p['RightArm'].z+.09)/.34)
   arm=arm.lerp(V((-.24,-.24,.94)).normalized(),.45*lift).normalized()
   fore=fore.lerp(V((.28,-.10,.96)).normalized(),.48*lift).normalized()

  ref=chest@F
  bend=fore-arm*fore.dot(arm)
  normal=ref-arm*ref.dot(arm)
  if bend.length<.05:bend=normal
  tangent=bend.normalized().lerp(normal.normalized(),.18).normalized()
  x=sign*arm;z=x.cross(-tangent).normalized()
  upper=M((x,z.cross(x),z)).transposed().to_quaternion()
  angle=arm.angle(fore)
  if angle<math.radians(10):angle=math.radians(5)+angle*.5
  lower=Q(z,-sign*min(angle,math.radians(145)))@upper
  clav=chest@(X*sign)
  key('Shoulder_'+side,clav.rotation_difference(clav.lerp(limb('Shoulder','Arm'),.34))@chest)
  key('UpperArm_'+side,upper);key('LowerArm_'+side,lower);key('Hand_'+side,lower)
  a='UpperLeg_'+side
  o=pos+hip@(P[a].bone.head_local-P['Hips'].bone.head_local)
  if src=='huir':
   for part,u,v in [('UpperLeg','UpLeg','Leg'),('LowerLeg','Leg','Foot'),('Foot','Foot','ToeBase')]:
    key(part+'_'+side,aim(part+'_'+side,limb(u,v)))
  elif task=='009':legik(side,o,V((sign*.186,.02,.1054)),sign)
  else:legik(side,o,anchor[side],sign)
  key('Toes_'+side,rot['Foot_'+side])
plans={'008':[('ArcoTensar','arco',0,64,False),('ArcoApuntar','arco',64,92,True),('ArcoSoltar','arco',92,154,False),('BallestaRecargar','ballesta',0,154,False)],
'009':[('FilaA','esperaformacion',0,73,True),('FilaB','esperaformacion',71,154,True),('FilaC','esperaformacion',0,154,True),('MuroEntrar','escudo',0,33,False),('MuroMantener','escudo',33,110,True),('Vitorear','vitorear',18,114,False),('Huir','huir',118,143,True)]}
for name,src,left,right,loop in plans[task]:
 data=load_take(src);start=take(0)[0]
 rig.animation_data_clear()
 for b in P:b.matrix_basis=M.Identity(4)
 N=right-left;s.frame_start=1;s.frame_end=N+1
 for i in range(N+1):
  frame=i+1;rot={}
  pair=take(left+i)
  if loop:
   width=4 if src=='huir' else min(15,N//3)
   if i>N-width:pair=mix(pair,take(left),smooth((i-N+width)/width))
  if src=='huir' and i>N-4:pair=mix(take(left+i),take(left+i-N),smooth((i-N+4)/4))
  if name=='ArcoSoltar' and i<4:pair=mix(take(64),pair,smooth(i/4))
  solve(*pair)
 act=rig.animation_data.action;act.name='A_Humano_'+name;act.use_fake_user=True
 s.frame_set(1)
 if src in ('huir','vitorear','arco') and name!='ArcoApuntar':
  # Symmetric filtering of arm orientations only. Preserve shared clip boundaries.
  tracks={b.name:[] for b in P if b.name.startswith(('UpperArm_','LowerArm_','Hand_'))}
  for j in range(N+1):
   s.frame_set(j+1)
   for k,qs in tracks.items():qs.append(P[k].rotation_quaternion.copy())
  for k,qs in tracks.items():
   for j,q in enumerate(qs):
    if not loop and j in [0,N]:continue
    def at(m):return qs[m%N if loop else min(N,max(0,m))]
    def mid(t):return at(j-t).slerp(at(j+t),.5)
    v=q.slerp(mid(1),.6).slerp(mid(2),.28).slerp(mid(3),.12)
    if src=='huir':v=v.slerp(mid(4),.15)
    if v.dot(q)<0:v.negate()
    P[k].rotation_quaternion=v;P[k].keyframe_insert('rotation_quaternion',frame=j+1)
  s.frame_set(1)
 write_clip(act,N,loop)
 print('CLIP',name,N)
rig.animation_data.action=bpy.data.actions['A_Humano_'+plans[task][0][0]]
s.frame_end=plans[task][0][3]+1
bpy.ops.wm.save_as_mainfile(filepath=str(d/('T'+task+'.blend')))




