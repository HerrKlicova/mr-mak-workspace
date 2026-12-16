import bpy,os,math,bmesh,importlib
from mathutils import Vector
from mathutils import Matrix,Quaternion
s=bpy.context.scene
rig=bpy.data.objects['Humano']
bpy.ops.import_scene.fbx(filepath='D:/MundoVivo/Mocap/WalkTest/Walk_GVHMR.fbx')
src=bpy.data.objects['Person 1']
def pt(n):return src.matrix_world@src.pose.bones[n].head
for f in range(1,136,4):
 s.frame_set(f)
 print(f, *[tuple(round(x*100) for x in pt(n)) for n in ('LeftFoot','RightFoot')],round(pt('Hips').z*100))
s.frame_set(1)
for b in src.pose.bones:
 if 'Hand' not in b.name and 'Right' not in b.name:print(b.name,*[tuple(round(x*100) for x in a) for a in (src.matrix_world@b.bone.head_local,pt(b.name))])
