import bpy,math
from mathutils import Quaternion as Q,Vector as V
from mathutils.bvhtree import BVHTree as B
s=bpy.context.scene;s.frame_set(190);o=bpy.data.objects['Humano_XR_Right'];rig=o.parent;bs=rig.pose.bones
bb=bs['Thumb_Proximal_R'];bc=bs['Thumb_Distal_R'];start=bb.matrix.copy();end=bc.rotation_quaternion.copy()
for j in range(0,23):
 mat=Q((0,-1,0),math.radians(j*.5)).to_matrix().to_4x4()@start;mat.translation=start.translation
 bb.matrix=mat;bpy.context.view_layer.update()
 dg=bpy.context.evaluated_depsgraph_get();m=o.evaluated_get(dg).data
 if j==0:
  g=[o.vertex_groups[max(v.groups,key=lambda a:a.weight if o.vertex_groups[a.group].name.endswith("_R") else -1).group].name.split('_')[0] for v in m.vertices]
  fs=[[tuple(t.vertices) for t in m.loop_triangles if all(g[k]==n for k in t.vertices)] for n in ('Thumb','Index')]
 a=[v.co.copy()*1000 for v in m.vertices]
 t,i=[B.FromPolygons(a,f,all_triangles=True) for f in fs]
 print('DEG',j*.5,len(t.overlap(i)),round(min(i.find_nearest(v)[3] for v,k in zip(a,g) if k=='Thumb'),3))
