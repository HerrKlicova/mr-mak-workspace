import bpy,os,math,bmesh,importlib
from mathutils import Vector
cmd=importlib.import_module(next(k for k in bpy.context.preferences.addons.keys() if k.endswith(".marso"))+'.bridge.commands')
print(cmd.execute('sync_projects',{}))
print(next(c for c in cmd.all_commands() if c.name=='list_studio_projects').describe())
