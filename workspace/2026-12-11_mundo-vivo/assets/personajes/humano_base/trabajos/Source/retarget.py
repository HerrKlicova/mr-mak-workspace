"""Blender 5.2. Retarget the seven RGBMoCap takes with fixed grips and stance contacts."""
import bpy,sys,math,json,uuid
from pathlib import Path
from mathutils import Vector as V, Matrix as M,Quaternion as Q
from math import sin,cos,pi
P=Path(__file__).parent;src=P.parent
args=sys.argv[sys.argv.index('--')+1:];game=Path(args[0]);out=game/'Assets/unity-ready/humano_base/Trabajos'
out.mkdir(parents=True,exist_ok=True)
ops=bpy.ops
X=V((1,0,0));Y=V((0,1,0));Z=V((0,0,1));F=-Y
# start on FlowHMR's 30 Hz clock, intervals, impact on local 30 Hz clock
timing={'Talar':(0,79,44),'Labrar':(0,80,13),'Martillear':(0,26,5),'Cargar':(40,38,None),'Recoger':(0,78,None),'Comer':(0,73,None),'Dormir':(16,126,None)}
def smooth(t):return max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def clamp(t,a,b):return max(a,min(b,t))
def curve(t,pts):
 for (a,x),(b,y) in zip(pts,pts[1:]):
  if t<=b:return x+(y-x)*smooth((t-a)/(b-a))
 return pts[-1][1]
def axis(k):return (B[k].bone.tail_local-B[k].bone.head_local).normalized()
def bend(k,dir):return axis(k).rotation_difference(dir.normalized())
def basis(x,z):
 z=z.normalized();y=z.cross(x).normalized();return M((y.cross(z),y,z)).transposed().to_quaternion()
def torso(p,h):
 return basis(p['LeftUpLeg']-p['RightUpLeg'],p['Spine1']-p['Hips']) if h else basis(p['LeftArm']-p['RightArm'],p['Neck']-p['Spine1'])
def key(k,q):
 b=B[k];bind=b.bone.matrix_local.to_quaternion();parent=R.get(b.parent.name,Q()) if b.parent else Q()
 local=bind.inverted()@parent.inverted()@q@bind
 if local.dot(b.rotation_quaternion)<0:local.negate()
 b.rotation_mode='QUATERNION';b.rotation_quaternion=local;b.keyframe_insert('rotation_quaternion',frame=frame);R[k]=q
def ik(a,b,p,q,pole,hand=None):
 d=q-p;n=d.normalized();l1=B[a].length;l2=B[b].length;l=clamp(d.length,abs(l1-l2)+.002,l1+l2-.001)
 h=(l*l+l1*l1-l2*l2)/(2*l);v=pole-p;mid=p+n*h+(v-n*v.dot(n)).normalized()*math.sqrt(max(0,l1*l1-h*h))
 u=bend(a,mid-p);v=bend(b,p+n*l-mid)
 if hand:
  # Transfer palm roll to the forearm instead of collapsing the wrist.
  twist=(v.inverted()@hand).to_swing_twist('X')[1]*axis(b).x
  ref=rolls.get(b,twist)
  twist+=round((ref-twist)/(2*pi))*2*pi;rolls[b]=twist
  v=v@Q(axis(b),twist*.73)
 key(a,u);key(b,v)
 return max(0,d.length-l)
def readtake(job):
 js=json.loads((P/job.lower()/'Work_flowhmr.json').read_text())
 a=V(js[0]['LeftArm'])-V(js[0]['RightArm'])
 if job=='Cargar':
  d=V(js[-1]['Hips'])-V(js[0]['Hips']);a=V((-d.y,d.x,0))
 angle=-math.atan2(a.y,a.x);turn=M.Rotation(angle,3,'Z')
 return [{k:turn@V(v) for k,v in row.items()} for row in js]
def smoothpose(t):
 return {k:sum((data[clamp(t+i,0,len(data)-1)][k]*w for i,w in [(-2,.07),(-1,.22),(0,.42),(1,.22),(2,.07)]),V()) for k in data[0]}
