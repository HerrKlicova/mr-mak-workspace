import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
parts={a.name.split('_')[2]:a for a in s.objects if a.name.startswith('SK_Hald_')}
def section(m,z):
 pts=[]
 for e in m.edges:
  a,b=[m.vertices[i].co for i in e.vertices]
  if min(a.z,b.z)<=z<max(a.z,b.z) and a.x>0:pts.append(a.lerp(b,(z-a.z)/(b.z-a.z)))
 return [round(f(k)*1000) for k in list(zip(*pts))[:2] for f in (min,max)]
for i in [3,6,9,12,16,20,24,28,32,35,38,40,43,46,49,52,55,58]:
 print(i,*[section(parts[k].data,i/100) for k in ['Cuerpo','Piernas','Botas']])
