# [Codex] Blender 5.2 --background --factory-startup -P build.py -- <humano_base>
import bpy,bmesh,json,sys
from math import sin,cos,pi
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
D=Path(__file__).parent
out=Path(sys.argv[-1])
palette={'Skin':(.57,.25,.13),'Lid':(.63,.32,.17),'Scar':(.23,.054,.035),'Linen':(.87,.75,.49),'Fold':(.49,.36,.19),'Leather':(.073,.032,.02),'Brass':(.70,.34,.063),'Steel':(.22,.29,.34),'Azure':(.02,.81,1),'Slate':(.026,.08,.13)}
def weights(o,i):
 return {o.vertex_groups[g.group].name:g.weight for g in o.data.vertices[i].groups if g.weight>0}
class Shape:
 def __init__(self):self.v=[];self.f=[];self.w=[];self.col=[]
 def point(self,p,w):
  self.v.append(tuple(p));self.w.append(w);return len(self.v)-1
 def face(self,ids,c):
  self.f.append(ids);self.col.append(c)
 def tube(self,pts,r,w,col,n=10):
  pts=list(map(V,pts))
  for i,p in enumerate(pts):
   axis=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
   if not i:u=axis.orthogonal().normalized()
   v=axis.cross(u).normalized();u=v.cross(axis).normalized()
   ring=[self.point(p+(u*cos(2*pi*j/n)+v*sin(2*pi*j/n))*r[i],w) for j in range(n)]
   if i:
    for j in range(n):self.face([prev[j-1],prev[j],ring[j],ring[j-1]],col)
   else:self.face(ring[::-1],col)
   prev=ring
  self.face(ring,col)
 def finish(self,name):
  m=bpy.data.meshes.new(name);m.from_pydata(self.v,[],self.f);m.update()
  o=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(o)
  cols=list(dict.fromkeys(self.col))
  for c in cols:m.materials.append(mats[c])
  for f,c in zip(m.polygons,self.col):f.material_index=cols.index(c);f.use_smooth=True
  for i,w in enumerate(self.w):
   for k,x in w.items():(o.vertex_groups.get(k) or o.vertex_groups.new(name=k)).add([i],x,'REPLACE')
  bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
  o.parent=rig;o.modifiers.new('Skin','ARMATURE').object=rig
  extras.append(o);return o
def subset(o,name,faces):
 m=o.data.copy();bm=bmesh.new();bm.from_mesh(m)
 bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.index not in faces],context='FACES')
 bm.to_mesh(m);bm.free();m.update()
 a=o.copy();a.name=name;a.data=m;bpy.context.scene.collection.objects.link(a);extras.append(a);return a
def cap(o,parent,name,axis,base,bone,depth,kind):
 # Reuse the exact edge graph including duplicate and irregular cuts.
 common={tuple(v.co) for v in parent.data.vertices} if parent else {tuple(v.co) for v in o.data.vertices if abs(abs(v.co.x)-.750)<.00001}
 m=o.data
 boundary={v.index for v in m.vertices if tuple(v.co) in common}
 edges={}
 for f in m.polygons:
  for e in f.edge_keys:
   if set(e)<=boundary:edges[e]=edges.get(e,0)+1
 edges=[e for e,c in edges.items() if c==1]
 assert edges,(name,len(boundary))
 center=sum((m.vertices[i].co for i in boundary),V())/len(boundary)
 d=V(axis);w={bone:1};a=Shape()
 if name.startswith('Mano') and kind in ('Munon','Vendada'):
  # D-043: the cut is on the carpal plane, only a shallow closure projects past it.
  assert abs(abs(center.x)-.750)<.00001
  depth=.011 if kind=='Munon' else .016
 cloth=kind=='Vendada';metal=kind not in ('Munon','Vendada')
 if cloth:profile=[(0,1,'Fold'),(-.30,1.10,'Fold'),(-.12,1.14,'Linen'),(-.09,1.10,'Fold'),(.24,1.13,'Linen'),(.27,1.09,'Fold'),(.56,1.06,'Linen'),(.60,1.02,'Fold'),(.84,.9,'Linen'),(1.05,.59,'Fold'),(1.09,.49,'Linen')]
 elif metal:profile=[(0,1,'Leather'),(.05,1.1,'Brass'),(.24,1.11,'Brass'),(.28,1.03,'Leather'),(.73,.97,'Slate' if kind=='ManoRunica' else 'Leather'),(.76,1.01,'Brass'),(.92,.97,'Brass'),(1,.74,'Steel')]
 else:profile=[(0,1,'Skin'),(.3,.96,'Skin'),(.65,.84,'Skin'),(.87,.61,'Skin'),(.98,.33,'Skin'),(.99,.23,'Scar')]
 prev=None
 for z,r,c in profile:
  row={}
  for i in boundary:
   p=m.vertices[i].co;blend=max(0,min(1,z))
   wt={k:x*(1-blend) for k,x in weights(o,i).items()};wt[bone]=wt.get(bone,0)+blend
   row[i]=a.point(center+(p-center)*r+d*depth*z,{k:x for k,x in wt.items() if x>0})
  if prev:
   for i,j in edges:a.face([prev[i],prev[j],row[j],row[i]],c)
  prev=row
 end=a.point(center+d*depth*(1.12 if cloth else 1.01),w)
 for i,j in edges:a.face([row[i],row[j],end],profile[-1][2])
 if kind=='Garfio':
  def q(x,y,z):return center+V((d.x*x,y,z))
  a.tube([q(.02,0,0),q(.058,0,0),q(.072,0,0)],[.018,.017,.013],w,'Brass')
  a.tube([q(.056,0,0),q(.092,0,0),q(.119,-.011,0),q(.13,-.033,0),q(.121,-.055,0),q(.1,-.066,0),q(.081,-.06,0)],[.012,.011,.01,.009,.007,.004,.001],w,'Steel',14)
 if kind in ('ManoLaton','ManoRunica'):
  # Dorsal inlay follows the palm, grip deformation stays on the original hand.
  def q(x,y,z):return center+V((d.x*x,y,z))
  a.tube([q(.029,0,.026),q(.05,0,.033),q(.072,0,.027)],[.012,.019,.011],w,'Slate' if kind=='ManoRunica' else 'Brass',6)
  if kind=='ManoRunica':
   for sign in (-1,1):
    a.tube([q(.043,sign*.007,.047),q(.052,sign*.013,.045),q(.061,sign*.007,.043)],[.001,.0017,.001],w,'Azure',6)
  a.tube([q(.037,0,.044),q(.05,0,.05),q(.064,0,.041)],[.002,.007,.002],w,'Azure' if kind=='ManoRunica' else 'Steel',6)
 a.finish(name+'_'+kind)

