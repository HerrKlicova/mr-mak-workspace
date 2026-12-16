from pathlib import Path
import bpy,struct,numpy as np
root=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.fps=30;sc.frame_start=1;sc.frame_end=121
def sample(f,k):
 parts=[];faces=[]
 with (root/f'frames/arm_{f:03d}_{k}.bin').open('rb') as fp:
  def count():return struct.unpack('<i',fp.read(4))[0]
  for j in range(2):
   vs=np.fromfile(fp,'<f4',count()*3).reshape(-1,3)
   tri=np.fromfile(fp,'<i4',count()).reshape(-1,3)[:,::-1]
   faces.extend((tri+sum(map(len,parts))).tolist());parts.append(vs)
 return parts,faces
parts,faces=sample(0,0)
dist=np.linalg.norm(parts[0][:,None,:]-parts[1][None,:,:],axis=2)
a,b=np.where(dist<1e-5)
print('SHARED',len(a))
for k,tag in enumerate(['Before','After']):
 data=bpy.data.meshes.new(tag);data.from_pydata(np.concatenate(parts).tolist(),[],faces);data.update()
 ob=bpy.data.objects.new(tag,data);sc.collection.objects.link(ob)
 ob.location=(0,.7*k,0)
 ob.shape_key_add(name='Basis')
 for face in data.polygons:face.use_smooth=True
 worst=0
 for f in range(121):
  pair,_=sample(f,k)
  worst=max(worst,np.linalg.norm(pair[0][a]-pair[1][b],axis=1).max())
  if not 0<f<=48:continue
  key=ob.shape_key_add(name=f'Flex {f:02d}',from_mix=False)
  key.data.foreach_set('co',np.concatenate(pair).ravel())
  for at in [f+1,109-f]:
   for dt in [-1,0,1]:
    key.value=float(dt==0);key.keyframe_insert('value',frame=at+dt)
  if f==48:
   for at in range(49,62):
    key.value=1;key.keyframe_insert('value',frame=at)
 print('GAP mm',tag,worst*1000)
for i,n in enumerate([0,45,90,120,145]):sc.timeline_markers.new(str(n)+' deg',frame=1+i*12)
bpy.ops.object.camera_add(location=(2.8,.52,1.08));cam=bpy.context.object
from mathutils import Vector
cam.rotation_euler=(Vector((.31,.53,1.08))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=1.36;sc.camera=cam
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
sc.frame_set(37)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'RightArm.blend'))
