import bpy,math,sys,json,os,numpy as np
from pathlib import Path
from mathutils import Vector as V,Quaternion as Q,Matrix
from math import radians as rad,sin,cos
p=Path(__file__).parent
bpy.ops.wm.open_mainfile(filepath=str(p.parent.parent/'Humano_Modular.blend'))
sc=bpy.context.scene
o=bpy.data.objects['Humano_Hand_R'];fore=bpy.data.objects['Humano_Forearm_R'];rig=o.parent
rig.animation_data_clear();rig.data.animation_data_clear()
for bone in rig.pose.bones:bone.matrix_basis=Matrix.Identity(4)
for ob in list(sc.objects):
 if ob.type in ('MESH','CAMERA','LIGHT'):ob.hide_render=ob not in (o,fore)
for ob in [o,fore]:
 ob.hide_set(False);ob.hide_render=False
for key in list(o.data.shape_keys.key_blocks)[::-1]:o.shape_key_remove(key)
d=np.load(p/'hand.npz');a=d['v'];e=d['e']
def split(mask):
 free=set(np.where(mask)[0]);out=[]
 while free:
  g={free.pop()}
  while True:
   t={j for i,j in e if i in g}|{i for i,j in e if j in g}
   n=t&free
   if not n:break
   g|=n;free-=n
  out.append(list(g))
 return sorted(out,key=lambda k:a[k,1].mean())
