import bpy as b,os,mathutils as m
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.fbx(filepath=os.path.abspath('12.fbx'))
for im in b.data.images:print(im.name,im.size[:])
o=next(o for o in b.context.scene.objects if o.type=='MESH')
print(o.name,o.dimensions,len(o.data.polygons))
b.ops.object.select_all(action='DESELECT')
o.select_set(True);b.context.view_layer.objects.active=o
b.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
b.ops.object.transform_apply(location=True,rotation=True,scale=True)
bb=[m.Vector(c) for c in o.bound_box]
center=sum(bb,m.Vector())/8;center.z=min(c.z for c in bb)
size=max(o.dimensions)
for v in o.data.vertices:v.co=(v.co-center)/size
b.ops.export_scene.gltf(filepath=os.path.abspath('D12.glb'),use_selection=True,export_format='GLB')
