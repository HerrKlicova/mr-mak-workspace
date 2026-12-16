from pathlib import Path
import subprocess as sp,sys
root=Path(__file__).parent
src=Path(sys.argv[1])
for k in 'talar comer labrar cargar recoger martillear dormir'.split():
 d=root/k;d.mkdir(exist_ok=True)
 def run(step,*args):
  with (d/(step+'.log')).open('wb') as log:
   return sp.call(['D:/RGBMoCap/runtime/python.exe','-I','-X','utf8','-u','-B','D:/RGBMoCap/cli_boot.py',*args,'--model','flowhmr','--json'],stdout=log,stderr=sp.STDOUT)==0
 p=d/'project'
 if not (p/'flowhmr/initial.pt').exists() and not run('solve','reconstruct',src/(k+'.mp4'),'--project',p,'--camera','static'):continue
 if k not in ('dormir','comer','cargar') and not (p/'flowhmr/corrected_initial.pt').exists():run('correct','correct',p,'--mode','flat','--auto-floor','--foot-lock','--hand-lock','--body-contact')
 result='corrected_initial' if (p/'flowhmr/corrected_initial.pt').exists() else 'initial'
 if not (d/'Work_flowhmr.fbx').exists():run('export','export',p,'--result',result,'--format','fbx','--output',d/'Work_flowhmr.fbx')

