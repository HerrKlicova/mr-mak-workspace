import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
for z in [1.63,1.665,1.69,1.73,1.77]:
 print(z,[round(parts['Cuerpo'].ray_cast((x,-1,z),(0,1,0))[1].y*1000) for x in [0,.03,.05,.07]])