groups=split(a[:,0]>894)[-4:]+split(a[:,0]>850)[:1]
def S(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def loc(x,y,z):return V((-float(x)*.001,float(y)*.001,1.407+float(z)*.001))
def local(v):return np.array([-v[0]*1000,v[1]*1000,(v[2]-1.407)*1000])
cfg=json.loads((p/'hand.json').read_text())
names=list(cfg['digits'])
def palm(x,y,z):
 fac=S((x-720)/100)
 return np.array([x,y*(1-.29*fac)-8*fac,z*(1-.24*fac)])
for v in fore.data.vertices:v.co=loc(*palm(*local(v.co)))
for v in o.data.vertices:
 x,y,z=a[v.index];pt=palm(x,y,z)
 for k,g in enumerate(groups):
  if v.index not in g:continue
  spec=cfg['digits'][names[k]]
  bx,by,bz=spec['base'];lx=sum(spec['length'])
  if k==4:
   t=(x-838)/60
   to=np.array([bx+lx*t,by+(y-(-52-22*t))*.76,bz+(z+17+11*t)*.78])
   fac=S((x-849)/19)
  else:
   t=(x-bx)/(spec['end']-bx)
   y0,y1,z0,z1=spec['from']
   to=np.array([bx+t*lx,by+(y-(y0+(y1-y0)*t))*.82,bz+(z-(z0+(z1-z0)*t))*.84])
   fac=S((x-894)/20)
  if k<4:
   pip=bx+spec['length'][0];dip=pip+spec['length'][1]
   bulge=math.exp(-((to[0]-pip)/6)**2)+.55*math.exp(-((to[0]-dip)/4)**2)
   to[1]+=(to[1]-by)*.07*bulge
   if to[2]>bz:to[2]+=1.7*bulge
  else:
   to[1]=by+1.12*(to[1]-by)
   if to[2]>bz:to[2]+=1.4*math.exp(-((to[0]-bx-60)/8)**2)
  pt=pt*(1-fac)+to*fac
 v.co=loc(*pt)
bpy.ops.object.select_all(action='DESELECT')
rig.hide_set(False);rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
chains=[]
for k,name in enumerate(names):
 spec=cfg['digits'][name];x,y,z=spec['base'];parent=rig.data.edit_bones['Hand_R'];bones=[]
 if k<4:
  b=rig.data.edit_bones.new(name+'_Metacarpal_R');b.parent=parent;b.head=loc(830,y*.75,z);b.tail=loc(x,y,z);b.align_roll(V((0,0,1)));parent=b;bones.append(b.name)
 for j,L in enumerate(spec['length']):
  b=rig.data.edit_bones.new(name+'_'+str(j+1)+'_R');b.head=loc(x,y,z);x+=L;b.tail=loc(x,y,z);b.parent=parent;b.use_connect=j>0 or k<4;b.align_roll(V((0,0,1)));parent=b;bones.append(b.name)
 chains.append(bones)
bpy.ops.object.mode_set(mode='OBJECT')
for chain in chains:
 for name in chain:o.vertex_groups.new(name=name)
for v in o.data.vertices:
 x,y,z=a[v.index]
 if x<=835:continue
 k=next((k for k,g in enumerate(groups) if v.index in g),None)
 if k==None:
  if y< -43 and z< -5:k=4
  else:k=min(range(4),key=lambda l:abs(v.co.y*1000-cfg['digits'][names[l]]['base'][1]))
 spec=cfg['digits'][names[k]];bx,by,bz=spec['base'];x1=-v.co.x*1000
 bounds=np.cumsum([bx]+spec['length'][:-1]).tolist()
 if k!=4:bounds=[850]+bounds
 else:bounds[0]=850
 weights={'Hand_R':1.}
 for j,(b,bound) in enumerate(zip(chains[k],bounds)):
  width=([15,12,10] if k==4 else [15,15,12,10])[j]
  w=S(.5+(x1-bound)/(2*width))
  weights={k:v*(1-w) for k,v in weights.items()};weights[b]=w
 for g in list(v.groups):o.vertex_groups[g.group].remove([v.index])
 for name,wt in weights.items():
  if wt>1e-6:o.vertex_groups[name].add([v.index],wt,'REPLACE')
# Support rings isolated by the thumb weights, so cuts cannot reach the index.
import bmesh
thumb_ids=[o.vertex_groups[n].index for n in chains[4]]
bm=bmesh.new();bm.from_mesh(o.data);layer=bm.verts.layers.deform.active
for x0 in (.871,.876,.881,.905,.909,.911,.913,.917):
 thumb={v for v in bm.verts if sum(v[layer].get(i,0) for i in thumb_ids)>.55}
 edges={ed for ed in bm.edges if all(v in thumb for v in ed.verts)}
 faces={face for face in bm.faces if all(ed in edges for ed in face.edges)}
 bmesh.ops.bisect_plane(bm,geom=list(thumb|edges|faces),plane_co=(-x0,0,0),plane_no=(1,0,0),dist=.000001)
for v in bm.verts:
 if sum(v[layer].get(i,0) for i in thumb_ids)<.95:continue
 x,y,z=local(v.co)
 if x<866:continue
 def G(b,h):return math.exp(-((x-b)/h)**2)
 bulge=G(876,5)*1.25+G(911,4.7)*1.6
 y-=bulge*S((-y-32)/7)
 y-=(G(876,2)+G(911,2.4))*S((y+32)/6)*.58
 if x>914:
  y-=S((x-914)/5)*S((938-x)/6)*(.9 if y<-32 else 0)
 v.co=loc(x,y,z)
 w1=S((x-864)/24);w2=S((x-899)/24)
 v[layer].clear()
 for i,wt in zip(thumb_ids,[1-w1,w1*(1-w2),w2]):
  if wt>1e-6:v[layer][i]=wt
for passno in range(2):
 temp={}
 for v in bm.verts:
  if v.co.x>-.891 or sum(v[layer].get(i,0) for i in thumb_ids)<.95:continue
  nb=[ed.other_vert(v).co for ed in v.link_edges]
  if not nb:continue
  k=.5 if v.co.y>-.032 else .25
  d=sum(nb,V((0,0,0)))/len(nb)-v.co
  temp[v]=v.co+V((d.x*.24,d.y,d.z))*k
 for v,pos in temp.items():v.co=pos
bm.to_mesh(o.data);bm.free();o.data.update()
o.modifiers[0].use_deform_preserve_volume=True
for k in range(4):
 for j,name in enumerate(chains[k][1:]):
  b=rig.pose.bones[name];b.rotation_mode='XYZ'
  c=b.constraints.new('LIMIT_ROTATION');c.owner_space='LOCAL';c.use_limit_x=True;c.min_x=-rad(cfg['digits'][names[k]]['max'][j]);c.max_x=0
  c.use_limit_y=True;c.min_y=c.max_y=0;c.use_limit_z=True;c.min_z=-rad(9 if j==0 else 0);c.max_z=-c.min_z
import bmesh
upper=bpy.data.objects['Humano_Arm_R'];upper.hide_set(False);upper.hide_render=False
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);fore.select_set(True);upper.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.join()
bm=bmesh.new();bm.from_mesh(o.data)
bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if min(abs(v.co.x+.824),abs(v.co.x+.568))<.00001],dist=.00001)
bm.to_mesh(o.data);bm.free();o.data.update()
for ob in (o,):
 for tri in ob.data.polygons:tri.use_smooth=True
