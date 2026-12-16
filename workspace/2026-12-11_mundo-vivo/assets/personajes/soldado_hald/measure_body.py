import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
for v in [0,.08,.16,.28,.4,.5,.6,.75,.9]:
 vs=[p.co.y for p in parts['Cuerpo'].data.vertices if abs(p.co.z-v)<.025]
 print(v,min(vs),max(vs))
for x in [.3,.55,.72,.84,.94]:
 for k in ['Cuerpo','Brazos']:
  vs=[p.co for p in parts[k].data.vertices if abs(p.co.x-x)<.035 and p.co.z>1.3]
  print(x,k,[(round(min(i),3),round(max(i),3)) for i in zip(*vs)])
