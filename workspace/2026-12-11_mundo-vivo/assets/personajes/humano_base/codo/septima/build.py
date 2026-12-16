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
base=loc(*cfg['digits']['Thumb']['base'])
spread=Q((0,0,1),rad(41))@Q((0,1,0),rad(-20))
for name in chains[4]:
 b=rig.data.edit_bones[name];b.use_connect=False
for name in chains[4]:
 b=rig.data.edit_bones[name];b.head=base+spread@(b.head-base);b.tail=base+spread@(b.tail-base);b.align_roll(spread@V((0,0,1)))
for name in chains[4][1:]:rig.data.edit_bones[name].use_connect=True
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
import bmesh
base=loc(*cfg['digits']['Thumb']['base'])
spread=Q((0,0,1),rad(41))@Q((0,1,0),rad(-20))
thumb_ids=[o.vertex_groups[n].index for n in chains[4]]
palm_id=o.vertex_groups['Hand_R'].index
bm=bmesh.new();bm.from_mesh(o.data);layer=bm.verts.layers.deform.active
tag=bm.verts.layers.float.new('rings');bm.verts.ensure_lookup_table()
prior=[bm.verts[i] for i in [131,132,133,156,134,141,142,149,140,139,138,155]]
bmesh.ops.delete(bm,geom=[bm.verts[v] for v in groups[4]],context='VERTS')
bm.verts.index_update();initial=list(bm.verts)
assert all(any(v in ed.verts and ed.is_boundary for ed in prior[j-1].link_edges) for j,v in enumerate(prior))
rings=[];edge0=prior
def blend(v,t,baseweight):
 v[layer].clear()
 w1=S((t-31)/24);w2=S((t-64)/20)
 for idx,w in zip([palm_id]+thumb_ids,[1-baseweight,baseweight*(1-w1),baseweight*w1*(1-w2),baseweight*w2]):
  if w>1e-6:v[layer][idx]=w
def section(t,depth,width,ofs,j):
 a=math.pi*(j-.65)/6;side=cos(a);h=sin(a)
 flat=side**.79 if side>0 else side
 return base+spread@V((-t,-depth*flat+ofs,-width*h))*.001
for j,v in enumerate(prior):
 v.co=v.co.lerp(section(16,16,16,1,j),.16)
 blend(v,15,.12)
# Cross-sections in millimetres. Broad thenar transition, knuckle, crease, pad and nail bed.
for t,depth,width,ofs in [(22,17,17,3),(29,15.4,15,2.4),(36,13.3,13.5,1.3),(41,12.8,13,.4),(44,12.45,12.65,.3),(47,11.6,12,.5),(52,10.8,11.8,.9),(58,10.3,11.2,1.1),(64,9.95,10.9,.85),(69,10.4,11.2,.35),(72,10.75,11.4,.15),(74,10.5,11.2,.2),(76,9.85,10.9,.4),(79,9.5,10.45,.65),(82,9.75,10.35,1.25),(87,9.95,10.3,1.9),(91,9.2,9.7,2.1),(94,7.8,8.4,2.1),(96,5.75,6.6,1.85),(97.6,3,3.8,1.5)]:
 ring=[]
 for j in range(12):
  v=bm.verts.new(section(t,depth,width,ofs,j))
  blend(v,t,S((t-4)/32));ring.append(v)
 for j in range(12):
  bm.faces.new([prior[j-1],prior[j],ring[j],ring[j-1]])
 rings.append(ring);prior=ring
bm.faces.new(prior)
for _ in range(6):
 bmesh.ops.smooth_vert(bm,verts=edge0+rings[0]+rings[1],factor=.57,use_axis_x=True,use_axis_y=True,use_axis_z=True)
for j in range(12):
 u=math.pi*(j-.65)/6
 web=max(0,-math.cos(u)*.72-math.sin(u)*.69)**2
 for k,ring in enumerate([edge0,rings[0],rings[1],rings[2]]):
  v=ring[j];v.co+=V((-.009,.004,-.001))*web*[.2,.65,.8,.42][k]
  blend(v,[15,22,29,36][k],[.11,.34,.69,.97][k]*(1-.55*web))
bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
for j in range(12):
 u=math.pi*(j-.65)/6
 web=max(0,-math.cos(u)*.6-math.sin(u)*.8)**2
 for k,ring in enumerate(rings[:6]):
  v=ring[j]
  influence=web*[.48,.76,.53,.27,.11,.025][k]
  v.co=v.co.lerp(loc(877,-30,-7),influence)
  blend(v,[22,29,36,41,44,47][k],[.35,.67,.91,.98,1,1][k]*(1-.90*influence))
for _ in range(3):
 bmesh.ops.smooth_vert(bm,verts=edge0+rings[0]+rings[1]+rings[2]+rings[3],factor=.45,use_axis_x=True,use_axis_y=True,use_axis_z=True)
# Move the palm side of the web together with the thumb root.
bm.verts.index_update();bm.verts.ensure_lookup_table()
for id,x,y,z in [(95,868,-39,-9),(86,853,-42,2),(88,854,-34,-16),(97,856,-35,-6),(96,865,-33,-3),(91,874,-33,-2),(92,866,-32,7),(93,867,-24,-10),(99,855,-25,-14),(89,845,-30,-16),(76,879,-32,-1),(79,878,-24,-7),(75,885,-32,-1)]:
 v=initial[id]
 v.co=loc(x,y,z);blend(v,16,0)
for k in range(4):
 for j in [7,8,9]:
  v=rings[k][j]
  v.co=v.co.lerp(loc(869-2*k,-39-1.6*k,-11-4*k),(.54 if j==8 else .22)*(1-.18*k))
for _ in range(4):
 bmesh.ops.smooth_vert(bm,verts=[r[j] for r in rings[:4] for j in range(6,11)]+[initial[xx] for xx in (95,86,88,97)],factor=.57,use_axis_x=True,use_axis_y=True,use_axis_z=True)
for ii,arr in enumerate(rings):
 for jj,v in enumerate(arr):v[tag]=ii*12+jj+1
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
 return [basis.inverted()@rot@spread.inverted()@basis,Q((0,0,-1),proximal),Q((0,0,-1),distal)]
def pose(t,key):
 for k,name in enumerate(names[:4]):
  spec=cfg['digits'][name];vals=spec[key]
  for j,bn in enumerate(chains[k]):
   b=rig.pose.bones[bn];b.rotation_mode='XYZ'
   b.rotation_euler=(-rad(vals[j]),0,rad(vals[4] if j==1 else 0))
   b.keyframe_insert('rotation_euler',frame=t,group=name)
 for q,bn in zip(thumb_pose(cfg['thumb'][key]),chains[4]):
  b=rig.pose.bones[bn];b.rotation_mode='QUATERNION';b.rotation_quaternion=q;b.keyframe_insert('rotation_quaternion',frame=t,group='Thumb')
for t,key in [(1,'relax'),(27,'relax'),(56,'fist'),(90,'fist'),(122,'open'),(144,'ready'),(155,'ready'),(190,'grip'),(274,'grip')]:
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
# Rest-space detail stays attached to the distal phalanges.
attr=o.data.attributes.new('Plate','FLOAT','POINT')
crease=o.data.attributes.new('Fold','FLOAT','POINT')
attr=o.data.attributes['Plate']
for vert in o.data.vertices:
 x,y,z=local(vert.co)
 if any(o.vertex_groups[g.group].name in chains[4] and g.weight>.1 for g in vert.groups):
  t,u,h=spread.inverted()@(vert.co-base)*1000
  t=-t
  attr.data[vert.index].value=S((-u-1)/5)*max(0,1.6-abs((t-87)/8)**3-abs(h/7.7)**3)
  crease.data[vert.index].value=.52*math.exp(-((t-74)/2.4)**2)+.32*math.exp(-((t-44)/3)**2)
  continue
 if x<866:continue
 for j,chain in enumerate(chains):
  if not any(o.vertex_groups[g.group].name in chain[-3:] and g.weight>.2 for g in vert.groups):continue
  spec=cfg['digits'][names[j]];bx,by,bz=spec['base'];end=bx+sum(spec['length'])
  dist=(z-bz if j<4 else by-y)
  side=(y-by if j<4 else z-bz+1)
  width=[6.4,6.6,6.2,5.6,7.3][j]
  u=(x-end+10)/7;v=side/width
  if dist>1:attr.data[vert.index].value=max(0,1.65-(abs(u)**3+abs(v)**3)**.5)*S((dist-1)/3)
  for bend in [bx+spec['length'][0],end-spec['length'][-1]]:
   fac=math.exp(-((x-bend)/3.2)**2)
   crease.data[vert.index].value=max(crease.data[vert.index].value,fac)
  break
