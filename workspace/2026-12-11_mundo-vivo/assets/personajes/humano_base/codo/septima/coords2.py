import bpy
sc=bpy.context.scene
o=bpy.data.objects['Humano_Hand_R'];o.modifiers[-1].show_viewport=False
for f in [126,190]:
 sc.frame_set(f);ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());vs=ev.data.vertices
 signs=[v.index for v in o.data.vertices if any(o.vertex_groups[g.group].name=='Thumb_3_R' for g in v.groups)]
 start=max(signs)-239;print("start",start,len(vs),len(o.data.vertices))
 for j in [0,6,8]:
  print(f,j,' '.join('/'.join(str(round(x)) for x in (-v.x*1000,v.y*1000,v.z*1000-1407)) for v in [vs[start+i*12+j].co for i in range(3,10)]))

