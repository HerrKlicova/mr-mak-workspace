from pathlib import Path
import bpy
from mathutils import Vector
out=Path(__file__).resolve().parent
s=bpy.context.scene
rig=bpy.data.objects['Humano']
print('RIG',len(rig.pose.bones),[(a.name,list(a.frame_range)) for a in bpy.data.actions])
rig.animation_data.action=bpy.data.actions['A_Humano_GuardiaAdelante']
s.frame_set(1)
s.render.engine='CYCLES'
s.cycles.samples=6
s.cycles.use_denoising=True
s.render.resolution_x=1440
s.render.resolution_y=960
s.render.resolution_percentage=100
s.render.film_transparent=False
s.camera.data.type='ORTHO'
s.world=bpy.data.worlds.new('Studio grey')
s.world.color=(.55,.56,.58)
boots=bpy.data.objects['SK_Hald_Botas_color'].evaluated_get(bpy.context.evaluated_depsgraph_get())
floor=min((boots.matrix_world@v.co).z for v in boots.data.vertices)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,floor-.0002))
mat=bpy.data.materials.new('Studio')
bpy.context.object.data.materials.append(mat)
mat.diffuse_color=(.42,.43,.45,1)
for name,x,scale in [('Reaccion',-3.1,3.55),('Caida',5.5,4.55)]:
 s.camera.data.ortho_scale=scale
 s.camera.location=(x,-5,2.1)
 s.camera.rotation_euler=(Vector((0,0,.84))-s.camera.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(out/(name+'.png'))
 bpy.ops.render.render(write_still=True)
