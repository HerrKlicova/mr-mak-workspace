import bpy, numpy as np,json
from pathlib import Path
p=Path(__file__).parent
sc=bpy.context.scene
o=bpy.data.objects['Humano_Hand_R']
def local(v):return np.array([-v[0]*1000,v[1]*1000,(v[2]-1.407)*1000])
cfg=json.loads((p/'hand.json').read_text())
names=list(cfg['digits']);cx,cy,cz=cfg['handle'];radius=cfg['radius']
chains=[[name+'_'+str(j+1)+'_R' for j in range(3)] for name in names]
from mathutils.bvhtree import BVHTree
def inspect(f):
 sc.frame_set(f)
 dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);mesh=ev.to_mesh()
 pts=np.array([local(v.co) for v in mesh.vertices]);dist=np.hypot(pts[:,0]-cx,pts[:,2]-cz)-radius
 tags=[g.name for g in o.vertex_groups]
 sel=np.array([tags[max(v.groups,key=lambda j:j.weight).group] for v in mesh.vertices])
 bones=np.array([k.split('_')[0] for k in sel])
 if f in (185,70,152):
  for k,chain in enumerate(chains):
   print('DETAIL',f,names[k],[(round(float(dist[sel==b].min()),1),pts[sel==b].mean(0).round(1).tolist()) for b in chain[-3:]])
 polys=[t.vertices[:] for t in mesh.polygons]
 tree=BVHTree.FromPolygons(pts,polys)
 pairs=[(i,j) for i,j in tree.overlap(tree) if j>i and not set(polys[i])&set(polys[j])]
 from collections import Counter
 if pairs:print('COLLIDE',f,len(pairs),Counter(tuple(sorted((bones[polys[i][0]],bones[polys[j][0]]))) for i,j in pairs).most_common(5))
 ev.to_mesh_clear()
for frame in (1,35,70,105,152,170,185):inspect(frame)

