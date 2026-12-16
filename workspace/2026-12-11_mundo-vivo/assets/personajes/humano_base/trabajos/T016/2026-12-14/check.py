import bpy,math,sys
from pathlib import Path
from mathutils import Vector as V
for j in ['Talar','Martillear']:
 bpy.ops.wm.open_mainfile(filepath=str(Path(sys.argv[-1])/('Trabajo_'+j+'.blend')))
 s=bpy.context.scene;b=bpy.data.objects['Humano'].pose.bones
 for side in ('RL' if j=='Talar' else 'R'):
  prev={};stats=[]
  for i in range(1,s.frame_end+1):
   s.frame_set(i);h=b['Hand_'+side];arm=b['LowerArm_'+side]
   rest=h.matrix.to_quaternion()@h.bone.matrix_local.to_quaternion().inverted()
   bend=(rest@V((-1 if side=='R' else 1,0,0))).angle(h.head-arm.head)
   turns=[]
   for n in ('Hand_','LowerArm_','UpperArm_'):
    q=b[n+side].matrix.to_quaternion()
    a=math.degrees(prev.get(n,q).rotation_difference(q).angle);turns.append(min(a,360-a));prev[n]=q
   stats.append([i-1,*map(round,[math.degrees(bend)]+turns)])
  print('STAT',j,side,[max(stats,key=lambda x:x[k]) for k in range(1,5)])
  print('BEND', [a[1] for a in stats[::3]])
