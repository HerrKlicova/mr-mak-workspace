from PIL import Image,ImageDraw,ImageFont
import json,subprocess as sp,numpy as np
from pathlib import Path
d=Path(__file__).parent
lab=Path('C:/Dev/MV-Axilas')
plans=eval((d/'transfer.py').read_text().split('plans=')[1].split('for name,src')[0])
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',n)
big,small=font(27),font(19)
def label(draw,x,y,t,f=small,color='#dfebf1'):draw.text((x,y),t,font=f,fill=color)
def video(n):
 return sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','2040x536','-r','30','-i','-','-c:v','libx264','-threads','4','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(d/n)],stdin=sp.PIPE)
def metrics(tag):
 lines=[x for x in (lab/(tag+'153.log')).read_text(errors='ignore').splitlines() if x.startswith(('POSE ','TAKE ','DONE '))]
 (d/(tag+'.txt')).write_text('\n'.join(lines))
 return {(x[1][9:],int(x[2])):np.array(x[3:9],float) for l in lines if l.startswith('POSE') for x in [l.replace(',','.').split()]}
before,after=map(metrics,['Before','After'])
k=0
for task,clips in plans.items():
 v=video('T'+task+'.mp4')
 for name,src,l,r,loop in clips:
  ref=sp.check_output(['ffmpeg','-loglevel','error','-i','D:/MV-Hald-5s/'+src+'.mp4','-vf','fps=30,scale=400:400','-pix_fmt','rgb24','-f','rawvideo','-'])
  print(name,*[np.mean([m[name,i] for i in range(r-l)],axis=0).round(1) for m in [before,after]],'end',np.max(abs(after[name,0]-after[name,r-l])) if loop else '-')
  for i in range(0,r-l,2):
   j=min(l+i,len(ref)//480000-1)
   orig=Image.frombytes('RGB',(400,400),ref[j*480000:(j+1)*480000])
   out=Image.new('RGB',(2040,536),'#101c26');g=ImageDraw.Draw(out)
   label(g,22,10,'HALD    /    T-'+task+'     •     '+name,big)
   label(g,1695,17,'D-153    /    Unity 6000.7.0f1')
   for col,(im,t) in enumerate([(orig,'Source   %.2f s'%((l+i)/30))]+[(Image.open(lab/(tag+'153')/('f%04d.png'%(k+view))),tag+'   /   '+['front','side'][view]) for view in range(2) for tag in ['Before','After']]):
    x=16+col*402
    label(g,x,58,t,small,'#7ae3c1' if t.startswith('After') else '#cad7df')
    out.paste(im,(x,89))
   q=3 if src=='arco' else 0
   label(g,20,498,('Head yaw' if q else 'Pelvis to neck')+'     %+.1f°    →    %+.1f°'%(before[name,i][q],after[name,i][q]),small,'#7ae3c1')
   label(g,1430,498,'Sampled poses   /   15 fps   /   source before loop blend')
   if (name,i) in [('ArcoApuntar',12),('FilaA',12),('BallestaRecargar',50),('MuroMantener',30),('Huir',12),('Vitorear',28)]:out.save(d/(name+'.jpg'),quality=96)
   v.stdin.write(out.tobytes()*min(2,r-l-i));k+=2
 v.stdin.close();assert v.wait()==0
assert k==854

