from pathlib import Path
import bpy,struct,numpy as np
from mathutils import Vector
root=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.fps=30;sc.frame_start=1;sc.frame_end=720
def sample(j,f,k):
 parts=[];faces=[]
 with (root/f'frames/arm{j}_{f:03d}_{k}.bin').open('rb') as fp:
  def count():return struct.unpack('<i',fp.read(4))[0]
  for t in range(4):
   vs=np.fromfile(fp,'<f4',count()*3).reshape(-1,3)
   tri=np.fromfile(fp,'<i4',count()).reshape(-1,3)[:,::-1]
   faces.extend((tri+sum(map(len,parts))).tolist());parts.append(vs)
 return parts,faces
parts,faces=sample(3,0,0)
seams=[]
for i,j in [(3,0),(0,1),(1,2)]:
 dist=np.linalg.norm(parts[i][:,None,:]-parts[j][None,:,:],axis=2)
 a,b=np.where(dist<1e-6);seams.append((i,j,a,b))
print('SHARED', [len(a) for i,j,a,b in seams])
for k,tag in enumerate(['Full arm V3','Full arm V4']):
 data=bpy.data.meshes.new(tag);data.from_pydata(np.concatenate(parts).tolist(),[],faces);data.update()
 ob=bpy.data.objects.new(tag,data);sc.collection.objects.link(ob)
 ob.location=(0,1.3*k,0)
 ob.shape_key_add(name='Basis')
 for face in data.polygons:face.use_smooth=True
 worst=np.zeros(3)
 for j,total in [(7,120),(8,120),(9,120),(10,120),(4,120),(3,120),(5,120),(1,80),(2,26),(6,120)]:
  for f in range(total+1):
   pair,_=sample(j,f,k)
   for idx,(i,l,a,b) in enumerate(seams):
    worst[idx]=max(worst[idx],np.linalg.norm(pair[i][a]-pair[l][b],axis=1).max())
   if j not in (7,4,5,8,9,10) or f==120:continue
   at=1+f+{7:0,8:120,9:240,10:360,4:480,5:600}[j]
   key=ob.shape_key_add(name=f'Pose {at:03d}',from_mix=False)
   key.data.foreach_set('co',np.concatenate(pair).ravel())
   for dt in [-1,0,1]:
    key.value=float(dt==0);key.keyframe_insert('value',frame=at+dt)
 print('GAPS mm',tag,worst*1000)
sc.timeline_markers.new('Extension',frame=601);sc.timeline_markers.new('Wrist',frame=1);sc.timeline_markers.new('Reach',frame=481)
bpy.ops.object.camera_add(location=(3,1.25,1.13));cam=bpy.context.object
cam.rotation_euler=(Vector((.21,.95,1.08))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=2.65;sc.camera=cam
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
for label,frame in [('Side',121),('Roll',241),('Loop',361)]:sc.timeline_markers.new(label,frame=frame)
sc.frame_set(31)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'V3-V4.blend'))