for tag in ['Humano','Humana']:
 bpy.ops.wm.open_mainfile(filepath=str(D.parent/(tag+'_Modular.blend')))
 rig=next(o for o in bpy.context.scene.objects if o.type=='ARMATURE')
 objs={o.name[len(tag)+1:]:o for o in bpy.context.scene.objects if o.type=='MESH'}
 for im in list(bpy.data.images):
  k='Head' if 'Head' in im.filepath else 'Body'
  fresh=bpy.data.images.load(str(out/('T_'+tag+'_'+k+'.jpg')),check_existing=False)
  fresh.pack();im.user_remap(fresh);bpy.data.images.remove(im)
 bpy.context.scene.tool_settings.use_keyframe_insert_auto=False
 extras=[];mats={}
 for c,rgb in palette.items():
  mat=bpy.data.materials.new('Wound'+c);mat.diffuse_color=(*rgb,1);mats[c]=mat
 head=objs['Head'];m=head.data
 tree=BVHTree.FromPolygons([v.co for v in m.vertices],[p.vertices[:] for p in m.polygons])
 keep=set(range(len(m.polygons)))
 masks=[]
 for k,o in objs.items():
  if k not in ['Head','Torso','Arm_L','Arm_R','Forearm_L','Forearm_R']:continue
  mesh=o.data;mesh.calc_loop_triangles()
  for t in mesh.loop_triangles:
   if t.center.y>0.04:continue
   masks.append([k,[(list(mesh.vertices[mesh.loops[j].vertex_index].co),list(mesh.uv_layers.active.data[j].uv)) for j in t.loops]])
 (D/(tag+'UV.json')).write_text(json.dumps(masks))
 for side,letter,sgn in [('_L','I',1),('_R','D',-1)]:
  fore=objs['Forearm'+side]
  short=fore.copy();short.data=fore.data.copy();short.name='Short_'+letter
  bpy.context.scene.collection.objects.link(short);extras.append(short)
  bm=bmesh.new();bm.from_mesh(short.data)
  bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=.000001,plane_co=(sgn*.750,0,0),plane_no=(sgn,0,0),clear_outer=True)
  bm.to_mesh(short.data);bm.free();short.data.update()
  for part,obj,adj,bone,depth in [('Brazo','Arm','Torso','UpperArm',.065),('Pierna','Thigh','Torso','UpperLeg',.093),('Pie','Foot','Shin'+side,'Foot',.05),('Mano','Hand','Forearm'+side,'Hand',.037)]:
   name=part+'_'+letter
   for kind in ['Munon','Vendada']+(['Garfio','ManoLaton','ManoRunica'] if part=='Mano' else []):
    if part=='Mano' and kind in ['Munon','Vendada','Garfio']:
     cap(short,None,name,(sgn,0,0),0,'LowerArm'+side,depth,kind)
     continue
    cap(objs[obj+side],objs[adj],name,(sgn,0,0) if part in ('Brazo','Mano') else (0,0,-1),0,bone+side,depth,kind)
  x,z=(.031,1.668) if tag=='Humano' else (.035,1.657)
  def eye(p):return ((p.x*sgn-x)/.018)**2+((p.z-z)/.010)**2<1 and p.y<-.042
  cut={p.index for p in m.polygons if eye(p.center)}
  print('EYE',tag,letter,len(cut));assert len(cut)>4;keep-=cut
  name='Ojo_'+letter
  subset(head,name,cut)
  def at(u,v,bias):
   p=tree.ray_cast(V(((x+u)*sgn,-.21,z+v)),V((0,1,0)))[0]
   return p+V((0,-bias,0))
  for kind in ['Munon','Parche','Vendada']:
   a=Shape();w={'Head':1}
   if kind=='Munon':
    ids={i:a.point(m.vertices[i].co,w) for f in cut for i in m.polygons[f].vertices}
    for f in cut:a.face([ids[i] for i in m.polygons[f].vertices],'Lid')
    a.tube([at(t*.002,.002*t*t/49-.001,.0012) for t in range(-7,8)],[.00035]+[.00085]*13+[.00035],w,'Leather',6)
    a.tube([at(t*.001,t*.002,.0016) for t in range(-5,6)],[.0002]+[.00075]*9+[.0002],w,'Scar',6)
   elif kind=='Parche':
    # Shallow leather cup, rolled welt and two brass rivets.
    center=a.point(at(0,0,.009),w)
    for k in range(1,9):
     r=k/8
     row=[]
     for i in range(32):
      t=i*pi/16
      row.append(a.point(at(.024*r*cos(t),.018*r*sin(t)+.002*r*cos(t),.004+.005*(1-r*r)+(.0015 if k==7 else 0)),w))
     for i in range(32):
      if k==1:a.face([center,row[i-1],row[i]],'Leather')
      else:a.face([last[i-1],last[i],row[i],row[i-1]],'Fold' if k==7 else 'Leather')
     last=row
    for sideX in [-.015,.015]:
     a.tube([at(sideX,.006,.005),at(sideX,.006,.009)],[.0023,.0017],w,'Brass')
    a.tube([at(.016,.01,.006),at(.026,.015,.006),at(.032,.024,.004)],[.0035]*3,w,'Leather')
   else:
    cloth=kind=='Vendada'
    for k in range(9):
     v=(k-4)*.005
     row=[a.point(at((i-5)*.0047,v+.002*(i-5)/5,.005+.001*(k%2)),w) for i in range(11)]
     if k:
      for i in range(10):a.face([last[i],last[i+1],row[i+1],row[i]],('Fold' if k%3==0 else 'Linen') if cloth else 'Leather')
     last=row
   a.finish(name+'_'+kind)
 subset(head,'SplitHead',keep)
 for o in extras:
  o.data.calc_loop_triangles()
 print('TRIS',tag,{o.name:len(o.data.loop_triangles) for o in extras})
 def select(group):
  bpy.ops.object.select_all(action='DESELECT')
  for o in group:o.select_set(True)
 select([rig]+extras)
 bpy.ops.export_scene.fbx(filepath=str(out/('Wounds_'+tag+'.fbx')),use_selection=True,object_types={'ARMATURE','MESH'},use_mesh_modifiers=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,add_leaf_bones=False,path_mode='STRIP')
 for key,mat in [('Hand_L','Slate'),('Hand_R','Brass')]:
  objs[key].data.materials.clear();objs[key].data.materials.append(mats[mat])
 for view,parts,hide in [('Hands',['Mano_I_ManoRunica','Mano_D_ManoLaton','Ojo_I_Parche','Ojo_D'],[]),('Recovery',['Brazo_I_Munon','Short_D','Mano_D_Garfio','Pierna_I_Vendada','Pie_D_Munon','Ojo_I','Ojo_D_Munon'],['Arm_L','Forearm_L','Hand_L','Hand_R','Forearm_R','Thigh_L','Shin_L','Foot_L','Foot_R'])]:
  group=[rig]+[o for k,o in objs.items() if k!='Head' and k not in hide]+[o for o in extras if o.name in parts+['SplitHead']]
  select(group);bpy.ops.export_scene.gltf(filepath=str(D/(tag+view+'.glb')),use_selection=True,export_animations=False)
 for key in ['Hand_L','Hand_R']:
  objs[key].data.materials.clear();objs[key].data.materials.append(objs['Torso'].active_material)
 for o in extras:o.hide_set(o.name not in ['Ojo_I','Ojo_D','SplitHead'])
 head.hide_set(True);bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(D/(tag+'.blend')))

