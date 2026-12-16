import bpy,math
from mathutils.bvhtree import BVHTree
from mathutils import Vector
s=bpy.context.scene
def tree(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(f.vertices) for f in o.data.polygons])
l,r,frame,wall=[bpy.data.objects[n] for n in ['Postigo_L','Postigo_R','Marco','Pared']]
s.frame_set(1)
b=tree(frame);w=tree(wall)
for i in range(1,122):
 s.frame_set(i);a,c=tree(l),tree(r)
 if i in (1,56,116) or a.overlap(b) or c.overlap(b) or a.overlap(w) or c.overlap(w) or (16<i<116 and a.overlap(c)):print(i,'pairs',len(a.overlap(c)),len(a.overlap(b)),len(c.overlap(b)),len(a.overlap(w)),len(c.overlap(w)))
 if i==1:
  for side in (-1,1):
   misses=[]
   for j in range(1,101):
    for x in [-.45,-.01,-.003,-.001,-.0002,0,.0002,.001,.003,.01,.45]:
     if not any(t.ray_cast((x,side,1.02+j*.01),(0,-side,0))[0] for t in (a,b,c)):misses.append((x,j))
   print('miss',side,len(misses),misses[:4])

