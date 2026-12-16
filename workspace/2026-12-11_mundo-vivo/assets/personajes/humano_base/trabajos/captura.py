"""M6 work video staging. Blender 5.2 --background --python captura.py -- [Talar ...]"""
import bpy,sys,math
from mathutils import Vector as V,Matrix as M
from pathlib import Path
P=Path(__file__).parent
ops=bpy.ops
jobs=['Talar','Labrar','Martillear','Cargar','Recoger','Comer','Dormir']
def mat(name,c):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
 sh=m.node_tree.nodes.get('Principled BSDF');sh.inputs['Base Color'].default_value=(*c,1)
 return m
def finish(m,name):
 o=bpy.context.object;o.data.materials.append(m);o.name=name
 return o
def box(p,d,m,name='Timber',bevel=.008):
 ops.mesh.primitive_cube_add(size=1,location=p);o=finish(m,name);o.dimensions=d;ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mod=o.modifiers.new('Edges','BEVEL');mod.width=bevel;mod.segments=2
 return o
def beam(a,b,r,m,name='Pole',r2=None):
 a,b=V(a),V(b);u=b-a
 ops.mesh.primitive_cone_add(vertices=24,radius1=r,radius2=r2 or r,depth=u.length,location=(a+b)*.5)
 o=finish(m,name);o.rotation_euler=u.to_track_quat('Z','Y').to_euler();return o
def ell(p,d,m,name):
 ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,location=p);o=finish(m,name);o.scale=d;ops.object.shade_smooth();return o
def ring(p,r,t,m):
 ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=32,minor_segments=8,location=p);return finish(m,'Rim')
def aim(name,target):
 b=B[name];v=V(target)-b.head
 b.matrix=M.Translation(b.head)@((b.tail-b.head).rotation_difference(v).to_matrix().to_4x4())@b.matrix.to_3x3().to_4x4()
 update()
def chain(n1,n2,target,pole):
 a=B[n1].head.copy();d=V(target)-a;u=d.normalized()
 x,y=B[n1].length,B[n2].length
 l=min(x+y-.001,d.length);s=(x*x-y*y+l*l)/(2*l)
 q=V(pole)-a;h=(q-u*q.dot(u)).normalized()
 aim(n1,a+u*s+h*math.sqrt(max(0,x*x-s*s)));aim(n2,target)
