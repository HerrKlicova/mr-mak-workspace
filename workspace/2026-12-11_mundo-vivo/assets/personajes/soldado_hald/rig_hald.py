import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
from mathutils import Matrix
from pathlib import Path
import json
s.render.fps=30
objs=[o for o in s.objects if o.type=='MESH']
report={}
world={o:o.matrix_world.copy() for o in objs}
for o in objs:
 o.parent=None;o.matrix_world=world[o]
 if o not in parts.values():
  o.data.transform(world[o]);o.matrix_world=Matrix.Identity(4)
 m=o.data;b=bmesh.new();b.from_mesh(m)
 raw=sum(e.is_boundary for e in b.edges)
 bmesh.ops.remove_doubles(b,verts=list(b.verts),dist=.000001)
 report[o.name]=[len(m.loop_triangles),raw,sum(e.is_boundary for e in b.edges),sum(len(e.link_faces)>2 for e in b.edges),sum(f.calc_area()<1e-10 for f in b.faces),o.active_material.name]
 b.free()
bpy.ops.object.select_all(action='DESELECT')
arm=bpy.data.armatures.new('Humano')
rig=bpy.data.objects.new('Humano',arm);s.collection.objects.link(rig)
bpy.context.view_layer.objects.active=rig;rig.select_set(True)
arm.display_type='OCTAHEDRAL'
bpy.ops.object.mode_set(mode='EDIT')
def bone(name,p,q,parent=None):
 b=arm.edit_bones.new(name);b.head=p;b.tail=q
 if parent:b.parent=arm.edit_bones[parent]
 if name.startswith('Socket') or name=='Root':b.use_deform=False
bone('Root',(0,0,0),(0,0,.13))
prev='Root'
for n,a,b in [('Hips',.94,1.08),('Spine',1.08,1.24),('Chest',1.24,1.49),('Neck',1.49,1.59),('Head',1.59,1.81)]:
 bone(n,(0,0,a),(0,0,b),prev);prev=n
for side,d in [('L',1),('R',-1)]:
 prev='Chest'
 for n,i,j in [('Shoulder',.046,.263),('UpperArm',.263,.568),('LowerArm',.568,.824),('Hand',.824,.964)]:
  bone(n+'_'+side,(d*i,0,1.407),(d*j,0,1.407),prev);prev=n+'_'+side
 prev='Hips'
 points=[(.111,.008,.94),(.154,-.008,.535),(.165,.033,.104),(.178,-.107,.046),(.182,-.164,.043)]
 for n,a,b in zip(['UpperLeg','LowerLeg','Foot','Toes'],points,points[1:]):
  bone(n+'_'+side,(d*a[0],*a[1:]),(d*b[0],*b[1:]),prev);prev=n+'_'+side
bone('Socket_Arma_R',(-.898,-.013,1.39),(-.898,-.09,1.39),'Hand_R')
for side,d in [('L',1),('R',-1)]:
 bone('DYN_Bolsa_'+side,(.205*d,-.1,1.142),(.209*d,-.115,1.026),'Hips')
 bone('DYN_Faldon_'+side,(.214*d,-.094,1.037),(.235*d,-.116,.867),'DYN_Bolsa_'+side)
bone('DYN_Farol',(-.194,-.163,1.127),(-.244,-.22,.82),'Hips')
bone('DYN_Bufanda',(0,0,1.565),(0,-.153,1.49),'Chest')
for tag,x,y in [('F',0,-.163),('L',.206,.012),('R',-.206,.012)]:
 prev='Hips'
 for i,z in enumerate([1.04,.84,.64]):
  n='DYN_Tabardo_'+tag+'_%02d'%(i+1)
  bone(n,(x,y,z),(x,y,z-.2),prev);prev=n
