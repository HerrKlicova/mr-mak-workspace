import bpy
from mathutils import Vector as V
from pathlib import Path
p=Path(__file__).parent
s=bpy.context.scene
objects=list(s.objects)
for o in objects:o.hide_render=True
s.world=bpy.data.worlds.new("Sky");s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.82,.81,.76,1)
bpy.ops.object.light_add(type='SUN',location=(0,0,9));sun=bpy.context.object;sun.rotation_euler=(-.93,.43,-.35);sun.data.energy=3.4;sun.data.angle=.3
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=True;s.render.resolution_percentage=100;s.render.resolution_x=1200;s.render.resolution_y=720;s.render.image_settings.file_format='PNG'
for j,line in enumerate([['Pared_Barro','ParedVentana_Entramado','ParedPuerta_Piedra','ParedDanada_Piedra','Andamio_Madera','Faldon_Pizarra','Escalera_Madera','Chimenea_Piedra'],['Empalizada_Madera','Torre_Piedra','PuertaMuralla_Piedra','MuroDanado_Piedra']]):
 cam.location=(3.3,14,5.9);cam.rotation_euler=(V((0,0,0))-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=15.3 if j==0 else 20
 for idx,n in enumerate(line):
  o=bpy.data.objects['ARQ_Hald_'+n];o.hide_render=False
  mid=sum((V(x) for x in o.bound_box),V())/8
  o.location=cam.rotation_euler.to_matrix()@V((((idx%4)-1.5)*(3.48 if not j else 5), (2.12 if idx<4 else -2.12) if not j else 0,0))-mid
 s.render.filepath=str(p/('Review%d.png'%j));bpy.ops.render.render(write_still=True)
 for o in objects:o.hide_render=True