def pose(job):
 sit=job=='Comer';sleep=job=='Dormir'
 hip=.565 if sit else (.895 if sleep else .918)
 b=B['Hips'];b.matrix=M.Translation((0,0,hip-.94))@b.matrix;update()
 lean={'Labrar':18,'Recoger':16,'Talar':7,'Comer':9,'Dormir':8,'Cargar':-5}.get(job,4)
 aim('Spine',(0,-math.tan(math.radians(lean)),hip+1))
 aim('Neck',B['Neck'].head+V((0,-.24 if job in ('Comer','Labrar','Recoger') else 0,1)))
 targets={
 'Talar':[(.055,-.466,1.335),(-.132,-.316,1.085)],
 'Labrar':[(.085,-.646,.982),(-.125,-.382,1.256)],
 'Martillear':[(.24,-.482,1.034),(-.218,-.393,1.37)],
 'Cargar':[(.217,-.37,1.048),(-.217,-.37,1.048)],
 'Recoger':[(.237,-.36,.826),(-.255,-.47,.868)],
 'Comer':[(.114,-.434,.8),(-.171,-.439,.927)],
 'Dormir':[(.164,-.16,1.706),(-.033,-.44,1.344)]}
 if sleep:
  aim('Shoulder_L',(.17,-.164,1.43))
  aim('Neck',B['Neck'].head+V((.28,-.12,1)))
 for i,side in enumerate(('L','R')):
  s=1-i*2
  ankle=(s*.161,-.456,.104) if sit else ((-.018 if i else .119),.095 if i else .065,.206 if i else .199) if sleep else (s*.181,.035-s*(.11 if job!='Cargar' else .145),.104)
  chain('UpperLeg_'+side,'LowerLeg_'+side,ankle,(s*.105 if sleep else s*.185,-1,.49))
  foot=B['Foot_'+side]
  foot.matrix=M.Translation(foot.head)@M.Rotation(-.112,4,'X')@foot.bone.matrix_local.to_3x3().to_4x4()
  update()
  a=V(targets[job][i]);dir=V((-s*.46,-.85,.08)).normalized()
  if job=='Recoger':dir=V((0,-.48,-.88))
  if job=='Cargar':dir=V((-s*.85,-.46,.22))
  if sleep:dir=V((0,.89,.45)) if i==0 else V((0,-.34,.94))
  grip=job in ('Talar','Labrar') or (job in ('Martillear','Comer') and i==1)
  support=job=='Cargar' or (job=='Comer' and not i)
  if job=='Comer' and not i:dir=V((-.93,-.362,.045)).normalized()
  wrist=a-dir*.086
  if grip:
   axis=(V(targets[job][0])-V(targets[job][1])).normalized()
   if job=='Martillear':axis=V((0,-.19,.982))
   if job=='Comer':axis=V((1,-.08,-.06)).normalized()
   if job=='Labrar':axis=-axis
   dir=(dir-axis*axis.dot(dir)).normalized()
   back=(dir*s).cross(-axis).normalized()
   wrist=a-dir*.076+back*.032
  pole=(.155,-.7,1.54) if i==0 else (-.34,-.38,.96)
  chain('UpperArm_'+side,'LowerArm_'+side,wrist,pole if sleep else (s*.53,.18,hip-.21))
  if grip or support:
   if support:
    axis=(dir*s).cross(V((0,0,-1))).normalized()
    back=(dir*s).cross(-axis).normalized()
   h=B['Hand_'+side];lower=B['LowerArm_'+side]
   wanted=M((dir*s,-axis,back)).transposed().to_4x4()@h.bone.matrix_local.to_3x3().to_4x4()
   diff=lower.matrix.to_quaternion().inverted()@wanted.to_quaternion()
   lower.matrix=lower.matrix@M.Rotation(diff.to_swing_twist('Y')[1]*.83,4,'Y')
   update()
   h.matrix=M.Translation(h.head)@wanted
   update()
   hand=bpy.data.objects['Humano_Hand_'+side]
   hand.data.shape_keys.key_blocks['Support' if support else 'Spoon' if job=='Comer' else 'Handle'].value=1
  else:aim('Hand_'+side,a+dir*.1)
 if sleep:
  r.rotation_euler=(0,math.pi/2,math.pi/2);update()
  dg=bpy.context.evaluated_depsgraph_get()
  lo=min((o.matrix_world@v.co).z for o in bpy.context.scene.objects if o.type=='MESH' for v in o.evaluated_get(dg).data.vertices)
  r.location.z=.204;update()
 else:
  dg=bpy.context.evaluated_depsgraph_get()
  feet=[o.evaluated_get(dg) for o in bpy.context.scene.objects if '_Foot_' in o.name]
  r.location.z-=min((o.matrix_world@v.co).z for o in feet for v in o.data.vertices);update()
 return [V(x) for x in targets[job]]
