"""Static video starting plates only. Blender 5.2 --factory-startup -b -P plates.py -- Talar Martillear"""
import bpy,bmesh,math,sys
from pathlib import Path
from mathutils import Matrix as M,Vector as V,Quaternion as Q
D=Path(__file__).parent
P=D.parent
bpy.ops.wm.open_mainfile(filepath=str(P.parent/'codo/octava/Hand-V8.blend'))
sc=bpy.context.scene;sc.frame_set(190)
obj=bpy.data.objects['Humano_XR_Right'].evaluated_get(bpy.context.evaluated_depsgraph_get())
bm=bmesh.new();bm.from_mesh(obj.data)
bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=(-.811,0,0),plane_no=(1,0,0),clear_outer=True)
bm.verts.index_update()
tool=bpy.data.objects['Martillo']
axis0=(tool.matrix_world.to_quaternion()@V((0,0,1))).normalized()
origin=tool.location.copy()
verts=[v.co.copy()-origin for v in bm.verts];faces=[([v.index for v in f.verts],f.material_index) for f in bm.faces];bm.free()
rest=V((-.824,0,1.407))-origin
def refit(job,L,R):
 axis=(R-L).normalized() if job=='Talar' else V((0,-.19,.982)).normalized()
 for side,sign,palm in [('R',-1,R),('L',1,L)]:
  if job=='Martillear' and sign>0:continue
  mirror=M.Diagonal(V((-sign,1,1)))
  local=mirror@axis0
  b=B['UpperArm_'+side];c=B['LowerArm_'+side]
  root=b.head.copy();a=b.length;d=c.length
  best=None
  for i in range(360):
   rot=Q(axis,math.radians(i))@local.rotation_difference(axis)
   w=palm+rot@(mirror@rest)-(r.location if job=="Talar" else V());n=w-root;z=n.length;n.normalize()
   if z>a+d-.002:continue
   g=(a*a+z*z-d*d)/(2*z)
   forward=rot@V((sign,0,0))
   for j in range(0,360,3):
    off=Q(n,math.radians(j))@n.orthogonal().normalized()
    e=root+g*n+off*math.sqrt(max(0,a*a-g*g))
    bend=(w-e).angle(forward)
    score=bend*bend+4*(e-V((sign*.327,-.119,1.094))).length_squared+30*max(0,.205-e.x*sign)**2
    if job=='Talar' and side=='R':
     score+=160*(e.x-root.x)**2+36*(e.y-root.y)**2
    if best is None or score<best[0]:best=(score,e,w,rot,bend)
  _,e,w,rot,bend=best
  print('POSE',job,side,root,e,w,math.degrees(bend))
  chain(b.name,c.name,w,e)
  h=B['Hand_'+side];h.matrix=M.Translation(h.head)@rot.to_matrix().to_4x4()@h.bone.matrix_local.to_3x3().to_4x4();update()
  if job=='Talar':
   wanted=h.matrix.copy()
   twist=(c.matrix.to_quaternion().inverted()@wanted.to_quaternion()).to_swing_twist('Y')[1]
   c.matrix=c.matrix@M.Rotation(twist*.82,4,'Y');update()
   h.matrix=wanted;update()
   print('SEAM',side,c.tail,h.head,twist)
  obj=bpy.data.objects['Humano_Hand_'+side];obj.hide_render=True;obj.hide_set(True)
  m=bpy.data.meshes.new('StillGrip');m.from_pydata([palm+rot@(mirror@v) for v in verts],[],[ids if sign<0 else ids[::-1] for ids,idx in faces])
  m.materials.append(mat('Skin',(.49,.29,.19)));m.materials.append(mat('Nails',(.56,.32,.23)))
  for f,(_,k) in zip(m.polygons,faces):f.material_index=k;f.use_smooth=True
  o=bpy.data.objects.new('Grip_'+side,m);bpy.context.scene.collection.objects.link(o)
  if job=='Talar':
   fore=bpy.data.objects['Humano_Forearm_'+side].evaluated_get(bpy.context.evaluated_depsgraph_get())
   assert any(m.type=='ARMATURE' and m.object.name=='Humano' for m in fore.modifiers)
   w=w+r.location;e=e+r.location
   pts=[fore.matrix_world@v.co for v in fore.data.vertices]
   n=(w-e).normalized()
   # Fit the open modular sleeve to the narrower wrist of the static V8 hand.
   static=bpy.data.meshes.new_from_object(fore)
   inv=fore.matrix_world.inverted()
   for v,pt in zip(static.vertices,pts):
    delta=pt-w
    depth=delta.dot(n)
    radial=delta-depth*n
    blend=min(1,max(0,(depth+.104)/.099))
    if radial.length>.034:
     v.co=inv@(pt-radial.normalized()*(radial.length-.034)*blend)
   frozen=bpy.data.objects.new('Sleeve_'+side,static)
   bpy.context.scene.collection.objects.link(frozen)
   frozen.matrix_world=fore.matrix_world.copy()
   bpy.data.objects['Humano_Forearm_'+side].hide_render=True
   bpy.data.objects['Humano_Forearm_'+side].hide_set(True)
   end=max(v.dot(n) for v in pts)
   rim=[v for v in pts if v.dot(n)>end-.021]
   center=sum(rim,V())/len(rim)
   print('RIM',side,center,w)
   beam(center-.052*n,w+.026*n,.048,mat('Wrist wrap',(.116,.059,.03)),'Cuff',.039)
   continue
  mid=w+.008*(e-w).normalized()
  beam(mid,(mid+.03*(w-e).normalized()),.042,mat('Wrist wrap',(.116,.059,.03)),'Cuff',.04)
