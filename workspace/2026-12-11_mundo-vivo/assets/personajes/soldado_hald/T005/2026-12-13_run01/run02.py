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
 if abs(x)>.9 and y>-.063:
  t=(abs(x)-.9)/.031
  radius=z-1.346
  v.co.x=math.copysign(.9+radius*math.sin(t),x)
  v.co.z=1.346+radius*math.cos(t)
def rot(axis,d):return Matrix.Rotation(math.radians(d),4,axis)
def pose(n,x=0,y=0,z=0):
 b=rig.pose.bones[n]
 m=b.bone.matrix_local.to_3x3().to_4x4()
 b.matrix_basis=m.inverted()@rot('X',x)@rot('Z',z)@rot('Y',y)@m
for suffix,d in [('L',1),('R',-1)]:
 left=d==1
 pose('Shoulder_'+suffix,y=8*d)
 pose('UpperArm_'+suffix,x=-49 if left else 48,y=68*d)
 pose('LowerArm_'+suffix,z=-d*(82 if left else 72))
 pose('UpperLeg_'+suffix,x=19 if left else -58,y=-d*2)
 pose('LowerLeg_'+suffix,x=57 if left else 56)
 pose('Foot_'+suffix,x=-34 if left else 10)
pose('Spine',x=9)
pose('Chest',x=6,z=-7)
pose('Neck',x=-10)
bpy.context.view_layer.update()
pt=rig.pose.bones['Hand_R'].matrix@Vector((0,.072,-.056))
prop.matrix_world=Matrix.Translation(pt)@rot('X',114)@rot('Y',-15)@rot('Z',-45)
bpy.context.view_layer.update()
boots=bpy.data.objects['SK_Hald_Botas_color'].evaluated_get(bpy.context.evaluated_depsgraph_get())
floor=min((boots.matrix_world@v.co).z for v in boots.data.vertices)
ground.location.z=floor-.11
s.camera.location=(-9,-3,1.35)
s.camera.rotation_euler=(Vector((0,-.045,.93))-s.camera.location).to_track_quat('-Z','Y').to_euler()
s.render.filepath=str(out/('Hald_Run02'+('_preview' if size<800 else '')+'.png'))
bpy.ops.render.render(write_still=True)
