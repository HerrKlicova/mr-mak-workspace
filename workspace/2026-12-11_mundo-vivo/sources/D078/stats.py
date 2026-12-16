import bpy,math
from mathutils import Vector
s=bpy.context.scene
print(s.frame_start,s.frame_end,[(o.name,o.type,len(o.data.vertices) if o.type=='MESH' else 0) for o in s.objects][:21])
r=next(o for o in s.objects if o.type=='ARMATURE')
for n in ['UpperArm_R','LowerArm_R','Hand_R','ElbowSupport_R']:
 b=r.data.bones[n];print(n,b.head_local,b.tail_local)
for o in s.objects:
 if o.type=='MESH' and 'arm_r' in o.name.lower():
  for x in [.44,.48,.51,.53,.55,.568,.59,.61,.64,.68]:
   pts=[v.co for v in o.data.vertices if abs(v.co.x+x)<.006]
   if pts:print(x,len(pts),[(round(min(p[i] for p in pts),3),round(max(p[i] for p in pts),3)) for i in [1,2]])
for i in range(s.frame_start,s.frame_end,10):
 s.frame_set(i);u,l,h=[r.pose.bones[n+'_R'].head for n in ('UpperArm','LowerArm','Hand')];print(i,round(math.degrees((l-u).angle(h-l))),[round(a,2) for a in l])
