from pathlib import Path
import bpy,os,sys
s=bpy.context.scene
rig=bpy.data.objects['Humano']
out=Path(os.environ['OUTPUT'])
body=Path(os.environ['SOLDIER'],'preview_rig.py').read_text(encoding="utf-8-sig")
for a in list(bpy.data.actions):
 if a.name.startswith('A_Humano_'):
  rig.animation_data.action=a
  s.frame_start,s.frame_end=map(round,a.frame_range)
  print("VIEW",a.name,s.frame_end)
  exec(body.replace("export_force_sampling=True","export_force_sampling=True,export_anim_slide_to_zero=True").replace("os.path.abspath('Hald_Rig_QA.glb')","str(out/(a.name+'.glb'))"))

