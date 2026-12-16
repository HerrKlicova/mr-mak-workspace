import bpy,os,math,bmesh,importlib
from mathutils import Vector
from pathlib import Path
from mathutils import Quaternion
s=bpy.context.scene
rig=bpy.data.objects['Humano'];P=rig.pose.bones
ds={}
for line in Path('walk_dynamic.txt').read_text(encoding='utf-8-sig').splitlines():
 i,n,x,y,z,w=line.split();ds.setdefault(int(i),{})[n]=Quaternion((float(w),float(x),float(z),-float(y)))
folder=Path(os.environ['TEMP'])/'HaldWalkFrames';folder.mkdir(exist_ok=True)
s.render.resolution_x=400;s.render.resolution_y=640;s.camera.data.ortho_scale=2.12
s.cycles.samples=3;s.render.use_persistent_data=True
for i in range(43):
 s.frame_set(i+1)
 for b in P:
  if b.name.startswith('DYN_'):b.matrix_basis.identity()
 bpy.context.view_layer.update()
 old={n:P[n].matrix.to_quaternion() for n in ds[i%42]}
 for n,q in ds[i%42].items():
  b=P[n];a=old[n];p=ds[i%42].get(b.parent.name,Quaternion())
  b.rotation_mode='QUATERNION';b.rotation_quaternion=a.inverted()@p.inverted()@q@a
  b.keyframe_insert(data_path='rotation_quaternion',frame=i+1)
s.frame_set(1)
exec(Path('preview_rig.py').read_text(encoding='utf-8-sig').replace('Hald_Rig_QA.glb','Hald_Walk_QA.glb'))
