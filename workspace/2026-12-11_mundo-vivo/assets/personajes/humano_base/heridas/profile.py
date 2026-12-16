import bpy,pathlib
D=pathlib.Path(__file__).parent
for tag in ['Humano','Humana']:
 bpy.ops.wm.open_mainfile(filepath=str(D.parent/(tag+'_Modular.blend')))
 o=bpy.data.objects[tag+'_Forearm_R']
 for x in range(680,825,10):
  p=[v.co for v in o.data.vertices if abs(-v.co.x*1000-x)<=5]
  if p:print(tag,x,*[tuple(round(q*1000) for q in (min(a),max(a))) for a in zip(*p)])