def objects(j,L,R):
 if j=='Dormir':
  ell((-.027,1.657,.023),(.244,.237,.086),cloth,'Pillow')
  box((.09,.98,-.049),(1.12,2.04,.126),cloth,'Mat',.04)
 if j in ('Talar','Labrar','Martillear'):
  u=(L-R).normalized() if j!='Martillear' else V((0,-.19,.982))
  top=L+u*(.235 if j=='Talar' else .46) if j!='Martillear' else R+u*.285
  beam(R-u*(.14 if j!='Labrar' else .29),top,.023,wood,'Handle')
  head=box(top,(.065,.205,.088),iron,'Tool');head.rotation_euler=u.to_track_quat('Z','Y').to_euler()
  if j=='Talar':
   box(top+V((0,-.105,0)),(.043,.082,.177),iron,'Wedge').rotation_euler=head.rotation_euler
   beam((0,-1.03,0),(0,-1.03,1.58),.165,bark,'Log',.138)
   beam((0,-1.03,1.58),(0,-1.03,1.586),.135,wood)
   for i in range(13):
    a=math.tau*i/13;x,y=.16*math.cos(a),.16*math.sin(a)
    beam((x,-1.03+y,.01),(x*.85,-1.03+y*.85,1.57),.013,wood if i%4==0 else bark)
  if j=='Labrar':
   box(top+V((0,.028,-.081)),(.181,.032,.176),iron,'Hoe').rotation_euler.x=.62
   for i in range(5):ell((.08*(i-2),-1.08,.005),(.113,.24,.034),soil,'Soil')
  if j=='Martillear':
   box((0,-.706,.56),(.15,.16,1.12),bark);box((0,-.706,1.18),(.86,.21,.138),wood)
   beam((-.205,-.7,1.248),(-.205,-.7,1.287),.008,iron)
 if j=='Cargar':
  ell((0,-.324,1.235),(.325,.192,.217),cloth,'Sack')
  for x in (-.16,.16):
   o=ring((x,-.324,1.235),.195,.012,bark);o.rotation_euler.y=math.pi/2;o.scale.x=1.04;o.scale.y=.886
 if j=='Recoger':
  p=(.438,-.29);beam((*p,.002),(*p,.304),.145,wood,'Basket',.21)
  for i in range(15):ring((*p,.019+i*.02),.15+i*.0044,.011,bark if i%4==0 else cloth)
  beam((*p,.304),(*p,.306),.193,bark)
  for i in range(4):ell((-.28+.105*i,-.41,.054),(.052,.05,.058),red,'Fruit')
 if j=='Comer':
  box((0,.014,.417),(.96,.37,.066),wood)
  for x in [-.37,.37]:box((x,0,.209),(.077,.29,.416),bark)
  p=(.082,-.443);beam((*p,.8),(*p,.92),.06,wood,'Bowl',.141);ring((*p,.92),.136,.008,bark)
  beam((*p,.921),(*p,.922),.118,soil)
  beam(R+V((-.085,0,.024)),(-.005,-.458,.932),.009,wood,'Spoon')
  ell((-.005,-.458,.932),(.039,.023,.012),wood,'Spoon')
def studio(j):
 sc=bpy.context.scene
 box((0,0,-.05),(100,100,.1),mat('Backdrop',(.31,.38,.43)),'Floor',0)
 sc.world=bpy.data.worlds.new('Studio');sc.world.color=(.5,.55,.63)
 for p,power,size in [((-3,-4,5),550,4),((3,-1,3),220,3),((1,3,4),380,2)]:
  ops.object.light_add(type='AREA',location=p);o=bpy.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(V((0,0,1))-V(p)).to_track_quat('-Z','Y').to_euler()
 sleep=j=='Dormir';sit=j=='Comer'
 if sleep:sc.world.color=(.64,.58,.52)
 center=V((0,.9,.26)) if sleep else V((0,-.33,.704 if sit else .923))
 offset=V((4,.62,1.93)) if sleep else V((-4,-3.15,1.02 if not sit else 1.41))
 if j=='Labrar':center.z-=.054
 ops.object.camera_add(location=center+offset);o=bpy.context.object;sc.camera=o;o.rotation_euler=(-offset).to_track_quat('-Z','Y').to_euler();o.data.type='ORTHO';o.data.ortho_scale=2.86 if sleep else 2.98 if sit else 3.99 if j=='Talar' else 3.73
 sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3
 sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG';sc.render.filepath=str(P/(j+'.png'))
 sc.render.film_transparent=False;sc.view_settings.view_transform='AgX'
 sc.render.image_settings.color_mode='RGB'
 sc.render.use_file_extension=True;sc.render.use_stamp=False
 bpy.context.preferences.filepaths.save_version=0
 ops.wm.save_as_mainfile(filepath=str(P/(j+'.blend')),relative_remap=True)
 ops.render.render(write_still=True)
for job in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []) or jobs:
 ops.wm.open_mainfile(filepath=str(P.parent/'Humano_Modular.blend'))
 r=bpy.data.objects['Humano'];B=r.pose.bones;update=bpy.context.view_layer.update
 wood=mat('Oak',(.36,.16,.053));bark=mat('Bark',(.139,.061,.022));iron=mat('Iron',(.084,.103,.124));cloth=mat('Hemp',(.51,.32,.134));soil=mat('Earth',(.102,.054,.03));red=mat('Apple',(.47,.055,.021))
 objects(job,*pose(job));studio(job)