s=(P/'captura.py').read_text().replace('P=Path(__file__).parent','').replace('(.055,-.466,1.335),(-.132,-.316,1.085)','(.059,-.456,1.019),(-.14,-.44,1.205)').replace('(.24,-.482,1.034),(-.218,-.393,1.37)','(.24,-.536,1.247),(-.268,-.37,1.414)').replace('objects(job,*pose(job));studio(job)','pair=pose(job);objects(job,*pair);refit(job,*pair);studio(job)').replace('str(P/(j+','str(D/(j+').replace('sc.cycles.samples=6','sc.cycles.samples=5').replace('(-4,-3.15,1.02','(-4,-2.16,.85')
s=s.replace('-1.03','-1.205').replace('(-4,-2.16,.85','(-4,-1.23,.85').replace('sc.cycles.samples=5',"sc.cycles.samples=10 if j=='Talar' else 12")
s=s.replace("pair=pose(job);objects(job,*pair)", "pair=pose(job);pair=[x+r.location for x in pair] if job=='Talar' else pair;objects(job,*(pair[::-1] if job=='Talar' else pair))")
s=s.replace("  a=V(targets[job][i]);","  if job=='Talar':continue\n  a=V(targets[job][i]);")
s=s.replace("top+V((0,-.105,0))","top+head.rotation_euler.to_matrix()@V((0,-.108,0))")
s=s.replace("head.rotation_euler=u.to_track_quat('Z','Y').to_euler()", "head.rotation_euler=(u.to_track_quat('Z','Y')@Q((0,0,1),1.86)).to_euler()")
def views(j):
 if j!='Talar':return
 sc=bpy.context.scene
 cam=sc.camera
 for ob in sc.objects:
  if ob.type=='MESH' and ob.location.y<-.93:ob.hide_render=True
 for tag,center,offset,size in [('Front',(0,-.2,1.24),(0,-4,.25),1.36),('Side',(-.12,-.25,1.23),(-4,0,.1),1.38),('Detail',(-.16,-.44,1.22),(2.5,-1,1.55),.55)]:
  cam.location=V(center)+V(offset);cam.rotation_euler=(-V(offset)).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=size
  sc.render.filepath=str(D/('Talar'+tag+'.png'));bpy.ops.render.render(write_still=True)
s=s.replace(';studio(job)',';studio(job);views(job)')
exec(compile(s,'plates','exec'))

