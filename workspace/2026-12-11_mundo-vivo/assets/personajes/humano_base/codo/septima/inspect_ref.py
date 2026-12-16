import bpy
print('ASSETS',[(o.name,o.type) for o in bpy.context.scene.objects][:8]);print('ACTS',[a.name for a in bpy.data.actions][:30])
for o in bpy.data.objects:
 if o.type=='ARMATURE':
  print('RIG',o.name,len(o.data.bones),[(b.name,b.parent.name if b.parent else '',round(b.length,4)) for b in o.data.bones if 'thumb' in b.name.lower()][:10])
