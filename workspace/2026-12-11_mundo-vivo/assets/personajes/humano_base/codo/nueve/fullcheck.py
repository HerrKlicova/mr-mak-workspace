import bpy,math,numpy as np
from mathutils.bvhtree import BVHTree as B
from bpy_extras.object_utils import world_to_camera_view
sc=bpy.context.scene;ob=bpy.data.objects;r=ob['Humano'].pose.bones;o=ob['Humano_XR_Right'];tool=ob['Martillo'];drift=[];angles=[];jumps=[];prev=None
for f in range(1,391):
 sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();m=o.evaluated_get(dg).data
 if f==1:
  faces=[tuple(t.vertices) for t in m.loop_triangles]
  ids=[i for i,v in enumerate(m.vertices) if v.co.x<-.27]
 a=np.empty(3*len(m.vertices),np.float32);m.vertices.foreach_get('co',a);a=a.reshape(-1,3)*1000
 if prev is not None:jumps.append(np.linalg.norm(a[ids]-prev,axis=1).max())
 prev=a[ids]
 u,l,h=[r[n+'_R'] for n in ('UpperArm','LowerArm','Hand')]
 angles.append([math.degrees(u.vector.angle(l.vector)),math.degrees(l.vector.angle(h.vector))])
 if f>=109:
  pts=[tool.matrix_world@v.co for v in tool.data.vertices]
  tb=B.FromPolygons([v*1000 for v in pts],[tuple(t.vertices) for t in tool.data.polygons])
  tree=B.FromPolygons(a,faces,all_triangles=True)
  hits=tree.overlap(tb)
  if hits:print('WOOD',f,len(hits))
  if f>=150:
   mat=h.matrix.inverted()@tool.matrix_world
   if f==150:base=mat.copy()
   drift.append((base.translation-mat.translation).length*1000)
   xy=np.array([world_to_camera_view(sc,sc.camera,v)[:2] for v in pts])
   if xy.min()<0 or xy.max()>1:print('CROP',f,xy.min(),xy.max())
print('CHECK',np.min(angles,axis=0),np.max(angles,axis=0),max(drift),max(jumps),np.argmax(jumps)+2)
