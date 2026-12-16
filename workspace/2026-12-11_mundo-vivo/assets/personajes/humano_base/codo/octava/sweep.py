exec(open('check.py').read().split('for f in range')[0])
from mathutils import Quaternion as Q
import math
s.frame_set(54);rig=bpy.data.objects['Humano'];r=rig.pose.bones
q={b.name:b.rotation_quaternion.copy() for b in r}
for a in [0,4,8,12,16,20,24]:
 for name,ang in [('Thumb_Metacarpal_R',a),('Index_Proximal_R',2),('Ring_Proximal_R',-1)]:
  b=r[name];b.rotation_quaternion=q[name]@Q((0,0,1) if 'Thumb' in name else (1,0,0),math.radians(ang))
 bpy.context.view_layer.update();f=1
 exec('if True:\n'+open('fast.py').read().split('s.frame_set(f);')[1].replace('dg=bpy',' dg=bpy').split('  for x in range')[0]+'\n'+open('fast.py').read().split('if len(a):print')[1].split('\n',1)[1].split(' if f>=100')[0].replace('if col:',"print(a[0],end=' ');"))
