from mathutils.bvhtree import BVHTree
def inspect(f):
 sc.frame_set(f)
 dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);mesh=ev.to_mesh()
 pts=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',pts)
 pts=pts.reshape(-1,3)*[-1000,1000,1000]-[0,0,1407];dist=np.hypot(pts[:,0]-cx,pts[:,2]-cz)-radius
 tags=[g.name for g in o.vertex_groups]
 sel=np.array([tags[max(v.groups,key=lambda j:j.weight).group] for v in mesh.vertices])
 bones=np.array([k.split('_')[0] for k in sel])
 if f in (190,70,152):
  for k,chain in enumerate(chains):
   print('DETAIL',f,names[k],[(round(float(dist[sel==b].min()),1),pts[sel==b].mean(0).round(1).tolist()) for b in chain[-3:]])
 polys=[t.vertices[:] for t in mesh.polygons]
 tree=BVHTree.FromPolygons(pts,polys)
 pairs=[(i,j) for i,j in tree.overlap(tree) if j>i and not set(polys[i])&set(polys[j])]
 from collections import Counter
 if f in (70,190):
  index_tree=BVHTree.FromPolygons(pts,[q for q in polys if all(bones[z]=='Index' for z in q)])
  print('INDEX THUMB DISTANCE',f,min(index_tree.find_nearest(pts[v])[3] for v in np.where(sel=='Thumb_3_R')[0]))
 if pairs:print('COLLIDE',f,len(pairs),Counter(tuple(sorted((bones[polys[i][0]],bones[polys[j][0]]))) for i,j in pairs).most_common(5))
 if f>=1:
  toolmesh=tool.evaluated_get(dg)
  toolbvh=BVHTree.FromPolygons([local(toolmesh.matrix_world@v.co) for v in toolmesh.data.vertices],[t.vertices[:] for t in toolmesh.data.polygons])
  overlap=tree.overlap(toolbvh)
  if overlap:print('WOOD',f,len(overlap),set(bones[polys[i][0]] for i,j in overlap))
  dist=np.hypot(pts[:,0]-cx,pts[:,2]-(tool.location.z-1.407)*1000)-radius
  if dist.min()<-.1 or f in (152,190):print('HIT',f,round(dist.min(),2),bones[np.argmin(dist)])
 ev.to_mesh_clear()
for frame in range(1,275):inspect(frame)

