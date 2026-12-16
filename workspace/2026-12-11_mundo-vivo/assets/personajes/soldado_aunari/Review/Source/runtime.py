import bpy as b, os, numpy as np
out=os.path.abspath('Game')
os.makedirs(out,exist_ok=True)
s=b.context.scene
rig=next(o for o in s.objects if o.type=='ARMATURE')
objs=sorted([o for o in s.objects if o.type=='MESH' and o.name.startswith('Aunari_')],key=lambda o:o.name)
def select(ls):
 b.ops.object.select_all(action='DESELECT')
 for o in ls:o.select_set(True)
 b.context.view_layer.objects.active=ls[0]
def export(name,ls):
 select([rig]+ls)
 b.ops.export_scene.fbx(filepath=os.path.join(out,name+'.fbx'),use_selection=True,add_leaf_bones=False,bake_anim=False,path_mode='STRIP',use_mesh_modifiers=True,apply_scale_options='FBX_SCALE_UNITS')
names='Cabeza Casco Nuca Coraza Hombreras Camisa Faldon Pantalon Botas Guantes Cinturon Bolsa'.split()
atlas=np.ones((2048,2048,4),np.float32)
for j,o in enumerate(objs):
 i=int(o.name.split('_')[1])
 o.name='SK_Aunari_'+names[i-1]+'_01'
 mat=o.active_material;mat.name='M_Aunari_'+names[i-1]
 im=next(n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE').image
 im.unpack(method='REMOVE') if im.packed_file else None
 im.scale(2048,2048)
 im.filepath_raw=os.path.join(out,'T_Aunari_'+names[i-1]+'.png')
 im.file_format='PNG';im.save()
 px=np.empty((2048,2048,4),np.float32);im.pixels.foreach_get(px.ravel())
 x,y=j%4*512,j//4*512
 atlas[y:y+512,x:x+512]=px.reshape(512,4,512,4,4).mean(axis=(1,3))
 print('PART',o.name,len(o.data.vertices),len(o.data.polygons))
export('SK_Aunari_TPose',objs)
belt=objs[10]
if len(belt.data.materials)>1:
 import bmesh
 bm=bmesh.new();bm.from_mesh(belt.data)
 bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index==1],context='FACES')
 bm.to_mesh(belt.data);bm.free()
 belt.data.materials.pop(index=1)
a=b.data.images.new('Multitud',2048,2048,alpha=False)
a.pixels.foreach_set(atlas.ravel());a.filepath_raw=os.path.join(out,'T_Aunari_Multitud.png');a.file_format='PNG';a.save()
mat=b.data.materials.new('M_Aunari_Multitud')
for j,o in enumerate(objs):
 for l in o.data.uv_layers.active.data:
  l.uv=((j%4+l.uv.x)/4,(j//4+l.uv.y)/4)
 o.data.materials.clear();o.data.materials.append(mat)
 select([o])
 b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.remove_doubles(threshold=.00005);b.ops.object.mode_set(mode='OBJECT')
select(objs);b.ops.object.join();o=b.context.object
for level,ratio in [(1,.34),(2,.38)]:
 o.name='SK_Aunari_Multitud_LOD%d'%level
 mod=o.modifiers.new('Reduction','DECIMATE');mod.ratio=ratio;mod.use_collapse_triangulate=True
 b.context.view_layer.objects.active=o;b.ops.object.modifier_apply(modifier=mod.name)
 print('LOD',level,len(o.data.polygons))
 export(o.name,[o])