thumbmask=o.data.attributes.new('ThumbSkin','FLOAT','POINT')
for v in o.data.vertices:
 thumbmask.data[v.index].value=min(1,sum(g.weight for g in v.groups if o.vertex_groups[g.group].name in chains[4])*4)
mat=o.data.materials[0]
nt=mat.node_tree;bs=nt.nodes.get('Principled BSDF');base=bs.inputs['Base Color'].links[0].from_socket
def apply_tint(src,name,mode,col,lo,hi,strength):
 nd=nt.nodes.new('ShaderNodeAttribute');nd.attribute_name=name
 ramp=nt.nodes.new('ShaderNodeMapRange');ramp.inputs['From Min'].default_value=lo;ramp.inputs['From Max'].default_value=hi;ramp.inputs['To Max'].default_value=strength
 nt.links.new(nd.outputs['Fac'],ramp.inputs[0])
 mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type=mode
 nt.links.new(ramp.outputs[0],mix.inputs[0]);nt.links.new(src,mix.inputs[1]);mix.inputs[2].default_value=(*col,1)
 return mix.outputs[0]
color=apply_tint(base,'ThumbSkin','MIX',(.59,.31,.173),.0,.95,1)
color=apply_tint(color,'Fold','MULTIPLY',(.72,.5,.4),.15,.85,.39)
color=apply_tint(color,'Plate','MIX',(.68,.365,.255),.36,.63,.64)
nt.links.new(color,bs.inputs['Base Color'])

# Rotate the forearm around the wrist while keeping the grasp stable.
bpy.context.view_layer.update()
hw=rig.pose.bones['Hand_R'];old=hw.matrix.copy()
lb=rig.pose.bones['LowerArm_R']
turn=Matrix.Translation(hw.head)@Matrix.Rotation(rad(12),4,'Z')@Matrix.Translation(-hw.head)
lb.matrix=turn@lb.matrix
bpy.context.view_layer.update()
hw.matrix=old;bpy.context.view_layer.update()
sc.render.fps=30;sc.frame_start=1;sc.frame_end=274
for frame,title in [(1,'Relaxed'),(54,'Fist'),(125,'Release'),(152,'Handle seated'),(185,'Grip')]:sc.timeline_markers.new(title,frame=frame)
sc.frame_set(185);bpy.context.view_layer.update()
for k,c in enumerate(chains):
 print('DIGIT',names[k],[local(rig.pose.bones[b].tail).round(1).tolist() for b in c])
bpy.ops.import_scene.fbx(filepath=str(p/cfg['tool']))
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
for frame,dx,dy,dz in [(1,318,114,-405),(108,318,114,-405),(138,53,45,-96),(146,29,8,-25),(152,0,0,0),(274,0,0,0)]:
 tool.location=loc(cx+dx,cy+dy,cz+dz);tool.keyframe_insert('location',frame=frame)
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
 if f==190:
  for k,chain in enumerate(chains):
   sel=[v.index for v in mesh.vertices if sum(j.weight for j in v.groups if o.vertex_groups[j.group].name in chain[-3:])>.5]
   print('CLEAR',names[k],pts[sel].min(0).round(),pts[sel].max(0).round(),dist[sel].min().round(1),pts[sel[np.argmin(dist[sel])]].round(1),sum(dist[sel]<-1))
  print('WORST',dist.min(),pts[np.argmin(dist)])
 ev.to_mesh_clear()
