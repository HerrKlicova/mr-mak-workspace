from pathlib import Path
import bpy,json,numpy as np
from mathutils import Matrix
p=Path(__file__).parent
sc=bpy.context.scene
rig=bpy.data.objects['Humano'];names=np.load(p.parent/'octava/rig.npz')['names'].tolist()
root=rig.data.bones['Hand_R'].matrix_local.inverted()
def mat(a):return [list(row) for row in a]
out=dict(format='XR right hand trial V8',units='metres',fps=sc.render.fps,space='Rest matrices relative to Hand_R. Pose rotations local wxyz. Copy only onto matching rest axes.',shaft_mm=35.5,poses={},bones={},frames={})
for name in names:
 b=rig.data.bones[name]
 out['bones'][name]=dict(parent=b.parent.name,rest=mat(root@b.matrix_local),length=b.length)
for f in range(1,275):
 sc.frame_set(f)
 a=rig.pose.bones['Hand_R'].matrix.inverted()@bpy.data.objects['Martillo'].matrix_world
 out['frames'][f]=dict(rotations=[list(rig.pose.bones[n].rotation_quaternion) for n in names],hammer=mat(a),fold=bpy.data.objects['Humano_XR_Right'].modifiers['Fist folds'].factor)
 if f in (1,54,113,190):out['poses'][{1:'Relax',54:'Fist',113:'Open',190:'Hammer'}[f]]=f
 if f>190:assert out['frames'][f]==out['frames'][190]
(p/'Right-Hand-35.json').write_text(json.dumps(out,separators=(',',':')))
print('HOLD',len(out['frames']),len(names))

