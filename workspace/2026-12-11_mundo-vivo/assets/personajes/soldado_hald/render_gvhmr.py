import bpy,os,math,bmesh,importlib
from mathutils import Vector
from pathlib import Path
s=bpy.context.scene
d=Path('D:/MundoVivo/Mocap/HaldTripo')/'gvhmr'
d.mkdir(exist_ok=True)
s.render.filepath=str(d/'pose')
s.render.use_persistent_data=True
bpy.ops.render.render(animation=True)
