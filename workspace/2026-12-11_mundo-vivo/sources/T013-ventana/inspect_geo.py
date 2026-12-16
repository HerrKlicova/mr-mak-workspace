import bpy,bmesh
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='decoded.glb')
o=bpy.context.object
bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.00001)
print(len(bm.verts),len(bm.faces),sum(not e.is_manifold for e in bm.edges))
from mathutils.bvhtree import BVHTree
b=BVHTree.FromBMesh(bm)
for side in [-1,1]:
 for z in [.15,.28,.36,.52,.708,.82]:
  print(side,z,' '.join(str(round(b.ray_cast((side, y/100,z),(-side,0,0))[0].x*1000)) for y in range(-39,40,3)))
print('materials',o.data.materials[:])
un=set(bm.verts)
while un:
 a=un.pop();s={a};q=[a]
 while q:
  for e in (v:=q.pop()).link_edges:
   w=e.other_vert(v)
   if w in un:q.append(w);s.add(w);un.remove(w)
 if len(s)>7:print(len(s),[tuple(round(fn(v.co[i] for v in s),3) for i in range(3)) for fn in (min,max)])
for side in [-1,1]:
 print(side,[(z,round(b.ray_cast((side, .12,z/100),(-side,0,0))[0].x*1000)) for z in [8,10,11,12,13,14,15,82,83,84,85,86,87,88,89]])
