import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
for k in ['Cinturon','Tabardo']:
 for y in range(-18,10,3):
  print(k,y,[min([round(v.co.x*100,1) for v in parts[k].data.vertices if abs(v.co.y-y/100)<.018 and abs(v.co.z-z)<.03]+[0]) for z in [1.15,1.1,1.05,1,.95,.85]])
for z in [.04,.18,.38]:
 vs=[v.co for v in parts['Botas'].data.vertices if v.co.x>0 and abs(v.co.z-z)<.025];print(z,[(min(x),max(x)) for x in zip(*vs)])
