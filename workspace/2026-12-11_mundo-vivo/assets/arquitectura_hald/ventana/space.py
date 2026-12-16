import bpy, numpy as np
from mathutils import Vector
o=bpy.data.objects['Marco']
grid=np.zeros((128,128))
for o in bpy.context.scene.objects:
 m=o.data
 for p in m.polygons:
  uv=np.array([m.uv_layers.active.data[i].uv[:] for i in p.loop_indices])*128
  x,y=uv.min(0).astype(int);X,Y=uv.max(0).astype(int);grid[y:Y+1,x:X+1]=1
for k in range(32,2,-1):
 a=np.argwhere(np.lib.stride_tricks.sliding_window_view(grid,(k,k)).sum((-2,-1))==0)
 if len(a):print('empty',k,a[0]);break
print(grid.mean())
