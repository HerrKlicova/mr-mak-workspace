"""Run Blender 5.2 --factory-startup -b -P walls.py -- UNITY. Preserve the existing collider table."""
from pathlib import Path
src=(Path(__file__).parent.parent/'kit.py').read_text().split('def wall(')[0]
src=src[:src.index('# One atlas')]+"""tex=bpy.data.images.load(str(out/'T_Hald_Atlas.png'));tex.pack()
"""+src[src.index("mat=bpy.data.materials.new"):]
src=src.replace('mod.width=.009','mod.width=.005').replace('mod.use_clamp_overlap=True','mod.use_clamp_overlap=True')
exec(src)
kit=json.loads((out/'Kit.json').read_text())
for kind in ['Pared','ParedVentana','ParedPuerta','MediaPared']:
 start(kind,'Entramado')
 record=next(it for it in kit['items'] if it['name']==name)
 cs=record['boxes']
 short=kind=='MediaPared';win=kind=='ParedVentana';door=kind=='ParedPuerta'
 H=1.5 if short else 3
 def wood(x,X,z,Z,d,c=0):
  box((x,-d,z),(X,d,Z),c)
 def plate(x,z,r=.046,y=-.141):
  box((x-r,y,z-.039),(x+r,y+.012,z+.039),11)
  beam((x,y,z),(x,y-.008,z),.017,14,8,.75)
 def brace(lo,hi):
  # Flush bearing faces against sill, head and posts.
  v=.145*(hi-lo)/1.68
  outline=[(.16,lo),(.305,lo),(1.84,hi-v),(1.84,hi),(1.695,hi),(.16,lo+v)]
  def ring(y):return [V((x,y,z)) for x,z in outline]
  prism(ring(.125),ring(-.125),0)
  for x,z in [(.237,lo+v*.54),(1.763,hi-v*.54)]:
   for side in (-1,1):beam((x,.124*side,z),(x,.135*side,z),.018,3,8)
 def field(x,X,z,Z):
  if X<=x or Z<=z:return
  wood(x,X,z,Z,.068,12)
  for t in (x,X-.017):wood(t,t+.017,z,Z,.084,3)
  for h in (z,Z-.019):wood(x+.017,X-.017,h,h+.019,.083,1)
  if z<.3:
   # Three courses of staggered foundation blocks.
   masonry((x,-.126,0),(X,.126,.435),3,.357)
   wood(x,X,.435,.514,.129,0)
 def jamb(x,X,top):
  wood(x,X,0,top,.143,0)
  for h in (.18,top-.12):plate((x+X)/2,h,.049,-.142)
 for x in (0,1.84):
  # Broad posts, raised shoulders and iron dogs, inset for shutter travel.
  d=.13 if win else .142
  box((x,-d,0),(x+.16,.15,H),0)
  for z,Z in [(0,.46),(H-.28,H)]:
   wood(x,x+.16,z,Z,.15,3)
  for z in (.092,.386,H-.201,H-.055):
   box((x,-.15,z-.023),(x+.16,-.144,z+.023),11)
  for z in (.555,H-.355):plate(x+.08,z,.043,-.139 if win else -.142)
 wood(.16,1.84,H-.145,H,.15,0)
 wood(.16,1.84,H-.178,H-.145,.137,1)
 if win or door:
  top=2.19 if door else 2.17
  for x,X in [(.16,.344),(1.656,1.84)]:
   field(x,X,0,H-.178)
  for x,X in [(.344,.48),(1.52,1.656)]:
   if door:jamb(x,X,top)
   else:
    masonry((x,-.126,0),(X,.126,.435),3,.357)
    wood(x,X,.435,top,.113,0)
   wood(x,X,top+.15,H-.178,.12,0)
   plate((x+X)/2,top+.075,.048,-.142)
  wood(.344,1.656,top,top+.15,.138,0)
  field(.48,1.52,top+.15,H-.178)
  wood(.946,1.054,top+.15,H-.178,.106,0)
  if not door:
   field(.48,1.52,0,.94)
   wood(.48,1.52,.813,.94,.12,0)
   wood(.946,1.054,.514,.813,.106,0)
 else:
  field(.16,1.84,0,H-.178)
  brace(.514,H-.178)
 for x in (.25,1.75):plate(x,H-.072,.048,-.142)
 finish()
 record['tris']=catalog[-1]['tris']
 assert record['span']==catalog[-1]['span'],catalog[-1]
 print('WALL',name,record['tris'])
# The existing window assembly retains its evaluated hinges and animation.
with bpy.data.libraries.load(str(base.parent/'ventana/Ventana.blend')) as (old,new):
 new.objects=[n for n in old.objects if n in ('Marco','Postigo_L','Postigo_R')]
assert len(new.objects)==3
for o in new.objects:sc.collection.objects.link(o)
sc.frame_start=1;sc.frame_end=121;sc.render.fps=30;sc.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
for o in new.objects:
 o.location.x-=1
 o.select_set(True)
models[1].location=(0,0,0);models[1].select_set(True)
bpy.ops.export_scene.gltf(filepath=str(base/(models[1].name+'.glb')),use_selection=True,export_animations=True,export_animation_mode='SCENE',export_frame_range=True)
for j,o in enumerate(models):o.location.x=(1-j)*2.25
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(base/'Hald_L2.blend'))
(out/'Kit.json').write_text(json.dumps(kit,indent=1),encoding='utf8')
