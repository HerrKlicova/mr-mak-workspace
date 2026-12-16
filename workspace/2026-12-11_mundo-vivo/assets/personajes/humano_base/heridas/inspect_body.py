import bpy, pathlib, bmesh
from mathutils import Vector
D=pathlib.Path(__file__).parent
for tag in ['Humano','Humana']:
 bpy.ops.wm.open_mainfile(filepath=str(D.parent/(tag+'_Modular.blend')))
 for o in bpy.context.scene.objects:
    if o.type=='ARMATURE':
        print(o.name,len(o.data.bones),len(bpy.data.actions))
        for b in o.data.bones:
            if not b.name.endswith('_R'):print(b.name,tuple(round(x,4) for x in o.matrix_world@b.head_local))
    if o.type=='MESH' and not o.name.endswith('_R'):
        pts=[o.matrix_world@v.co for v in o.data.vertices]
        print(o.name,len(pts),[(round(min(x),4),round(max(x),4)) for x in zip(*pts)],list(o.scale))