measure(190)
bpy.context.preferences.filepaths.save_version=0
camera((-1,-.8,-.52),.262)
# Camera arc follows the changing pose. The last beat reveals the original hammer head.
sc.render.resolution_x=1024;sc.render.resolution_y=720;sc.render.fps=30
sc.cycles.samples=12;sc.cycles.use_adaptive_sampling=False;sc.cycles.denoiser='OPTIX';sc.render.use_persistent_data=True
sc.render.filepath='//frames/hand_'
cam.rotation_mode='QUATERNION'
def shot(t,pos,scale,target,tilt):
 c=loc(*target);cam.location=c+V(pos).normalized()*.74;cam.data.ortho_scale=scale
 up=V((0,0,1));z=(cam.location-c).normalized();right=up.cross(z).normalized();y=z.cross(right)
 rot=Matrix((right,y,z)).transposed().to_quaternion()@Q((0,0,1),rad(tilt))
 if rot.dot(cam.rotation_quaternion)<0:rot.negate()
 cam.rotation_quaternion=rot;cam.keyframe_insert('location',frame=t);cam.keyframe_insert('rotation_quaternion',frame=t);cam.data.keyframe_insert('ortho_scale',frame=t)
for args in [(1,(-.63,-1,.45),.272,(898,-5,-19),-14),(26,(-.82,-1,.04),.264,(899,-4,-20),-14),(55,(-1,-.85,-.56),.224,(882,-2,-22),-10),(86,(-.69,-.61,-1),.221,(882,0,-22),0),(118,(-.69,-.65,-.54),.296,(899,-9,-30),4),(151,(-.83,-.55,-.48),.288,(901,-6,-32),4),(190,(-1,-.76,-.77),.242,(883,-6,-30),0),(214,(-.48,-.58,-1.1),.259,(887,-5,-30),-8),(238,(-.33,-.74,-1),.316,(886,-26,-25),5),(265,(-.38,-.7,-.94),.616,(891,-64,-34),12),(274,(-.38,-.7,-.94),.616,(891,-64,-34),12)]:shot(*args)
# Explicit stops around thumb pose range in local coordinates.
for bname in chains[4]:
 b=rig.pose.bones[bname]
 eulers=[thumb_pose(cfg['thumb'][k])[chains[4].index(bname)].to_euler('XYZ') for k in ('open','relax','fist','grip','ready')]
 c=b.constraints.new('LIMIT_ROTATION');c.owner_space='LOCAL'
 for j,axis in enumerate('xyz'):
  setattr(c,'use_limit_'+axis,True);setattr(c,'min_'+axis,min(v[j] for v in eulers)-rad(6));setattr(c,'max_'+axis,max(v[j] for v in eulers)+rad(6))
 if bname!=chains[4][0]:
  c.min_x=c.max_x=c.min_y=c.max_y=0
  c.min_z=-rad(65 if bname==chains[4][1] else 78);c.max_z=0
for ob in sc.objects:
 if ob.hide_render:ob.hide_set(True)
for t,z in [(1,-.60),(96,-.60),(122,0),(274,0)]:
 tool.delta_location.z=z;tool.keyframe_insert('delta_location',frame=t)
sc.frame_set(190);bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Hand-V7.blend'))
if '--test' in sys.argv:
 sc.render.resolution_percentage=60
 for i in [30,104,121,131,138,143,150,180]:
  sc.frame_set(i);sc.render.filepath=str(p/f'view{i}.png');bpy.ops.render.render(write_still=True)
if '--qa' in sys.argv:
 exec((p/'validate.py').read_text())