sub=o.modifiers.new('Surface','SUBSURF');sub.levels=1;sub.render_levels=1;sub.boundary_smooth='PRESERVE_CORNERS'
def thumb_pose(dirs):
 # Build the opposition frame at the base. Both downstream bones share one flexion plane.
 a,b,c=[V((-v[0],v[1],v[2])).normalized() for v in dirs]
 axis=a.cross(c).normalized()
 x=-a;z=-axis;y=z.cross(x).normalized()
 rot=Matrix((x,y,z)).transposed().to_quaternion()
 basis=rig.data.bones[chains[4][0]].matrix_local.to_quaternion()
 proximal=math.atan2(axis.dot(a.cross(b)),a.dot(b))
 distal=a.angle(c)-proximal
 return [basis.inverted()@rot@basis,Q((0,0,-1),proximal),Q((0,0,-1),distal)]
def pose(t,key):
 for k,name in enumerate(names[:4]):
  spec=cfg['digits'][name];vals=spec[key]
  for j,bn in enumerate(chains[k]):
   b=rig.pose.bones[bn];b.rotation_mode='XYZ'
   b.rotation_euler=(-rad(vals[j]),0,rad(vals[4] if j==1 else 0))
   b.keyframe_insert('rotation_euler',frame=t,group=name)
 for q,bn in zip(thumb_pose(cfg['thumb'][key]),chains[4]):
  b=rig.pose.bones[bn];b.rotation_mode='QUATERNION';b.rotation_quaternion=q;b.keyframe_insert('rotation_quaternion',frame=t,group='Thumb')
for t,key in [(1,'relax'),(27,'relax'),(56,'fist'),(90,'fist'),(122,'open'),(155,'open'),(190,'grip'),(274,'grip')]:
 for q,bn in zip(thumb_pose(cfg['thumb'][key]),chains[4]):
  b=rig.pose.bones[bn];b.rotation_mode='QUATERNION'
  if b.rotation_quaternion.dot(q)<0:q.negate()
  b.rotation_quaternion=q;b.keyframe_insert('rotation_quaternion',frame=t,group='Thumb')
for k,name in enumerate(names[:4]):
 for j,bn in enumerate(chains[k]):
  b=rig.pose.bones[bn];vals=cfg['digits'][name]
  for t,key in [(1,'relax'),(22-k,'relax'),(50-k,'fist'),(90+k,'fist'),(123+k,'open'),(149-k,'open'),(181-k,'grip'),(274,'grip')]:
   v=vals[key];b.rotation_euler=(-rad(v[j]),0,rad(v[4] if j==1 else 0))
   b.keyframe_insert('rotation_euler',frame=t,group=name)
rig.animation_data.action.name='Right hand | Rest - Fist - Hammer'
sc.render.fps=30;sc.frame_start=1;sc.frame_end=274
for frame,title in [(1,'Relaxed'),(54,'Fist'),(125,'Release'),(152,'Handle seated'),(185,'Grip')]:sc.timeline_markers.new(title,frame=frame)
sc.frame_set(185);bpy.context.view_layer.update()
for k,c in enumerate(chains):
 print('DIGIT',names[k],[local(rig.pose.bones[b].tail).round(1).tolist() for b in c])
bpy.ops.import_scene.fbx(filepath=cfg['tool'])
tool=bpy.data.objects['Martillo']
print('TOOL',tool.matrix_world,[(i.name) for i in tool.data.materials])
for v in tool.data.vertices:v.co=tool.matrix_world@v.co
tool.matrix_world=Matrix.Identity(4)
vv=np.array([v.co[:] for v in tool.data.vertices]);print('TOOL RANGE',vv.min(0),vv.max(0))
radius=cfg['radius']
for v in tool.data.vertices:
 v.co.x-=.002
 if v.co.z<.20 or (abs(v.co.z-.285)<.001 and math.hypot(v.co.x,v.co.y)<.024):
  v.co.x*=radius/23;v.co.y*=radius/23
tool.rotation_euler=(rad(90),0,0)
cx,cy,cz=cfg['handle']
for frame,dz in [(1,-238),(115,-238),(152,0),(274,0)]:
 tool.location=loc(cx,cy,cz+dz);tool.keyframe_insert('location',frame=frame)
def material(obj,idx,col,rough=.58,metal=0):
 m=obj.data.materials[idx];m.use_nodes=True;nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 if bs==None:bs=nt.nodes.new('ShaderNodeBsdfPrincipled');nt.links.new(bs.outputs[0],nt.nodes.get('Material Output').inputs[0])
 for inp in bs.inputs:
  for link in list(inp.links):nt.links.remove(link)
 bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 noise=nt.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=7 if idx==0 else 28
 tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=(5,5,.5) if not idx else (1,1,1)
 nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],noise.inputs[0])
 ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(*[x*.38 for x in col],1);ramp.color_ramp.elements[1].color=(*[x*1.5 for x in col],1)
 nt.links.new(noise.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bs.inputs['Base Color'])
