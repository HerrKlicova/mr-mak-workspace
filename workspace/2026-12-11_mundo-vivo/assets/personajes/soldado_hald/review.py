import bpy,bmesh,glob,math,os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=2
s.cycles.use_denoising=True
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.32,.32,.32)
for i,f in enumerate(sorted(glob.glob('SK*raw.glb'))):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f))
 o=bpy.context.object
 bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
 o.rotation_euler.z=math.pi/2 if f.find('Farol')<0 else 0
 m=o.data
 b=bmesh.new()
 b.from_mesh(m)
 bmesh.ops.remove_doubles(b,verts=list(b.verts),dist=.000001)
 left=set(b.verts)
 parts=[]
 while left:
  q=[left.pop()]
  n=0
  while q:
   v=q.pop()
   n+=1
   for e in v.link_edges:
    w=e.other_vert(v)
    if w in left:left.remove(w);q.append(w)
  parts.append(n)
 print('QA',f,len(m.loop_triangles),len(m.uv_layers),sum(e.is_boundary for e in b.edges),sorted(parts,reverse=True)[:8],tuple(round(x,3) for x in o.dimensions))
 b.free()
 o.name=f[:-8]
 m.materials.clear()
 bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS')
 o.scale*=1.8/max(o.dimensions)
 o.location=(2*(i%5)-4,0,1-2*(i//5))
bpy.ops.object.camera_add(location=(0,-12,0),rotation=(math.pi/2,0,0))
s.camera=bpy.context.object
s.camera.data.type='ORTHO'
s.camera.data.ortho_scale=10
bpy.ops.object.light_add(type='AREA',location=(-3,-5,6))
l=bpy.context.object
l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
l.data.energy=900
l.data.size=4
s.render.resolution_x=1400
s.render.resolution_y=600
s.render.resolution_percentage=100
s.render.filepath=os.path.abspath('front.png')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Inspection.blend'))
bpy.ops.render.render(write_still=True)
