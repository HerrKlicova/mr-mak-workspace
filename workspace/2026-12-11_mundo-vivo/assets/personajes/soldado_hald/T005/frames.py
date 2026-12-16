# Run from the soldier folder with Blender 5.2 in background on Hald_Rig.blend.
import bpy,sys,math,os
from pathlib import Path
from mathutils import Matrix,Vector
s=bpy.context.scene
size=int(sys.argv[-1])
out=Path(os.environ.get('HALD_OUTPUT',Path(__file__).parent))
rig=bpy.data.objects['Humano']
s.frame_set(1)
rig.animation_data_clear()
with bpy.data.libraries.load(str(Path('../../unity-ready/ascua/Ascua_Hald_editable.blend').resolve())) as (src,dst):
 dst.objects=['SM_Ascua_Hald']
prop=dst.objects[0]
s.collection.objects.link(prop)

s.render.engine='CYCLES'
s.cycles.samples=4 if size<800 else 16
s.cycles.use_denoising=True
s.render.resolution_x=s.render.resolution_y=size
s.render.resolution_percentage=100
s.render.film_transparent=False
s.camera.data.type='ORTHO'
s.camera.data.ortho_scale=2.36
s.world=bpy.data.worlds.new('Studio grey')
s.world.color=(.5,.51,.53)
bpy.ops.mesh.primitive_plane_add(size=200)
ground=bpy.context.object
mat=bpy.data.materials.new('Studio')
ground.data.materials.append(mat)
mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF')
p.inputs['Base Color'].default_value=(.18,.19,.2,1)
p.inputs['Emission Color'].default_value=(.32,.34,.36,1)
p.inputs['Emission Strength'].default_value=1
# Round the ends of the rigid glove fingers for this still only.
for v in bpy.data.objects['SK_Hald_Brazos_color'].data.vertices:
 x,y,z=v.co
 if x<-.9 and y>-.063:
  t=(-x-.9)/.031
  radius=z-1.346
  v.co.x=-.9-radius*math.sin(t)
  v.co.z=1.346+radius*math.cos(t)
def rot(axis,d):return Matrix.Rotation(math.radians(d),4,axis)
def pose(n,x=0,y=0,z=0):
 b=rig.pose.bones[n]
 m=b.bone.matrix_local.to_3x3().to_4x4()
 b.matrix_basis=m.inverted()@rot('X',x)@rot('Z',z)@rot('Y',y)@m
for name in ['Run','Guard','Side','Sprint']:
 if '--sprint' in sys.argv and name!='Sprint':continue
 run=name in ['Run','Sprint']
 fast=name=='Sprint'
 side=name=='Side'
 for b in rig.pose.bones:b.matrix_basis=Matrix.Identity(4)
 for suffix,d in [('L',1),('R',-1)]:
  left=d==1
  pose('Shoulder_'+suffix,y=8*d)
  pose('UpperArm_'+suffix,x=((4 if fast else 12) if left else -22) if run else 9,y=62*d)
  pose('LowerArm_'+suffix,z=(-d)*(((72 if fast else 58) if left else 58) if run else 100))
  pose('UpperLeg_'+suffix,x=((-18 if fast else -21) if left else (5 if fast else 8)) if run else (-17 if side else (-26 if left else -4)),y=-d*(7 if side else 1))
  pose('LowerLeg_'+suffix,x=(19 if left else (83 if fast else 48)) if run else 31)
  pose('Foot_'+suffix,x=(-1 if left else -26) if run else (-14 if side else (-5 if left else -25)))
 pose('Spine',x=13 if fast else 6 if run else 3)
 pose('Chest',x=9 if fast else 0,z=-6 if run else 0)
 pose('Neck',x=-8 if fast else -3)
 bpy.context.view_layer.update()
 pt=rig.pose.bones['Hand_R'].matrix@Vector((0,.072,-.056))
 prop.matrix_world=Matrix.Translation(pt)@rot('X',74 if run else 24)@rot('Y',-4 if run else -26)@rot('Z',-45 if run else 4)
 bpy.context.view_layer.update()
 boots=bpy.data.objects['SK_Hald_Botas_color'].evaluated_get(bpy.context.evaluated_depsgraph_get())
 floor=min((boots.matrix_world@v.co).z for v in boots.data.vertices)
 ground.location.z=floor-.0002
 s.camera.location=(0 if side else -3.55 if fast else -6.5 if run else -3.1,-5,1.58)
 s.camera.rotation_euler=(Vector((-.04,-.19 if run else -.05,.93))-s.camera.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(out/('Hald_'+name+('_preview' if size<800 else '')+'.png'))
 bpy.ops.render.render(write_still=True)