bpy.ops.object.mode_set(mode='OBJECT')
def smooth(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def chain(t,names,bounds):
 for i,(mid,r) in enumerate(bounds):
  if t<mid+r:
   a=smooth((t-mid+r)/(2*r));return {names[i]:1-a,names[i+1]:a}
 return {names[-1]:1}
def weights(k,co):
 x,y,z=co;u=abs(x);side='_L' if x>=0 else '_R'
 if k=='Cabeza':return {'Head':1}
 if k=='Bufanda':
  f=smooth((-y-.06)/.1)*smooth((1.58-z)/.08)
  return {'Chest':1-f,'DYN_Bufanda':f}
 if k=='Tabardo':
  f=smooth((-y-.055)/.105)
  w={}
  for tag,val in [('F',f),(side[-1],1-f)]:
   for n,a in chain(-z,['Hips']+['DYN_Tabardo_'+tag+'_%02d'%j for j in (1,2,3)],[(-1,.068),(-.84,.085),(-.64,.09)]).items():w[n]=w.get(n,0)+val*a
  follow=.79*smooth((1.02-z)/.29)*smooth(u/.105)*smooth((.08-y)/.16)
  w={n:a*(1-follow) for n,a in w.items()}
  w['UpperLeg'+side]=follow
  w=dict(sorted(w.items(),key=lambda i:-i[1])[:4])
  return {n:a/sum(w.values()) for n,a in w.items()}
 if k=='Cinturon':
  a=smooth((u-.125)/.065)*smooth((1.158-z)/.067)
  b=smooth((1.044-z)/.067)
  return {'Hips':1-a,'DYN_Bolsa'+side:a*(1-b),'DYN_Faldon'+side:a*b}
 if k=='Waist lining':return {'Hips':1}
 if k=='Torso' and z>1.3 and u>.226:
  return chain(u,['Chest','Shoulder'+side,'UpperArm'+side],[(.265,.039),(.38,.057)])
 if k=='Brazos' or (k=='Cuerpo' and u>.222 and z>1.25):
  return chain(u,['Chest']+[n+side for n in ('Shoulder','UpperArm','LowerArm','Hand')],[(.205,.034),(.268,.047),(.568,.078),(.824,.047)])
 if k in ['Botas','Piernas'] or (k=='Cuerpo' and z<1.006):
  return chain(-z,['Hips']+[n+side for n in ('UpperLeg','LowerLeg','Foot')],[(-.94,.062),(-.535,.067),(-.117,.054)])
 if k in ['Cuerpo','Torso']:return chain(z,['Hips','Spine','Chest','Neck','Head'],[(1.09,.075),(1.24,.073),(1.503,.028),(1.57,.026)])
 return {'DYN_Farol':1}
for o in objs:
 k=next((k for k,a in parts.items() if a==o),o.name)
 for v in o.data.vertices:
  p=o.data.shape_keys.key_blocks[1].data[v.index].co if k=='Cuerpo' else v.co
  w=weights(k,p)
  for n,a in w.items():
   if a>1e-7:(o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([v.index],a,'REPLACE')
  vals=[g.weight for g in v.groups if o.vertex_groups[g.group].name in arm.bones]
  assert len(vals)<=4 and abs(sum(vals)-1)<1e-5
 o.parent=rig
 mod=o.modifiers.new('Humano','ARMATURE');mod.object=rig

s.frame_start=1;s.frame_end=61
def pose(frame,angles):
 s.frame_set(frame)
 for pb in rig.pose.bones:
  if pb.name.startswith(('DYN','Socket')):continue
  pb.rotation_mode='QUATERNION'
  axis,deg=angles.get(pb.name,('X',0))
  q=pb.bone.matrix_local.to_quaternion()
  pb.rotation_quaternion=q.inverted() @ Matrix.Rotation(math.radians(deg),3,axis).to_quaternion() @ q
  pb.keyframe_insert(data_path='rotation_quaternion',frame=frame)
rest={'UpperArm_L':('Y',68),'UpperArm_R':('Y',-68),'Shoulder_L':('Y',10),'Shoulder_R':('Y',-10)}
pose(1,{})
pose(16,rest)
pose(31,{**rest,'UpperArm_R':('Y',-55),'UpperLeg_L':('X',-33),'LowerLeg_L':('X',52),'UpperLeg_R':('X',11),'LowerArm_R':('Z',76),'LowerArm_L':('Z',-39),'Head':('Z',20)})
pose(46,{'UpperArm_L':('Y',-32),'UpperArm_R':('Y',-52),'LowerArm_R':('Z',94),'Chest':('Z',-16),'UpperLeg_R':('X',-48),'LowerLeg_R':('X',84)})
pose(61,{})
rig.animation_data.action.name='QA_Hald_Flex_30fps'
s.frame_set(1)
s.render.resolution_x=s.render.resolution_y=560
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active;space.shading.type='SOLID';space.shading.color_type='TEXTURE'
  space.region_3d.view_location=(0,0,.94);space.region_3d.view_distance=3.1
  space.region_3d.view_rotation=(Vector((0,0,.94))-Vector((0,-5,.94))).to_track_quat('-Z','Y')
  space.region_3d.view_perspective='ORTHO'
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Hald_Rig.blend'))
Path('rig_report.json').write_text(json.dumps(dict(metrics=report,bones={b.name:b.parent.name if b.parent else None for b in arm.bones}),indent=2))
for f,loc in [(16,(0,-5,1.1)),(31,(-3,-4,1.18)),(46,(3,4,1.4)),(45,(-3,-4,1.2)),(24,(4,-1,1.1))]:
 s.frame_set(f)
 cam=s.camera;cam.location=loc;cam.rotation_euler=(Vector((0,0,.94))-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=2.1
 s.render.filepath=os.path.abspath('rig%d.png'%f)
 bpy.ops.render.render(write_still=True)
