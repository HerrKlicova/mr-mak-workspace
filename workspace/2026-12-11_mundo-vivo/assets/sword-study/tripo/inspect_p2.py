import bpy,sys,os,math,bmesh
assert bpy.app.background, 'Run in a separate Blender background process'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from collections import Counter
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.fbx_import(filepath=os.path.abspath('Ascua_P2.fbx'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
for o in meshes:
    m=o.data
    print(o.name,tuple(o.dimensions),tuple(o.location),tuple(o.rotation_euler),len(m.vertices),Counter(len(f.vertices) for f in m.polygons),len(m.loop_triangles),len(m.uv_layers),len(m.materials))
    bm=bmesh.new();bm.from_mesh(m)
    print('non manifold',sum(not e.is_manifold for e in bm.edges),'degenerate',sum(f.calc_area()<1e-12 for f in bm.faces))
    bm.free()
for i in bpy.data.images: print(i.name,i.size[:],bool(i.packed_file))

assert len(meshes)==1
s=bpy.context.scene
o.name='Ascua_Hald_P2'
bpy.context.view_layer.objects.active=o
o.select_set(True)
bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
o.rotation_euler.z=-math.pi/2
bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
V=[v.co.copy() for v in m.vertices]
lo=Vector([min(v[i] for v in V) for i in range(3)])
hi=Vector([max(v[i] for v in V) for i in range(3)])
for v in m.vertices:v.co=(v.co-(lo+hi)/2)/(hi.z-lo.z)
m.update()
print('width by height',[(i,round(max([abs(v.co.x) for v in m.vertices if i/10<=v.co.z<(i+1)/10] or [0]),3)) for i in range(-5,5)])
bm=bmesh.new();bm.from_mesh(m)
stats=Counter(len(e.link_faces) for e in bm.edges)
verts=set(bm.verts);parts=[]
while verts:
    queue=[verts.pop()];count=0
    while queue:
        v=queue.pop();count+=1
        for e in v.link_edges:
            w=e.other_vert(v)
            if w in verts:verts.remove(w);queue.append(w)
    parts.append(count)
print('components',sorted(parts,reverse=True)[:18], 'edges',stats,'bad winding',sum(e.is_manifold and not e.is_contiguous for e in bm.edges))
edges=[e for e in bm.edges if e.is_boundary]
print('OPEN',Counter(round(v.co.z,2) for e in edges for v in e.verts))
print('UV',min(min(p.uv) for p in m.uv_layers.active.data),max(max(p.uv) for p in m.uv_layers.active.data))
print('triangles with collapsed UV',sum(abs((b-a).cross(c-a))<1e-12 for t in m.loop_triangles for a,b,c in [[m.uv_layers.active.data[l].uv for l in t.loops]]))
print('split vertex estimate',len(set((l.vertex_index,*m.uv_layers.active.data[l.index].uv,*[round(x,5) for x in m.corner_normals[l.index].vector]) for l in m.loops)))
bm.free()
print('mats',[(n.type,n.name) for n in o.active_material.node_tree.nodes])
s.unit_settings.system='METRIC'
s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=True
s.render.resolution_x=1200;s.render.resolution_y=900;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Studio gray');s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.24,.27,.31,1)
s.view_settings.view_transform='Standard'
bpy.ops.object.camera_add(location=(0,-3,0),rotation=(math.pi/2,0,0))
cam=s.camera=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=1.44
def light(pos,power,size):
    bpy.ops.object.light_add(type='AREA',location=pos)
    a=bpy.context.object;a.data.energy=power;a.data.shape='DISK';a.data.size=size
    a.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler()
light((-1.4,-1.7,1.4),65,2);light((1,-1,.3),35,1.5);light((0,1.3,1),50,1)
s.render.filepath=os.path.abspath('review.png')
s.render.image_settings.file_format='PNG'
s.render.use_persistent_data=False
bpy.context.preferences.filepaths.save_version=0
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
cam.data.ortho_scale=1.44
bpy.ops.file.pack_all()
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.region_3d.view_distance=1.6
            space.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
            space.region_3d.view_perspective='ORTHO'
            space.shading.color_type='TEXTURE'
            space.overlay.show_overlays=False
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('Ascua_P2.blend'))
def mat(name,color,metal=0):
    a=bpy.data.materials.new(name);a.use_nodes=True
    p=a.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.32
    return a
clay=mat('Clay',(.27,.29,.32));ink=mat('Wire',(.01,.017,.024))
for j,angle in enumerate([0,45,180,90,0]):
    a=o.copy();s.collection.objects.link(a);a.location.x=[-.55,-.25,.04,.24,.50][j];a.rotation_euler.z=math.radians(angle)
    if j in (1,4):
        a.data=m.copy();a.data.materials[0]=clay
    if j==4:
        w=a.copy();w.data=a.data.copy();s.collection.objects.link(w);w.data.materials[0]=ink;mod=w.modifiers.new('Edges','WIREFRAME');mod.thickness=.0011;mod.offset=1;mod.use_even_offset=False
o.hide_render=True
bpy.ops.render.render(write_still=True)

