import bpy,sys,math
from pathlib import Path
from mathutils import Matrix,Vector as V
out=Path(__file__).parent
s=bpy.context.scene
size=int(sys.argv[-1])
rig=bpy.data.objects['Humano'];s.frame_set(1);rig.animation_data_clear()
old=(out.parent/'T005/Tripo_02-06/frames.py').read_text(encoding='utf8')
exec(old[old.index("s.render.engine"):old.index("for name in ['02_Avance")])
s.cycles.samples=6 if size>800 else 2
s.render.image_settings.file_format='PNG'
with bpy.data.libraries.load(str(out.parent/'Escudo/Escudo_Hald.blend')) as (src,dst):
 dst.objects=['SM_Escudo_Hald']
shield=dst.objects[0];s.collection.objects.link(shield)
def line(pts,w,c):
 a=bpy.data.curves.new('Guide','CURVE');a.dimensions='3D';a.bevel_depth=w;a.bevel_resolution=3
 sp=a.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,x in zip(sp.points,pts):p.co=(*x,1)
 o=bpy.data.objects.new('Guide',a);s.collection.objects.link(o)
 m=bpy.data.materials.new('finish');m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*c,1);a.materials.append(m);return o
objects=[]
for code,name in enumerate(['01_Arco','02_Ballesta','03_Fila','04_Muro','05_Vitorear','06_Huir'],1):
 for o in objects:o.hide_render=True
 sprint=code==6
 shield.hide_render=code!=4
 for b in rig.pose.bones:b.matrix_basis=Matrix.Identity(4)
 for suffix,d in [('L',1),('R',-1)]:
  left=d==1
  pose('Shoulder_'+suffix,y=8*d)
  if sprint:
   pose('UpperArm_'+suffix,x=-54 if left else 61,y=69*d)
   pose('LowerArm_'+suffix,z=-d*(85 if left else 73))
   pose('UpperLeg_'+suffix,x=28 if left else -72,y=-d*2)
   pose('LowerLeg_'+suffix,x=60 if left else 68)
   pose('Foot_'+suffix,x=-32 if left else 18)
  else:
   pose('UpperArm_'+suffix,x=(-24 if left else -5) if code<3 else (-8 if left else 4),y=(58 if code<3 else 61)*d)
   pose('LowerArm_'+suffix,z=-d*((61 if left else 75) if code<3 else (38 if code==4 and left else 20)))
   pose('UpperLeg_'+suffix,x=-15 if left else -5,y=-d*4)
   pose('LowerLeg_'+suffix,x=22 if left else 24)
   pose('Foot_'+suffix,x=-7 if left else -19)
 pose('Spine',x=15 if sprint else 3)
 pose('Chest',x=10 if sprint else 0,z=-11 if sprint else 2)
 pose('Neck',x=-17 if sprint else -5)
 bpy.context.view_layer.update()
 pt=rig.pose.bones['Hand_L'].matrix@V((0,.072,-.056))
 if code in [1,2]:
  axis=V((0,0,.62)) if code==1 else V((.35,0,0))
  pts=[pt+axis*(i/16)+V((0,.22*(i/16)**2,0)) for i in range(-16,17)]
  objects.append(line(pts,.021,(.38,.14,.032)))
  objects.append(line([pts[0],pts[-1]],.003,(.75,.65,.42)))
  if code==2:objects.append(line([pt+V((0,-.25,0)),pt+V((0,.46,0))],.045,(.13,.052,.023)))
 if code==4:
  shield.matrix_world=Matrix.Translation(pt+V((.04,-.04,.02)))@rot('Z',52)
 boots=bpy.data.objects['SK_Hald_Botas_color'].evaluated_get(bpy.context.evaluated_depsgraph_get())
 ground.location.z=min((boots.matrix_world@v.co).z for v in boots.data.vertices)-(.13 if sprint else .0002)
 s.camera.location=[(-5,-5,1.42),(-2.2,-6,2.9),(-2,-6,1.35),(3,-6,1.45),(-3,-6,1.45),(-9,-3,1.34)][code-1]
 target=V((0,-.12,1.13 if code==5 else .94))
 s.camera.rotation_euler=(target-s.camera.location).to_track_quat('-Z','Y').to_euler()
 s.camera.data.ortho_scale=2.65 if code==5 else 2.37
 s.render.filepath=str(out/(name+('_preview' if size<800 else '')+'.png'))
 bpy.ops.render.render(write_still=True)
