import bpy,bmesh,math,sys,os
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin,sqrt
root=Path(__file__).resolve().parent
os.chdir(root)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.import_scene.gltf(filepath=str(root.parents[2]/'sources/T013-ventana/decoded.glb'))
src=bpy.context.object
mat=src.data.materials[0];mat.name='Hald_Window'
im=next(n.image for n in mat.node_tree.nodes if n.type=='TEX_IMAGE')
im.pack()
def islands(b):
 un=set(b.verts)
 while un:
  a=un.pop();s={a};q=[a]
  while q:
   v=q.pop()
   for e in v.link_edges:
    u=e.other_vert(v)
    if u in un:q.append(u);s.add(u);un.remove(u)
  yield s
def span(s):
 return [(min(v.co[k] for v in s),max(v.co[k] for v in s)) for k in range(3)]
def fit(x,a,b,c,d):return c+max(0,min(1,(x-a)/(b-a)))*(d-c)
def obj(b,name,material,origin):
 mesh=bpy.data.meshes.new(name);b.to_mesh(mesh);mesh.update();b.free()
 o=bpy.data.objects.new(name,mesh);bpy.context.collection.objects.link(o);o.location=origin;mesh.materials.append(material)
 if name!="Pared":mesh.materials.append(iron)
 return o
def select(obs):
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 bpy.context.view_layer.objects.active=obs[0]
def export(obs,name):
 select(obs)
 bpy.ops.export_scene.fbx(filepath=str(root/(name+'.fbx')),use_selection=True,object_types={'MESH'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,path_mode='STRIP')
def addbox(b,lo,hi,uv):
 vs=bmesh.ops.create_cube(b,size=1)['verts']
 for v in vs:
  v.co=V([lo[i] if v.co[i]<0 else hi[i] for i in range(3)])
 for v in vs:
  for l in v.link_loops:l[uv].uv=wood
exec((root/'hinge.py').read_text())
exec((root/'forged.py').read_text())
obs=[]
for side,name in [(0,'Marco'),(1,'Postigo_L'),(-1,'Postigo_R')]:
 b=bmesh.new();b.from_mesh(src.data);bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=.00001)
 uv=b.loops.layers.uv.active
 groups=list(islands(b));keep=set()
 for s in groups:
  (a,A),(h,H),(z,Z)=span(s);mid=(h+H)/2
  if a>.03 and .27<abs(mid)<.32 and .09<Z-z<.13:
   metal=next(iter(next(iter(s)).link_loops))[uv].uv.copy()
   continue
  frame=H-h>.6 or abs(mid)>.33
  if (0 if frame else (1 if mid<0 else -1))!=side:continue
  keep.update(s)
  board=Z-z>.65 and not frame
  if board and a>0:wood=next(iter(next(iter(s)).link_loops))[uv].uv.copy()
  for v in s:
   d,u,t=v.co
   if frame:
    if H-h>.6:
     x=-u*1.39
     height=fit(t,z,Z,2.03,2.17) if z>.6 else fit(t,z,Z,.94,1.02)
    else:
     x=math.copysign(fit(abs(u),min(abs(h),abs(H))+.004,max(abs(h),abs(H)),.455,.589),-u)
     height=fit(t,z,Z,1.014,2.036)
    depth=fit(d,-.112,.112,-.15,.15) if H-h>.6 else fit(d,a,A,-.10,.118)
   else:
    height=fit(t,.131,.851,1.021,2.029)
    depth=.104+d*.414
    if board:
     # Fit the disconnected front and back skins to a single leaf.
     r=fit(-side*u,min(-side*h,-side*H)+.002,max(-side*h,-side*H)-.002,0,.454)
     if r<.004:r=0
     if r>.451:r=.454
     if r==0 and d>0:depth=axis
     if d>0:depth=max(depth,.112)
     x=side*r
    else:
     x=-(u-.005)*1.495
     if abs(x)>.42:x=side*min(.454,abs(x))
     if d>0:x=side*min(.429,abs(x))
    # Radial relief on the meeting edges.
    x=side*max(side*x,.455-sqrt(.455**2-(axis-depth)**2))
   if side and abs(x)<.00001:x=0.0
   v.co=(x,depth,height)
 bmesh.ops.delete(b,geom=list(set(b.verts)-keep),context='VERTS')
 if side:
  addbox(b,(-.454,.097,1.021),(-.0033,.109,2.029),uv) if side<0 else addbox(b,(.0033,.097,1.021),(.454,.109,2.029),uv)
  # Close returns at both edges with a solid beveled center.
  for r,R in [(0,.009),(.448,.454)]:
   addbox(b,(min(side*r,side*R),.096,1.021),(max(side*r,side*R),.109,2.029),uv)
   for v in b.verts:
    x,y,z=v.co
    if abs(x)<.01:v.co.x=0 if y>.138 else side*max(abs(x),.455-sqrt(.455**2-(axis-y)**2))
 else:
  wood=next(iter(next(iter(b.faces)).loops))[uv].uv.copy()
  # Recessed stops cover running clearance around the entire perimeter.
  for x in [-.455,.455]:addbox(b,(x-.014,-.044,1.015),(x+.014,.083,2.035),uv)
  for z in [1.02,2.03]:addbox(b,(-.455,-.055,z-.014),(.455,.083,z+.014),uv)
  for x in [-.46,.46]:addbox(b,(x-.005,-.065,1.02),(x+.005,.085,2.03),uv)
 hinge(b,side,uv,metal)
 origin=V((side*.455,axis,1.525)) if side else V((0,0,0))
 for v in b.verts:v.co-=origin
 bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=.000001)
 bmesh.ops.triangulate(b,faces=b.faces[:])
 obs.append(obj(b,name,mat,origin))
bpy.data.objects.remove(src,do_unlink=True)
export(obs,'ARQ_Hald_Ventana_Madera')
with bpy.data.libraries.load(str(root.parent/'Hald.blend')) as (a,d):d.objects=['ARQ_Hald_ParedVentana_Entramado']
base=d.objects[0];b=bmesh.new();b.from_mesh(base.data)
for s in list(islands(b)):
 (x,X),(y,Y),(z,Z)=span(s)
 if x>=-1.65 and X<=-.35 and z>=.938 and Z<=2.175:
  bmesh.ops.delete(b,geom=list(s),context='VERTS')
 elif x>=-1.6 and X<=-.4 and (z>=2.029 or Z<=1.021) and y>0:
  for v in s:
   if z>=2.029:v.co.z=max(2.17,v.co.z)
   else:v.co.z=min(.94,v.co.z)
for v in b.verts:
 if abs(v.co.x+1)>.82 and v.co.y>.134:v.co.y=.134
wall=obj(b,'Pared',base.data.materials[0],(1,0,0))
export([wall],'Pared')
sc=bpy.context.scene
sc.render.fps=30;sc.frame_start=1;sc.frame_end=121
for side,o in zip([1,-1],obs[1:]):
 for frame,angle in [(1,0),(16,0),(56,180),(76,180),(116,0),(121,0)]:
  o.rotation_euler.z=-side*math.radians(angle);o.keyframe_insert(data_path='rotation_euler',frame=frame)
sc.frame_set(1)
select(obs+[wall])
bpy.ops.export_scene.gltf(filepath=str(root/'ARQ_Hald_Ventana_Madera.glb'),use_selection=True,export_animations=True,export_animation_mode='SCENE',export_force_sampling=True,export_image_format='AUTO')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Ventana.blend'))
print('STATS',[(o.name,len(o.data.polygons),tuple(o.dimensions)) for o in obs+[wall]])



exec((root/'merge_clip.py').read_text())