def pose(i):
 global frame,R
 frame=i+1;R={};u=i/N;phase=2*pi*u
 p=smoothpose(start+i);w=smooth(i/5)*smooth((N-i)/7)
 delta=(p['Hips']-rest['Hips'])*w
 hip=torso(p,True)@torso(rest,True).inverted();chest=torso(p,False)@torso(rest,False).inverted()
 pos=pos0+V((clamp(delta.x*.6,-.082,.082),clamp(delta.y*.45,-.08,.08),clamp(delta.z*.83,-.44,.012)))
 hip=Q().slerp(hip,.66*w);chest=Q().slerp(chest,.79*w)
 stride=V()
 if job=='Cargar':
  stride=F*(distance*u)
  pos=V((.029*cos(phase-pi*.47),0,.891+clamp(delta.z,-.016,.031)))+stride
 if job=='Recoger':
  load=curve(u,[(0,0),(.27,1),(.38,.93),(.63,.28),(.9,0),(1,0)])
  pos.z=.894-.421*load+clamp(delta.z+.421*load,-.018,.018)
  pos.y=.105*load;chest=chest.slerp(Q(X,1.04*load),.62*load)
 if job=='Comer':pos=pos0.copy();hip=Q()
 if job=='Dormir':
  pulse=sin(phase)+.15*sin(phase*2)
  hip=Q();chest=Q(X,.211+.011*pulse)@Q(Y,clamp(delta.z,-.003,.003))
  pos=pos0+Z*.004
 if job not in ('Comer','Dormir','Cargar'):
  for side in 'LR':
   off=(hip@base['Hips'])@(B['UpperLeg_'+side].bone.head_local-B['Hips'].bone.head_local)
   ankle=anchors['Foot_'+side]+ground
   dv=ankle-pos-off;dv.z=0
   pos.z=min(pos.z,ankle.z-off.z+math.sqrt(max(.01,.834**2-dv.length_squared)))
 key('Hips',hip@base['Hips'])
 fix=floor[i] if job=='Cargar' else .003 if job!='Dormir' else 0
 b=B['Hips'];b.location=b.bone.matrix_local.to_3x3().inverted()@(pos+Z*fix-b.bone.head_local);b.keyframe_insert('location',frame=frame)
 key('Spine',hip.slerp(chest,.54)@base['Spine']);key('Chest',chest@base['Chest'])
 neck=chest.slerp(Q(),.33)
 if job=='Dormir':neck=Q(X,-.32)
 if job=='Comer':neck=Q(X,.13*sin(pi*u)**2)@neck
 key('Neck',neck@base['Neck']);key('Head',neck@base['Head'])
 for side,sign,lab in [('L',1,'Left'),('R',-1,'Right')]:
  a='UpperLeg_'+side;b='LowerLeg_'+side;ft='Foot_'+side
  if job in ('Comer','Dormir'):
   for name in (a,b,ft):key(name,Q(X,-.025 if job=='Dormir' and side=='L' else 0)@base[name])
  else:
   root=pos+R['Hips']@(B[a].bone.head_local-B['Hips'].bone.head_local)
   target=anchors[ft]+ground;toe=Q()
   if job=='Cargar':
    v=(u+(0 if sign==1 else .5))%1
    # Ground interval then swing, fitted to the measured 38-frame gait.
    z=curve(v,[(0,0),(.495,0),(.66,.122),(.78,.087),(.95,.004),(1,0)])
    y=distance*(v-.25-smooth((v-.495)/.505))
    target=stride+V((sign*.126,y+.016,.078+z))
    toe=Q(X,curve(v,[(0,0),(.45,0),(.63,.49),(.82,.05),(.94,-.09),(1,0)]))
   ik(a,b,root,target,pos+V((sign*.152,-1,-.38)))
   key(ft,toe@base[ft])
  key('Toes_'+side,R[ft])
  adjust=Q(Y,-.143) if job=='Dormir' and sign>0 else Q()
  key('Shoulder_'+side,adjust@chest@base['Shoulder_'+side])
 spine=pos+R['Hips']@(B['Spine'].bone.head_local-B['Hips'].bone.head_local)
 chestpos=spine+R['Spine']@(B['Chest'].bone.head_local-B['Spine'].bone.head_local)
 # Measured motion is projected onto a single rigid object transform for both hands.
 def diff(side,part):
  return (p[side+part]-p['Hips']-rest[side+part]+rest['Hips'])*w
 mid=(diff('Left','Hand')+diff('Right','Hand'))*.5
 requests=[]
 pivot=(anchors['Hand_L']+anchors['Hand_R'])*.5
 for side,sign,lab in [('L',1,'Left'),('R',-1,'Right')]:
  a='UpperArm_'+side;b='LowerArm_'+side;hand='Hand_'+side
  shoulder=chestpos+R['Chest']@(B[a].bone.head_local-B['Chest'].bone.head_local)
  wrist=anchors[hand].copy();q=base[hand]
  pole=shoulder+V((sign*.325,.115,-.295))+.45*diff(lab,'ForeArm')
  if job=='Dormir':
   for k in (a,b,hand):key(k,(Q(X,-.14)@Q(Y,.072 if k==a else 0) if sign>0 else chest)@base[k])
   continue
  if job=='Talar':
   # Reference frames 24–32 overhead, 35 contact, 52 recovery.
   rot=Q(Z,curve(u,[(0,0),(.15,-.98),(.32,-.72),(.45,-.12),(.557,.10),(.72,.04),(1,0)]))@Q(X,curve(u,[(0,0),(.11,-1.54),(.29,-.77),(.44,-.58),(.557,.24),(.77,-.06),(1,0)]))
   center=pivot+mid*.68+delta*.22
   guide=curve(u,[(0,pivot),(.115,V((-.24,-.362,.96))),(.34,V((-.246,-.293,1.681))),(.435,V((-.076,-.286,1.746))),(.557,V((.018,-.53,1.193))),(.69,V((.016,-.506,1.178))),(1,pivot)])
   center=guide.lerp(center,.26*w);wrist=center+rot@(wrist-pivot);q=rot@q
   pole.z+=.38*sin(min(1,u/.56)*pi)
  elif job=='Labrar':
   press=curve(u,[(0,0),(.16,1),(.49,.97),(.68,.28),(.86,0),(1,0)])
   rot=Q(X,.50*press)@Q(Z,-.13*press)
   wrist=pivot+rot@(wrist-pivot)+V((mid.x*.36,mid.y*.58-.096*press,-.314*press+mid.z*.31))
   q=rot@q
  elif job=='Martillear' and sign<0:
   hit=curve(u,[(0,0),(.192,1),(.31,.89),(.5,.53),(.735,.02),(1,0)])
   rot=Q(X,1.47*hit)
   wrist=V((-.218,-.393,1.37))+rot@(wrist-V((-.218,-.393,1.37)))+V((.01,-.05,-.083))*hit+diff(lab,'Hand')*.13
   q=rot@q
  elif job=='Cargar':
   wrist+=pos-pos0+mid*.14
  elif job=='Recoger':
   wrist+=pos-pos0+diff(lab,'Hand')*.74
   if sign<0:
    guide=curve(u,[(0,anchors[hand]),(.297,V((-.166,-.324,.152))),(.359,V((-.16,-.334,.171))),(.54,V((.064,-.335,.679))),(.67,V((.334,-.287,.572))),(.79,V((.192,-.294,.732))),(1,anchors[hand])])
    touch=curve(u,[(0,0),(.275,1),(.32,1),(.52,0),(.67,0),(1,0)])
    wrist=wrist.lerp(guide,.89*w)+V((-.022,-.067,-.067))*touch
    grasp=curve(u,[(0,0),(.245,0),(.32,1),(.582,1),(.67,0),(1,0)])
    shape=bpy.data.objects['Humano_Hand_R'].data.shape_keys.key_blocks['Pickup'];shape.value=grasp;shape.keyframe_insert('value',frame=frame)
  elif job=='Comer':
   lift=curve(u,[(0,0),(.13,.21),(.31,1),(.48,.965),(.77,0),(1,0)])
   wrist+=diff(lab,'Hand')*.26
   if sign<0:
    wrist+=V((-.016,.213,.206))*lift
    q=Q(Z,.21*lift)@Q(Y,-.16*lift)@q
   else:wrist+=V((0,.047,.107))*lift
  requests.append((a,b,shoulder,wrist,pole,q,hand))
 shift=V()
 if job in ('Talar','Labrar','Cargar'):
  for _ in range(6):
   for a,b,shoulder,wrist,pole,q,hand in requests:
    dv=wrist+shift-shoulder
    if dv.length>.556:shift-=dv.normalized()*(dv.length-.556)
 for a,b,shoulder,wrist,pole,q,hand in requests:
  ik(a,b,shoulder,wrist+shift,pole,q);key(hand,q)
