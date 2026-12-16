import bpy, numpy as np,bmesh
from pathlib import Path
p=Path(__file__).parent
def report(o):
 bm=bmesh.new();bm.from_mesh(o.data);bd=sorted(set(v.index for e in bm.edges if e.is_boundary for v in e.verts))
 a=np.array([o.matrix_world@v.co for v in o.data.vertices])*1000
 print(o.name,o.matrix_world,'bounds',a.min(0).round(),a.max(0).round(),'border',len(bd),a[bd][np.argsort(a[bd,0])[:16]].round().astype(int).tolist())
 return bd
sc=bpy.context.scene
o=bpy.data.objects['mesh_Hand_Nails_R'];rig=o.parent
print('RIG',rig.name,rig.matrix_world,[(m.type,m.show_render) for m in o.modifiers])
bd=report(o)
for f in [1,54,134]:
 sc.frame_set(f)
 for b in rig.pose.bones:
  if f==134 or 'Wrist' in b.name:print(b.name, list(map(round,1000*(rig.matrix_world@b.head))))
 ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());a=np.array([ev.matrix_world@v.co for v in ev.data.vertices])*1000
 np.savez(p/f'{f}.npz',a=a,bd=bd,g=[o.vertex_groups[max(v.groups,key=lambda g:g.weight).group].name if v.groups else '-' for v in o.data.vertices],t=[list(t.vertices) for t in ev.data.loop_triangles])
bpy.ops.wm.open_mainfile(filepath=str(p.parent.parent/'Humano_Modular.blend'))
for n in ['Humano_Forearm_R','Humano_Hand_R']:
 o=bpy.data.objects[n];report(o);print([m.name for m in o.data.materials])
print(bpy.data.objects['Humano'].pose.bones['Hand_R'].matrix)

