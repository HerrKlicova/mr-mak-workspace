import bpy,os,math,bmesh,importlib
from mathutils import Vector
s=bpy.context.scene
s.frame_set(1)
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.use_denoising=True
s.render.resolution_x=s.render.resolution_y=1536
s.render.resolution_percentage=100
s.render.film_transparent=False
s.camera.location=(-2.85,-5,1.69)
s.camera.rotation_euler=(Vector((0,0,.925))-s.camera.location).to_track_quat('-Z','Y').to_euler()
s.camera.data.type='ORTHO';s.camera.data.ortho_scale=2.28
s.world=bpy.data.worlds.new('Soft studio');s.world.color=(.5,.51,.53)
from mathutils import Matrix
rig=bpy.data.objects['Humano']
pose={b.name:b.matrix_basis.copy() for b in rig.pose.bones}
rig.animation_data_clear()
for b in rig.pose.bones:b.matrix_basis=pose[b.name]
bpy.context.view_layer.update()
for side,angle in [('L',-10),('R',4)]:
 b=rig.pose.bones['UpperArm_'+side]
 m=b.matrix.copy();p=m.translation.copy()
 b.matrix=Matrix.Translation(p)@Matrix.Rotation(math.radians(angle),4,'Y')@Matrix.Translation(-p)@m
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
boots=bpy.data.objects['SK_Hald_Botas_color'].evaluated_get(dg)
floor=min((boots.matrix_world@v.co).z for v in boots.data.vertices)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,floor-.0002))
mat=bpy.data.materials.new('Studio');mat.diffuse_color=(.18,.19,.2,1)
bpy.context.object.data.materials.append(mat)
mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF')
p.inputs['Emission Color'].default_value=(.32,.34,.36,1)
p.inputs['Emission Strength'].default_value=1
s.render.filepath=os.path.abspath('Hald_H3_walk.png')
bpy.ops.render.render(write_still=True)