def select(items):
 ops.object.select_all(action='DESELECT')
 for o in items:o.select_set(True)
 bpy.context.view_layer.objects.active=items[0]
def exportfbx(path,anim):
 ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'ARMATURE'} if anim else {'MESH'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=anim,bake_anim_use_all_actions=False,bake_anim_use_nla_strips=False,bake_anim_simplify_factor=0,add_leaf_bones=False,path_mode='STRIP')
def prop(n,side,parts):
 objs=[o for o in s.objects if o.type=='MESH' and o.name.split('.')[0] in parts]
 if not objs:raise ValueError(n)
 select(objs);ops.object.convert(target='MESH');ops.object.join()
 o=bpy.context.object;o.name=n
 if n=='Azada':
  axis=V((.21,-.264,-.274)).normalized()
  for v in o.data.vertices:
   p=o.matrix_world@v.co
   if (p-V((.085,-.646,.982))).dot(axis)>.228:
    v.co+=o.matrix_world.to_3x3().inverted()@(axis*.17)
  for patch in [a for a in s.objects if a.name.startswith('Soil')]:
   patch.location+=V((.339,.38,0))
 if side:
  k='Hand_'+side;sign=1 if side=='L' else -1
  pivot=anchors[k]+base[k]@V((sign*.074,0,-.032))
  y=base[k]@F;z=base[k]@Z
  transform=M.Translation(pivot)@M((y.cross(z),-z,y)).transposed().to_4x4()
 else:transform=M.Translation((.438,-.29,0))
 o.data.transform(transform.inverted()@o.matrix_world);o.matrix_world=M.Identity(4)
 select([o]);exportfbx(out/(n+'.fbx'),False)
 o.matrix_world=transform
 if side:
  o.parent=r;o.parent_type='BONE';o.parent_bone=k
  b=B[k];o.matrix_parent_inverse=(M.Translation(b.tail)@b.matrix.to_3x3().to_4x4()).inverted()
 return o
