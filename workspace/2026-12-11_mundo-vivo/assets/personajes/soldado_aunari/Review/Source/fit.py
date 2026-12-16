import sys,os
sys.path.insert(0,os.getcwd())
from studio import *
from hanger import fit_belt,mount
spec={1:(.207,.262,.312,0,-.013,1.539),2:(.292,.321,.253,0,.002,1.715),4:(.506,.392,.638,0,0,.901),6:(1.556,.326,.682,0,0,.942),5:(.17,.262,.19,.272,0,1.411),3:(.33,.183,.263,0,.065,1.485),7:(.606,.432,.509,0,0,.521),8:(.469,.291,.664,0,0,.334),9:(.143,.317,.405,.16,-.057,0),10:(.31,.113,.405,0,0,0),11:(.439,.386,.084,0,-.006,1.036),12:(.129,.085,.189,.172,-.151,.895)}
items=[]
for i,(w,d,h,x,y,z) in spec.items():
 o=load(i);o.rotation_mode="XYZ";o.rotation_euler.z=-math.pi/2
 o.scale=(d/o.dimensions.x,w/o.dimensions.y,h/o.dimensions.z)
 if i==12:o.rotation_euler.z+=.67
 if i==5:
  o.rotation_euler=(0,-.64,0);o.scale=(w/o.dimensions.x,d/o.dimensions.y,h/o.dimensions.z)
  x+=.055
 if i==2:
  o.scale*=.865
  y=-.006
  z=1.710
 o.location=(x,y,z)
 b.ops.object.transform_apply(location=True,rotation=True,scale=True)
 if i==8:
  for v in o.data.vertices:
   p=v.co;side=1 if p.x>0 else -1
   def smooth(a,b,z):
    t=min(1,max(0,(z-a)/(b-a)))
    return t*t*(3-2*t)
   if p.z<.49:
    dx=abs(p.x)-.133;dy=(p.y-.006)*.78
    r=math.hypot(dx,dy)
    cuff=.048+.009*smooth(.37,.395,p.z)+.025*smooth(.395,.419,p.z)
    f=(cuff+.075*(r-.089))/max(.05,r)
    t=smooth(.411,.49,p.z)
    p.x=p.x*t+side*(.159+dx*f)*(1-t)
    p.y=p.y*t+(.025+dy*f)*(1-t)
 if i==11:fit_belt(o,items[2][1])
 if i==7:
  for v in o.data.vertices:
   p=v.co;t=min(1,max(0,(p.z-.81)/.085))
   p.y*=1-.14*t
 if i==10:
  for v in o.data.vertices:
   p=v.co;side=1 if p.x>0 else -1
   p.xyz=(side*(1.008-p.z),abs(p.x)-.092,1.407-p.y)
 if i==8:
  for v in o.data.vertices:
   p=v.co;t=max(0,min(1,(p.z-.51)/.28))
   p.x*=1-.24*t;p.y*=1-.28*t
 if i==6:
  for v in o.data.vertices:
   p=v.co
   t=min(1,max(0,(1.55-p.z)/.06))*min(1,max(0,(.313-abs(p.x))/.113))
   p.y*=1-.39*t
   if abs(p.x)>.57:
    c=min(1,(abs(p.x)-.57)/.165)
    p.z+=(1.407-p.z)*.37*c
    p.y*=1-.25*c
    p.x=math.copysign(.57+(abs(p.x)-.57)*.37,p.x)
   p.x*=1-.205*t
   p.z-=.016*max(0,min(1,(p.z-1.47)/.10))
 if i==1:
  for v in o.data.vertices:
   if v.co.z<1.582:v.co.z-=.055*((1.582-v.co.z)/.043)**2
 o.name='Aunari_%02d'%i
 if i in (5,9):
  mod=o.modifiers.new('Pair','MIRROR');mod.use_mirror_merge=False
  b.ops.object.modifier_apply(modifier=mod.name)
 mat=o.active_material
 tex=next(t for t in mat.node_tree.nodes if t.type=='TEX_IMAGE')
 bs=next(t for t in mat.node_tree.nodes if t.type=='BSDF_PRINCIPLED')
 items.append((i,o,tex,bs))
def finish():
 for i,o,tex,bs in items:
  tex.image=b.data.images.load(os.path.abspath('Finish%d.png'%i))
  bs.inputs['Roughness'].default_value={1:.68,2:.56,4:.48,5:.48,9:.64,10:.64,11:.59,12:.61}.get(i,.89)
  if i in (4,5):bs.inputs['Metallic'].default_value=.32
b.ops.import_scene.gltf(filepath='C:/Dev/mr-mak-workspace/workspace/2026-12-11_mundo-vivo/assets/personajes/soldado_aunari/Ambar/Belt/Ambar.glb')
vial=b.data.objects['SM_Aunari_Ambar']
pin=mount()
vial.location=(.057,-.210,1.0765)
vial.scale*=1.93
s.cycles.samples=6
for variant in ('Raw','Art'):
 if variant=='Art':finish()
 s.render.resolution_x=s.render.resolution_y=920
 shot(variant+'Body0',(0,0,1.005),2.18,0)
 shot(variant+'Detail',(0,-.045,1.58),.868,.37)
 if variant=='Art':
  s.render.resolution_x=s.render.resolution_y=560
  shot('Boots',(0,0,.382),.57,0)
  shot('BootSide',(.15,0,.382),.38,1.56)
  shot('Profile',(0,0,1.74),.5,1.58)
  shot('Belt',(0,-.17,1.015),.58,.2)
  shot('Stud',(.055,-.203,1.047),.238,1.04)
  shot('WaistBack',(0,0,1.08),.59,3.54)
  shot('Rear',(0,0,1.74),.5,2.88)
 s.render.resolution_x=s.render.resolution_y=280
 shot(variant+'Far',(0,0,1),3.7,.3)
from rig import bind
belt=next(o for i,o,tex,bs in items if i==11)
b.ops.object.select_all(action='DESELECT')
pin.select_set(True);belt.select_set(True)
b.context.view_layer.objects.active=belt
b.ops.object.join()
assert len(belt.data.materials)==2
rig=bind(items)
b.context.view_layer.update()

mw=vial.matrix_world.copy()
vial.parent=rig;vial.parent_type='BONE';vial.parent_bone='Spine';vial.matrix_world=mw
b.ops.outliner.orphans_purge(do_recursive=True)
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Aunari.blend'))



