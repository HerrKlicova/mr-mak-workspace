import bpy as b, os, math
def bind(items):
 before=set(b.context.scene.objects)
 b.ops.import_scene.fbx(filepath=os.path.expanduser('~/.codex/worktrees/t010/mundo-vivo/Assets/unity-ready/soldado_hald/SK_Hald_TPose.fbx'))
 imported=set(b.context.scene.objects)-before
 rig=next(o for o in imported if o.type=='ARMATURE')
 rig.animation_data_clear()
 for o in imported-{rig}:b.data.objects.remove(o,do_unlink=True)
 def smooth(a,b,x):
  f=min(1,max(0,(x-a)/(b-a)))
  return f*f*(3-2*f)
 def mix(a,b,f):return {a:1-f,b:f}
 def weights(i,x,y,z):
  side='L' if x>0 else 'R';s='_'+side;u=abs(x)
  if i==1:return mix('Neck','Head',smooth(1.54,1.605,z))
  if i==2:return {'Head':1}
  if i==3:return mix('Head','DYN_Bufanda',smooth(1.69,1.48,z)*.75)
  if i==5:return mix('Shoulder'+s,'UpperArm'+s,.34)
  if i==10:return mix('LowerArm'+s,'Hand'+s,smooth(.78,.848,u))
  if i==6 and u>.21:
   if u>.45:return mix('UpperArm'+s,'LowerArm'+s,smooth(.49,.646,u))
   if u>.25:return mix('Shoulder'+s,'UpperArm'+s,smooth(.25,.367,u))
   return mix('Chest','Shoulder'+s,smooth(.21,.25,u))
  if i==11:return {"Spine":1}
  if i in (4,6):
   if z<1.17:return mix('Hips','Spine',smooth(.928,1.019,z))
   return mix('Spine','Chest',smooth(1.17,1.335,z))
  if i==12:return {'DYN_Bolsa_L':1}
  if i==7:
   if z>=.91:return mix("Hips","Spine",smooth(.928,1.019,z))
   f=smooth(.91,.793,z)
   dyn='DYN_Tabardo_'+side+'_0'
   if z>.84:ws=mix(dyn+'1',dyn+'2',smooth(.96,.76,z))
   else:ws=mix(dyn+'2',dyn+'3',smooth(.76,.55,z))
   leg=smooth(1.0,.735,z)*.91
   return {'Hips':1-f,'UpperLeg'+s:f*leg,**{k:v*f*(1-leg) for k,v in ws.items()}}
  if i==8:
   if z>.72:return mix('UpperLeg'+s,'Hips',smooth(.825,1,z))
   return mix('LowerLeg'+s,'UpperLeg'+s,smooth(.465,.61,z))
  if i==9:
   if y<-.07 and z<.1:return mix('Foot'+s,'Toes'+s,smooth(-.07,-.155,y))
   return mix('Foot'+s,'LowerLeg'+s,smooth(.073,.16,z))
 for i,o,tex,bs in items:
  o.parent=rig
  groups={k.name:o.vertex_groups.new(name=k.name) for k in rig.data.bones}
  for v in o.data.vertices:
   w=weights(i,*v.co)
   assert abs(sum(w.values())-1)<.0001
   for k,f in w.items():
    if f>0:groups[k].add([v.index],f,'REPLACE')
  o.modifiers.new('Hald','ARMATURE').object=rig
 return rig



