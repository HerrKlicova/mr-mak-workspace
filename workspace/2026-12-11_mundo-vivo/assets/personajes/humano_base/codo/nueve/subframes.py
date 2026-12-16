import bpy,numpy as np
from mathutils.bvhtree import BVHTree as B
from collections import Counter
s=bpy.context.scene;o=bpy.data.objects['Humano_XR_Right'];tool=bpy.data.objects['Martillo']
for f in [1]+[100+.8*i for i in range(114)]:
 s.frame_set(int(f),subframe=f-int(f));dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);m=ev.data
 if f==1:
  print('M',len(m.vertices));fs=[tuple(t.vertices) for t in m.loop_triangles ];g=[o.vertex_groups[max(v.groups,key=lambda a:a.weight if o.vertex_groups[a.group].name.endswith("_R") else -1).group].name.split('_')[0] if v.groups else '?' for v in m.vertices]
  for x in range(750,860,5):
   a=np.array([v.co[:] for v in m.vertices if abs(v.co.x+x/1000)<.0025])*1000
   if len(a):print('B',x,len(a),a.min(0).round(),a.max(0).round())
 a=[v.co.copy()*1000 for v in m.vertices]
 tree=B.FromPolygons(a,fs,all_triangles=True)
 col=[(i,j) for i,j in tree.overlap(tree) if i<j and g[fs[i][0]]!=g[fs[j][0]] and not set(fs[i])&set(fs[j])]
 if col:print('COL',f,Counter(tuple(sorted((g[fs[i][0]],g[fs[j][0]]))) for i,j in col).most_common(5))
 if f==190.4:
  idx=B.FromPolygons(a,[q for q in fs if all(g[k]=='Index' for k in q)],all_triangles=True)
  print('CONTACT',f,min(idx.find_nearest(v)[3] for v,k in zip(a,g) if k=='Thumb'))
 if f>=100:
  tb=B.FromPolygons([(tool.matrix_world@v.co)*1000 for v in tool.data.vertices],[tuple(t.vertices) for t in tool.data.polygons])
  hits=B.FromPolygons(a,[tuple(t.vertices) for t in m.loop_triangles],all_triangles=True).overlap(tb)
  if hits:print('WOOD',f,len(hits),Counter(g[m.loop_triangles[i].vertices[0]] for i,j in hits))
  if f==190:print('GAPS',[(name,round(min(tb.find_nearest(v)[3] for v,k in zip(a,g) if k==name),2)) for name in set(g)])





