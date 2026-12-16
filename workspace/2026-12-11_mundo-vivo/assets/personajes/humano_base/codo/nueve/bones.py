import bpy
sc=bpy.context.scene
print([o.name for o in sc.objects if o.type=='MESH'])
for b in bpy.data.objects['Humano'].pose.bones:
 if 'Arm' in b.name or 'Shoulder' in b.name or 'Elbow' in b.name or 'Hand' in b.name or 'Chest' in b.name:print(b.name,b.parent.name, b.head,b.tail,[(c.type,c.influence) for c in b.constraints])
