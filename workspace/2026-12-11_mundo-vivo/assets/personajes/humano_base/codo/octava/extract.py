import bpy,numpy as np
from pathlib import Path
p=Path(__file__).parent
rig=bpy.data.objects['Armature'];o=bpy.data.objects['mesh_Hand_Nails_R'];bs=list(rig.pose.bones);names=[b.name for b in bs]
w=np.zeros((len(o.data.vertices),len(bs)))
for v in o.data.vertices:
 for g in v.groups:w[v.index,names.index(o.vertex_groups[g.group].name)]=g.weight
poses=[]
for f in [1,54,134]:
 bpy.context.scene.frame_set(f);poses.append(np.array([b.matrix for b in bs]))
np.savez(p/'rig.npz',names=names,w=w,poses=poses,rest=[b.bone.matrix_local for b in bs],parent=[names.index(b.parent.name) if b.parent else -1 for b in bs],v=[v.co[:] for v in o.data.vertices])
print(names,w.sum(1).min(),w.sum(1).max(),[b.parent.name if b.parent else '' for b in bs])
for b in bs:
 if 'Index' in b.name or 'Thumb' in b.name:print(b.name,b.matrix.to_3x3())