material(tool,0,(.33,.129,.045));material(tool,1,(.175,.19,.207),.37,.78)
sc.world=bpy.data.worlds.new('Studio');sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.045,.06,.085,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.55
def light(pos,power,size,rgb):
 bpy.ops.object.light_add(type='AREA',location=pos);ob=bpy.context.object;ob.data.energy=power;ob.data.shape='DISK';ob.data.size=size;ob.data.color=rgb
 ob.rotation_euler=(loc(885,0,-25)-ob.location).to_track_quat('-Z','Y').to_euler()
light((-1.4,-.48,1.02),10,.47,(1,.85,.7));light((-.75,.45,1.76),14,.42,(.8,.87,1));light((-.6,.2,.9),5,.38,(.91,.95,1));light((-.9,-.6,1.72),5,.6,(1,.95,.9))
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.clip_start=.01;cam.data.clip_end=8
def camera(pos,scale,target=(885,0,-20)):
 c=loc(*target);cam.location=c+V(pos).normalized()*.74;cam.data.ortho_scale=scale
 up=V((0,0,1));z=(cam.location-c).normalized();right=up.cross(z).normalized();y=z.cross(right)
 cam.rotation_euler=Matrix((right,y,z)).transposed().to_euler()
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.get_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
sc.cycles.device='GPU'
sc.render.resolution_percentage=100;sc.render.resolution_x=576;sc.render.resolution_y=432
sc.render.image_settings.file_format='PNG';sc.render.film_transparent=False
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
def measure(f):
 sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);mesh=ev.to_mesh()
 pts=np.array([local(v.co) for v in mesh.vertices]);dist=np.hypot(pts[:,0]-cx,pts[:,2]-cz)-radius
 if f==185:
  for k,chain in enumerate(chains):
   sel=[v.index for v in mesh.vertices if sum(j.weight for j in v.groups if o.vertex_groups[j.group].name in chain[-3:])>.5]
   print('CLEAR',names[k],pts[sel].min(0).round(),pts[sel].max(0).round(),dist[sel].min().round(1),pts[sel[np.argmin(dist[sel])]].round(1),sum(dist[sel]<-1))
  print('WORST',dist.min(),pts[np.argmin(dist)])
 ev.to_mesh_clear()
measure(190)
bpy.context.preferences.filepaths.save_version=0
camera((-1,-.8,-.52),.262)
from mathutils.bvhtree import BVHTree
import itertools
act=rig.animation_data.action
for key,f in [('fist',70),('grip',190)]:
 rig.animation_data.action=act;sc.frame_set(f);rig.animation_data.action=None
 best=1e6
 for num,(i,j,k) in enumerate(itertools.product(range(4),range(5),range(4))):
  dirs=[[25,-13+i,-23],[28,4+j,-18+j],[21,15,k*2]] if f==70 else [[19+i*.55,-9,-31],[27,4,-22],[24,12+j,-6+2*k]]
  for q,bn in zip(thumb_pose(dirs),chains[4]):rig.pose.bones[bn].rotation_quaternion=q
  bpy.context.view_layer.update()
  ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh()
  pts=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',pts)
  pts=pts.reshape(-1,3)*[-1000,1000,1000]-[0,0,1407]
  if not num:
   tags=[g.name for g in o.vertex_groups]
   sel=np.array([tags[max(v.groups,key=lambda j:j.weight).group] for v in mesh.vertices])
   thumb=set(np.where(np.char.startswith(sel,'Thumb'))[0]);idx=set(np.where(np.char.startswith(sel,'Index'))[0])
   polys=[t.vertices[:] for t in mesh.polygons]
   ti=BVHTree.FromPolygons(pts,[q for q in polys if all(v in idx for v in q)])
   tp=[q for q in polys if all(v in thumb for v in q)]
  sep=min(ti.find_nearest(pts[v])[3] for v in np.where(sel=='Thumb_3_R')[0])
  dd=(np.hypot(pts[list(thumb),0]-cx,pts[list(thumb),2]-cz)-radius).min() if f!=70 else 0
  tt=BVHTree.FromPolygons(pts,tp)
  score=abs(sep-.30)+abs(dd-.38)
  if score<best and not ti.overlap(tt) and dd>=0:
   best=score;print('CAND',f,dirs,round(sep,2),round(dd,2))
  ev.to_mesh_clear()

