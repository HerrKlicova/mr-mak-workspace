import bpy,os,math,bmesh,importlib
from mathutils import Vector
o=bpy.data.objects['SK_Hald_Tabardo_color'];bm=bmesh.new();bm.from_mesh(o.data)
bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.00001)
print(len(bm.verts),len(bm.faces),sum(e.is_boundary for e in bm.edges))
for y in [-.15,0,.15]:
 fs=[f for f in bm.faces if abs((o.matrix_world@f.calc_center_median()).y-y)<.065 and (o.matrix_world@f.calc_center_median()).z<.87]
 print(y,len(fs),sum((o.matrix_world.to_3x3()@f.normal).y>.5 for f in fs),sum((o.matrix_world.to_3x3()@f.normal).y<-.5 for f in fs))
