import bpy,sys,json
from pathlib import Path
src=Path(sys.argv[-1])
d=Path(__file__).parent
for f in src.glob('*.fbx'):
 dst=d/(f.stem+'.json')
 if dst.exists():continue
 s=bpy.context.scene
 s.render.fps=30
 bpy.ops.import_scene.fbx(filepath=str(f))
 a=next(o for o in bpy.context.selected_objects if o.type=='ARMATURE')
 i,j=map(round,a.animation_data.action.frame_range)
 data=[]
 for frame in range(i,j+1):
  s.frame_set(frame)
  row={b.name:list(a.matrix_world@b.head) for b in a.pose.bones if not any(n in b.name for n in ('Thumb','Index','Middle','Ring','Pinky'))}
  b=a.pose.bones['Head']
  row['Look']=list((a.matrix_world@b.matrix@b.bone.matrix_local.inverted()).to_quaternion())
  data.append(row)
 print(f.name,i,j,list(row))
 dst.write_text(json.dumps(data))
 bpy.data.objects.remove(a,do_unlink=True)
