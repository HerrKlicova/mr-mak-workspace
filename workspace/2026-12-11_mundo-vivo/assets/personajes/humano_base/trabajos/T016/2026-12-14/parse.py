from pathlib import Path
import bpy,json,math
from mathutils import Vector, Matrix
folder=Path(__file__).parent / __import__('sys').argv[-1]
s=bpy.context.scene
s.render.fps=30
for file in folder.glob('Work_*.fbx'):
 bpy.ops.import_scene.fbx(filepath=str(file))
 src=next(a for a in bpy.context.selected_objects if a.type=='ARMATURE')
 first,last=map(round,src.animation_data.action.frame_range)
 print(file.name,first,last,list(src.pose.bones.keys())[:11])
 frames=[]
 for f in range(first,last+1):
  s.frame_set(f)
  pts={b.name:list(src.matrix_world@b.head) for b in src.pose.bones if not any(n in b.name for n in ('Thumb','Index','Middle','Ring','Pinky'))}
  frames.append(pts)
 (folder/(file.stem+'.json')).write_text(json.dumps(frames))
 for p in frames[::15]:print([tuple(round(v*100) for v in p[n]) for n in ['Hips','LeftFoot','RightFoot']])
 bpy.data.objects.remove(src,do_unlink=True)