def preview(tag):
 select([r]+[o for o in s.objects if o.type=='MESH' and o.name!='Floor'])
 s.frame_set(1)
 ops.export_scene.gltf(filepath=str(src/(tag+'_'+name+'.glb')),use_selection=True,export_animations=True,export_animation_mode='SCENE',export_force_sampling=True,export_frame_range=True,export_image_format='JPEG',export_jpeg_quality=85)
for job in args[1:] or timing:
 if not (P/job.lower()/'Work_flowhmr.json').exists():continue
 ops.wm.open_mainfile(filepath=str(src/(job+'.blend')));bpy.context.preferences.filepaths.save_version=0
 s=bpy.context.scene;r=bpy.data.objects['Humano'];B=r.pose.bones
 name='Trabajo_'+job
 start,N,hit=timing[job];data=readtake(job);rest=smoothpose(start);distance=1.219
 s.render.fps=30;s.render.fps_base=1;s.frame_start=1;s.frame_end=N+1
 s.frame_set(1);bpy.context.view_layer.update()
 anchors={b.name:b.head.copy() for b in B}
 base={b.name:b.matrix.to_quaternion()@b.bone.matrix_local.to_quaternion().inverted() for b in B}
 ground=r.location.copy();pos0=anchors['Hips']+ground
 if job=='Dormir':
  world=r.matrix_world.copy()
  for k in base:base[k]=world.to_quaternion()@base[k]
  pos0=world@anchors['Hips']
 r.matrix_world=M.Identity(4);r.animation_data_clear()
 if job=='Talar':prop('Hacha','R',['Handle','Tool','Wedge'])
 if job=='Labrar':prop('Azada','R',['Handle','Tool','Hoe'])
 if job in ('Talar','Labrar'):
  # Match the physical distance between the two socket centres in the video rig.
  gripR=anchors['Hand_R']+base['Hand_R']@V((-.074,0,-.032))
  gripAxis=base['Hand_R']@F
  anchors['Hand_L']=gripR+gripAxis*(.346 if job=='Talar' else -.435)-base['Hand_L']@V((.074,0,-.032))
 if job=='Martillear':prop('Martillo','R',['Handle','Tool'])
 if job=='Cargar':prop('Fardo','R',['Sack','Rim'])
 if job=='Recoger':prop('Cesto',None,['Basket','Rim','Pole'])
 if job=='Comer':
  prop('Cuchara','R',['Spoon']);prop('Cuenco','L',['Bowl','Rim','Pole'])
 floor=json.loads((P/'floor.json').read_text())
 rolls={}
 for i in range(N+1):pose(i)
 r.animation_data.action.name=name
 s.frame_set(1);select([r])
 exportfbx(out/(name+'.fbx'),True)
 meta=(game/'Assets/unity-ready/soldado_hald/Animaciones/A_Humano_GuardiaAdelante.fbx.meta').read_text()
 meta=meta.replace('560bad70f4dc2a04ab514f3f17b34949',uuid.uuid5(uuid.NAMESPACE_URL,'mundo-vivo/trabajos/'+name).hex).replace('A_Humano_GuardiaAdelante',name).replace('lastFrame: 45','lastFrame: '+str(N+1))
 meta=meta.replace('cad992dec97ead346b1db48a70a20317','f544b17a1cfcf5840bff4bf101d96606')
 if job=='Cargar':meta=meta.replace('loopBlendPositionXZ: 1','loopBlendPositionXZ: 0')
 (out/(name+'.fbx.meta')).write_text(meta)
 if job=='Recoger':
  fruit=bpy.data.objects['Fruit.001']
  home=fruit.location.copy();release=None
  for i in range(N+1):
   s.frame_set(i+1)
   b=B['Hand_R']
   center=b.matrix@b.bone.matrix_local.inverted()@V((-.898,0,1.359))
   if i<=50:
    fruit.location=home.lerp(center,smooth((i-19)/4));release=fruit.location.copy()
   else:
    t=(i-50)/30
    fruit.location=release.lerp(V((.438,-.29,release.z)),min(1,t/.27))
    fruit.location.z=max(.215,release.z-4.905*t*t)
   fruit.keyframe_insert('location',frame=i+1)
  s.frame_set(1)
 ops.wm.save_as_mainfile(filepath=str(P/(name+'.blend')))
 print('TAKE',name,N,flush=True)
 preview('Humano')
 with bpy.data.libraries.load(str(src.parent/'Humana_Modular.blend')) as (old,new):
  new.objects=[n for n in old.objects if n.startswith('Humana_')]
 for o in new.objects:
  s.collection.objects.link(o);o.parent=r
  for mod in o.modifiers:
   if mod.type=='ARMATURE':mod.object=r
  twin=bpy.data.objects[o.name.replace('Humana_','Humano_')]
  if o.data.shape_keys:
   for b in o.data.shape_keys.key_blocks[1:]:b.value=twin.data.shape_keys.key_blocks[b.name].value
   if twin.data.shape_keys.animation_data:o.data.shape_keys.animation_data_create().action=twin.data.shape_keys.animation_data.action
  bpy.data.objects.remove(twin,do_unlink=True)
 preview('Humana')
 print('DONE',name,flush=True)
