import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
objs=[o for o in s.objects if o.type=='MESH']
for o in objs:
 m=o.data;b=bmesh.new();b.from_mesh(m)
 print(o.name,len(m.vertices),len(m.loop_triangles),sum(e.is_boundary for e in b.edges),sum(len(e.link_faces)>2 for e in b.edges),sum(f.calc_area()<1e-10 for f in b.faces),o.parent and o.parent.name,tuple(round(x,2) for x in o.location))
 b.free()
