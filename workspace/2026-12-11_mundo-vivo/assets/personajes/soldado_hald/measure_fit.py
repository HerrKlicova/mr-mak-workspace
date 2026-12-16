import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
for k,zs in [('Botas',[.34,.38]),('Piernas',[.37,.43,.88,.99,1.05]),('Tabardo',[.65,.8,.93,1,1.1]),('Cinturon',[.94,1,1.06,1.12,1.18]),('Torso',[1.13,1.19])]:
 for z in zs:
  vs=[v.co for v in parts[k].data.vertices if v.co.x>0 and abs(v.co.z-z)<.022]
  if vs: print(k,z,[(round(min(x)*100),round(max(x)*100)) for x in zip(*vs)])
for a in s.objects:
 if a.type=='MESH' and a not in parts.values():print(a.name,tuple(a.location),a.parent)

