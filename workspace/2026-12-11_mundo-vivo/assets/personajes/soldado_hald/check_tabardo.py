import bpy,os,math,bmesh,importlib
from mathutils import Vector
o=next(o for o in bpy.context.scene.objects if 'Tabardo' in o.name and o.type=='MESH')
bm=bmesh.new();bm.from_mesh(o.data)
print(o.name,len(bm.faces),'open edges',sum(e.is_boundary for e in bm.edges))
for z in [.55,.65,.75,.85,.95]:
 a=[o.matrix_world@v.co for v in bm.verts if abs((o.matrix_world@v.co).z-z)<.035 and abs((o.matrix_world@v.co).x)<.074]
 print(z,len(a),min([v.y for v in a],default=0),max([v.y for v in a],default=0))
