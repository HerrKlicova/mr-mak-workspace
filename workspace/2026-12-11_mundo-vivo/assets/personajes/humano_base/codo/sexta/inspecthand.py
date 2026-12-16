import bpy,numpy as np
from pathlib import Path
p=Path(__file__).parent
bpy.ops.wm.open_mainfile(filepath=str(p.parent.parent/'Humano_Modular.blend'))
o=bpy.data.objects['Humano_Hand_R']
print(o.matrix_world,[(i.name,i.type) for i in o.modifiers],o.parent.name)
print([(m.name,[n.image.filepath for n in m.node_tree.nodes if n.type=='TEX_IMAGE']) for m in o.data.materials])
a=np.array([(-v.co.x*1000,v.co.y*1000,v.co.z*1000-1407) for v in o.data.vertices])
np.savez(p/'hand.npz',v=a,e=np.array([e.vertices[:] for e in o.data.edges]))
print(len(a),a.min(0),a.max(0))
for b in o.parent.data.bones:
 if b.name in ('Hand_R','Socket_Arma_R'):print(b.name,b.head_local,b.tail_local)
bpy.ops.import_scene.fbx(filepath=r'C:\Users\USER/.codex/worktrees/t012-humano-base/mundo-vivo/Assets/unity-ready/humano_base/Trabajos/Martillo.fbx')
for item in bpy.context.selected_objects:
 print(item.name,item.type,item.dimensions[:],item.location[:])
