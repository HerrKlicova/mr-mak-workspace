import bpy,sys,math
from pathlib import Path
from mathutils import Vector as V
base=Path(__file__).parent
for q in sys.argv[sys.argv.index('--')+1:]:
 name,nums=q.split(':')
 bpy.ops.wm.open_mainfile(filepath=str(base/('Trabajo_'+name+'.blend')))
 s=bpy.context.scene
 s.render.resolution_percentage=42;s.cycles.samples=2
 r=bpy.data.objects['Humano'];B=r.pose.bones
 for num in nums.split(','):
  s.frame_set(int(num)+1)
  if name=='Cargar':s.camera.location.y-=1.219*int(num)/38
  s.render.filepath=str(base/name.lower()/('f'+num+'.png'))
  bpy.ops.render.render(write_still=True)
  if name=='Cargar':s.camera.location.y+=1.219*int(num)/38
