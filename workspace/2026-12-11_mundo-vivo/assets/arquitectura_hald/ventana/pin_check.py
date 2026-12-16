import bpy,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.fps=30
bpy.ops.import_scene.gltf(filepath='ARQ_Hald_Ventana_Madera.glb')
s.frame_set(0)
worst=0
for name,sign in [('Postigo_L',1),('Postigo_R',-1)]:
 o=bpy.data.objects[name]
 for level in (.348,.694):
  z=1.021+1.008*(level-.131)/.72
  at=Vector((.455*sign,.139,z))
  for part,rad,h in [(o,.0108,.040),(bpy.data.objects['Marco'],.011,.068)]:
   ring=[v.co.copy() for v in part.data.vertices if abs((part.matrix_world@v.co).z-z-h)<.00001 and abs(((part.matrix_world@v.co)-at).xy.length-rad)<.00001]
   ring=list({tuple(v):v for v in ring}.values())
   assert len(ring)==12,(name,len(ring))
   center=sum(ring,Vector())/len(ring)
   for i in range(121):
    s.frame_set(i)
    worst=max(worst,((part.matrix_world@center)-at).xy.length)
   s.frame_set(0)
print('Axis drift mm',worst*1000)
assert worst<1e-5

