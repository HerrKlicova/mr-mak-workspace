import bpy,math,os,bmesh
from pathlib import Path
from mathutils import Vector
assert bpy.app.background
base=Path(__file__).resolve().parent
os.chdir(base)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
bpy.ops.wm.fbx_import(filepath=str(base/'Ascua_Manual.fbx'))
manual=[o for o in s.objects if o.type=='MESH']
print('roundtrip',len(manual),sum(len(o.data.vertices) for o in manual),sum(len(o.data.loop_triangles) for o in manual),sum(len(o.data.uv_layers) for o in manual))
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
sets=[]
for path in ('../tripo/Ascua_P2.blend','Ascua_Manual.blend'):
    with bpy.data.libraries.load(str((base/path).resolve())) as (fr,to):
        to.objects=fr.objects
    group=[o for o in to.objects if o.type=='MESH']
    sets.append(group)
    print(path, sum(len(set((l.vertex_index,*m.uv_layers.active.data[l.index].uv,*[round(x,5) for x in m.corner_normals[l.index].vector]) for l in m.loops)) for m in [o.data for o in group]))
s.unit_settings.system='METRIC'
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True
s.render.resolution_x=1728;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Studio gray');s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.075,.097,.123,1)
s.view_settings.view_transform='Standard'
bpy.ops.object.camera_add(location=(0,-3,0),rotation=(math.pi/2,0,0))
cam=s.camera=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=1.958
def light(pos,power,size):
    bpy.ops.object.light_add(type='AREA',location=pos)
    a=bpy.context.object;a.data.energy=power;a.data.shape='DISK';a.data.size=size
    a.rotation_euler=(-Vector(pos)).to_track_quat('-Z','Y').to_euler()
light((-1.4,-1.7,1.4),47,2);light((1,-1,.3),23,1.5);light((0,1.3,1),50,1)
s.render.filepath=os.path.abspath('comparison.png')
s.render.image_settings.file_format='PNG'
s.render.use_persistent_data=False
bpy.context.preferences.filepaths.save_version=0
def mat(name,color,metal=0):
    a=bpy.data.materials.new(name);a.use_nodes=True
    p=a.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=.32
    return a
clay=mat('Clay',(.27,.29,.32));ink=mat('Wire',(.01,.017,.024))

title=bpy.data.materials.new('Labels');title.use_nodes=True
tree=title.node_tree;em=tree.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.85,.88,.92,1);tree.links.new(em.outputs[0],tree.nodes.get('Material Output').inputs[0])
def label(x,z,txt,size):
    bpy.ops.object.text_add(location=(x,-.15,z),rotation=(math.pi/2,0,0))
    fo=bpy.context.object.data;fo.body=txt;fo.align_x='CENTER';fo.align_y='CENTER';fo.size=size;fo.materials.append(title)
for i,(angle,caption) in enumerate([(0,'FRONT'),(50,'50 DEG'),(0,'WIREFRAME')]):
    label((i-1)*.65,.554,caption,.029)
    for k,group in enumerate(sets):
        x=(i-1)*.65+(k-.5)*.298
        label(x,-.551,['TRIPO  P2','MANUAL'][k],.026)
        for obj in group:
            a=obj.copy();a.parent=None;a.data=obj.data.copy();s.collection.objects.link(a)
            a.location=(x,0,0);a.rotation_euler=(0,0,math.radians(angle))
            a.data.materials.clear();a.data.materials.append(clay)
            if i==2:
                w=a.copy();w.data=a.data.copy();s.collection.objects.link(w);w.data.materials[0]=ink;mod=w.modifiers.new('Edges','WIREFRAME');mod.thickness=.0011;mod.offset=1;mod.use_even_offset=False
bpy.ops.render.render(write_still=True)

