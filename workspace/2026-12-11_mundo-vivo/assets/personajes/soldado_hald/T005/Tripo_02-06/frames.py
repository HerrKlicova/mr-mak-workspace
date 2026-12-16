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
s.cycles.samples=4 if size<800 else 10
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
for name in ['02_Avance','03_Retroceso','04_Izquierda','05_Derecha','06_Esprint']:
 code=int(name[:2])
 sprint=code==6
 lateral=code in (4,5)
 for bone in rig.pose.bones: bone.matrix_basis=Matrix.Identity(4)
 for suffix,d in [('L',1),('R',-1)]:
  left=d==1
  lead=left==(code in (2,4))
  pose('Shoulder_'+suffix,y=8*d)
  if sprint:
   pose('UpperArm_'+suffix,x=-54 if left else 61,y=69*d)
   pose('LowerArm_'+suffix,z=-d*(85 if left else 73))
   pose('UpperLeg_'+suffix,x=28 if left else -72,y=-d*2)
   pose('LowerLeg_'+suffix,x=60 if left else 68)
   pose('Foot_'+suffix,x=-32 if left else 18)
  else:
   pose('UpperArm_'+suffix,x=-16 if left else 13,y=59*d)
   pose('LowerArm_'+suffix,z=-d*(77 if left else 105))
   if lateral:
    pose('UpperLeg_'+suffix,x=-23 if lead else -14,y=-d*(15 if lead else 1))
    pose('LowerLeg_'+suffix,x=38 if lead else 28)
    pose('Foot_'+suffix,x=-15 if lead else -14,y=d*(15 if lead else 1))
   else:
    pose('UpperLeg_'+suffix,x=(-33 if code==2 else -22) if left else (3 if code==3 else -9),y=-2*d)
    pose('LowerLeg_'+suffix,x=(37 if code==2 else 29) if left else (31 if code==3 else 24))
    pose('Foot_'+suffix,x=(-10 if code==2 else -7) if left else (-23 if code==3 else -15))
 pose('Spine',x=15 if sprint else 4)
 pose('Chest',x=10 if sprint else 1,z=-11 if sprint else 2)
 pose('Neck',x=-17 if sprint else -3)
 bpy.context.view_layer.update()
 pt=rig.pose.bones['Hand_R'].matrix@Vector((0,.072,-.056))
 prop.matrix_world=Matrix.Translation(pt)@rot('X',116 if sprint else 29)@rot('Y',-15 if sprint else -37)@rot('Z',-45 if sprint else 4)
 bpy.context.view_layer.update()
 boots=bpy.data.objects['SK_Hald_Botas_color'].evaluated_get(bpy.context.evaluated_depsgraph_get())
 floor=min((boots.matrix_world@v.co).z for v in boots.data.vertices)
 ground.location.z=floor-(.13 if sprint else .0002)
 s.camera.location=(-9 if sprint else 0 if lateral else -6,-3 if sprint else -5,1.34)
 s.camera.rotation_euler=(Vector((-.06 if lateral else 0,-.08,.94))-s.camera.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(out/(name+('_preview' if size<800 else '')+'.png'))
 bpy.ops.render.render(write_still=True)
