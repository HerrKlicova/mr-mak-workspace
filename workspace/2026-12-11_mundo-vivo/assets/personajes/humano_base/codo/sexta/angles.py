import bpy,csv,math
from pathlib import Path
sc=bpy.context.scene
rig=bpy.data.objects['Humano'];arm=rig.pose.bones
with open(Path(__file__).parent/'angles.csv','w',newline='') as fp:
 out=csv.writer(fp);out.writerow(['frame','finger','joint','bend_deg'])
 for f in range(1,275):
  sc.frame_set(f)
  for n in ('Index','Middle','Ring','Little','Thumb'):
   bones=[arm[n+'_'+str(i)+'_R'] for i in range(1,4)]
   if n!='Thumb':bones.insert(0,arm[n+'_Metacarpal_R'])
   angles=[round(math.degrees(a.vector.angle(b.vector)),2) for a,b in zip(bones,bones[1:])]
   for j,ang in enumerate(angles):out.writerow([f,n,j+1,ang])
   if f in (1,70,190):print('BEND',f,n,angles)
print('PACKED',[(i.name,bool(i.packed_file)) for i in bpy.data.images if i.type=='IMAGE'][:5])
