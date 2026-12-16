import bpy,os,math,bmesh,importlib
from mathutils import Vector
from mathutils import Matrix,Quaternion
s=bpy.context.scene
rig=bpy.data.objects['Humano']
bpy.ops.import_scene.fbx(filepath='D:/MundoVivo/Mocap/WalkTest/Walk_GVHMR.fbx')
src=bpy.data.objects['Person 1']
def pt(n):return src.matrix_world@src.pose.bones[n].head
for f in range(89,133,4):
 s.frame_set(f)
 print(f,*[tuple(round(x*100) for x in Matrix.Rotation(1.37,3,'Z')@(pt(n)-pt('Hips'))) for n in ('LeftFoot','LeftLeg','RightFoot','LeftHand','RightHand','Neck')])
