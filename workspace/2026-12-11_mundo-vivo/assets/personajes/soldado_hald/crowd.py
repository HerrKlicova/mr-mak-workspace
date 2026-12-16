"""Run with py, then Blender --factory-startup -b -P crowd.py from this directory.
HALD points at the game soldier folder. Set LOD1 and LOD2 to rebudget."""
import os,sys
from pathlib import Path
src=Path(os.environ['HALD']).resolve()
atlas=src/'T_Hald_Multitud_Albedo.png'
tiles='Cabeza Torso Brazos Piernas Botas Cinturon Tabardo Bufanda Cuerpo Farol lining Glass'.split()
if 'bpy' not in sys.modules and not hasattr(sys,'executable_blender') and not sys.executable.lower().endswith('blender.exe'):
 from PIL import Image,ImageOps
 a=Image.new('RGB',(2048,2048))
 for i,k in enumerate(tiles):
  if i<10:
   im=Image.open(next(src.glob('T_Hald_'+k+'_*lbedo.png'))).convert('RGB').resize((496,496),Image.Resampling.LANCZOS)
  else: im=Image.new('RGB',(496,496),['#412d20','#ffb43c'][i-10])
  import numpy as np
  a.paste(Image.fromarray(np.pad(np.array(im),((8,8),(8,8),(0,0)),mode='edge')),((i%4)*512,1536-(i//4)*512))
 a.save(atlas)
 sys.exit()
import bpy,bmesh
op=bpy.ops
op.wm.read_factory_settings(use_empty=True)
op.import_scene.fbx(filepath=str(src/'SK_Hald_TPose.fbx'),use_anim=False)
scene=bpy.context.scene
rig=bpy.data.objects['Humano']
def active(o):
 op.object.select_all(action='DESELECT')
 o.select_set(True)
 bpy.context.view_layer.objects.active=o
active(rig)
op.object.mode_set(mode='EDIT')
for bone in list(rig.data.edit_bones):
 if bone.name.startswith('DYN_'):rig.data.edit_bones.remove(bone)
op.object.mode_set(mode='OBJECT')
mat=bpy.data.materials.new('M_Hald_Multitud')
mat.use_nodes=True
mat.use_backface_culling=True
node=mat.node_tree.nodes.new('ShaderNodeTexImage')
# FBX writes an absolute fallback as well as a relative texture path.
import shutil
stage=Path(os.environ.get("HALD_STAGE","C:/Dev/_tmp_mv/HaldExport"))
stage.mkdir(exist_ok=True,parents=True)
shutil.copyfile(atlas,stage/atlas.name)
node.image=bpy.data.images.load(str(stage/atlas.name))
node.location=(-560,320)
mat.node_tree.links.new(node.outputs[0],mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'])
parts=[]
for o in list(scene.objects):
 if o.type!='MESH':continue
 k=o.name.split('_')[2] if o.name.startswith('SK_') else {'Hald_Frame':'Farol','Waist lining':'lining','Glass':'Glass'}.get(o.name)
 if not k:
  bpy.data.objects.remove(o,do_unlink=True)
  continue
 o.name=k
 i=tiles.index(k)
 mesh=o.data
 mesh.materials.clear()
 mesh.materials.append(mat)
 uv=mesh.uv_layers.active or mesh.uv_layers.new()
 uv.name='Atlas'
 for p in uv.data:
  x,y=p.uv if i<10 else (.5,.5)
  p.uv=((i%4*512+8+x*496)/2048,(i//4*512+8+y*496)/2048)
 for v in mesh.vertices:
  for a in list(v.groups):
   name=o.vertex_groups[a.group].name
   if name.startswith('DYN_'):
    dest='Chest' if 'Bufanda' in name else 'Hips'
    (o.vertex_groups.get(dest) or o.vertex_groups.new(name=dest)).add([v.index],a.weight,'ADD')
 for group in list(o.vertex_groups):
  if group.name.startswith('DYN_'):o.vertex_groups.remove(group)
 # Reconnect FBX split vertices before reducing, retaining per-loop UVs.
 bm=bmesh.new()
 bm.from_mesh(mesh)
 bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00002)
 bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
 bm.to_mesh(mesh)
 bm.free()
 print('piece',k,len(mesh.vertices),len(mesh.loop_triangles))
 parts.append(o)
# Per-part silhouette budgets, including both sides of the cloth.
budgets=[[900,1140,1450,980,810,660,680,480,460,260,84,96],[210,280,310,230,200,210,220,90,60,116,32,28]]
for level,weights in enumerate(budgets,1):
 goal=int(os.getenv('LOD'+str(level),sum(weights)))
 items=[]
 for source in parts:
  o=source.copy()
  o.data=source.data.copy()
  scene.collection.objects.link(o)
  active(o)
  for m in list(o.modifiers):o.modifiers.remove(m)
  # Drop tiny isolated rivets before collapse so larger shells retain their budget.
  bm=bmesh.new()
  bm.from_mesh(o.data)
  seen=set()
  drop=[]
  for v in bm.verts:
   if v in seen:continue
   island=[v]
   seen.add(v)
   for p in island:
    for edge in p.link_edges:
     other=edge.other_vert(p)
     if other not in seen:
      seen.add(other)
      island.append(other)
   if source.name=='Torso' and len(island)>120:
    # Treat a separate shoulder cap as one plate, including its inner rim.
    points=[o.matrix_world@v.co for v in island]
    if min(v.z for v in points)>1.34 and min(abs(v.x) for v in points)>.1:
     side='_L' if points[0].x>0 else '_R'
     print('plate',side,len(points))
     layer=bm.verts.layers.deform.active
     for p in island:
      p[layer].clear()
      for bone,w in [('Shoulder',.78),('UpperArm',.22)]:
       p[layer][o.vertex_groups[bone+side].index]=w
   if len(island)<(24 if level==1 else {"Cinturon":120,"Farol":31,"Tabardo":300}.get(source.name,58)):drop.extend(island)
  bmesh.ops.delete(bm,geom=drop,context='VERTS')
  bm.to_mesh(o.data)
  bm.free()
  if source.name in ('Brazos','Cuerpo'):
   # Spread the bend over the outside of the elbow and keep the cuff together.
   for v in o.data.vertices:
    x,y,z=o.matrix_world@v.co
    if not (.45<abs(x)<.69 and z>1.24):continue
    radius=.082+.030*max(-1,min(1,y/.065))
    amount=min(1,max(0,.5+(abs(x)-.568)/(2*radius)))
    amount=amount*amount*(3-2*amount)
    side='_L' if x>0 else '_R'
    for group in o.vertex_groups:group.remove([v.index])
    for name,value in [('UpperArm',1-amount),('LowerArm',amount)]:
     if value>0:o.vertex_groups[name+side].add([v.index],value,'REPLACE')
  if source.name=='Tabardo':
   for v in o.data.vertices:
    x,y,z=o.matrix_world@v.co
    amount=min(1,max(0,(1.02-z)/.41))
    # Ease the front away from the knees and soften the blend at the centre.
    v.co.z+=amount*.048*min(1,max(0,(-y-.04)/.10))
    for group in o.vertex_groups: group.remove([v.index])
    side=min(1,max(0,.5+x/.19))
    follow=amount*.87
    for name,value in [('Hips',1-follow),('UpperLeg_L',follow*side),('UpperLeg_R',follow*(1-side))]:
     if value>0:(o.vertex_groups.get(name) or o.vertex_groups.new(name=name)).add([v.index],value,'REPLACE')
  m=o.modifiers.new('Budget','DECIMATE')
  m.use_collapse_triangulate=True
  m.ratio=min(1,goal/sum(weights)*weights[tiles.index(source.name)]/len(o.data.loop_triangles)/(2 if source.name=='Tabardo' else 1))
  op.object.modifier_apply(modifier=m.name)
  bm=bmesh.new()
  bm.from_mesh(o.data)
  bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_area()<1e-10],context='FACES')
  bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
  bm.to_mesh(o.data)
  bm.free()
  if source.name=='Tabardo':
   bm=bmesh.new()
   bm.from_mesh(o.data)
   dupe=bmesh.ops.duplicate(bm,geom=list(bm.faces))['geom']
   bmesh.ops.reverse_faces(bm,faces=[f for f in dupe if isinstance(f,bmesh.types.BMFace)])
   bm.to_mesh(o.data)
   bm.free()
  items.append(o)
 active(items[0])
 for o in items:o.select_set(True)
 op.object.join()
 o=items[0]
 o.name=o.data.name='SK_Hald_Multitud_LOD'+str(level)
 o.modifiers.new('Humano','ARMATURE').object=rig
 op.object.vertex_group_limit_total(group_select_mode='ALL',limit=4)
 op.object.vertex_group_normalize_all(lock_active=False)
 assert all(abs(sum(a.weight for a in v.groups)-1)<1e-4 for v in o.data.vertices)
 o.data.validate(verbose=True)
 o.data.update()
 o.data.calc_loop_triangles()
 print('RESULT',o.name,len(o.data.vertices),len(o.data.loop_triangles),len(o.data.materials),len(rig.data.bones))
 rig.select_set(True)
 bpy.context.view_layer.objects.active=rig
 op.export_scene.fbx(filepath=str(stage/(o.name+'.fbx')),use_selection=True,object_types={'ARMATURE','MESH'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,add_leaf_bones=False,path_mode='RELATIVE')
 shutil.copyfile(stage/(o.name+'.fbx'),src/(o.name+'.fbx'))
 op.export_scene.gltf(filepath=str(Path.cwd()/(o.name+'.glb')),use_selection=True,export_animations=False,export_format='GLB')
 if level==2:o.hide_set(True);o.hide_render=True
for o in parts:o.hide_set(True);o.hide_render=True
rig.hide_set(True)
node.image.filepath=str(atlas)
node.image.pack()
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.shading.color_type='TEXTURE'
  a.spaces.active.region_3d.view_distance=3
  a.spaces.active.region_3d.view_location=(0,0,.93)
bpy.context.preferences.filepaths.save_version=0
op.wm.save_as_mainfile(filepath=str(Path.cwd()/'Hald_Multitud.blend'))
