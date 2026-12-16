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
 return sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1640x536','-r','30','-i','-','-c:v','libx264','-threads','4','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(d/n)],stdin=sp.PIPE)
k=0
for task,clips in plans.items():
 v=video('T'+task+'.mp4')
 for name,src,l,r,loop in clips:
  ref=sp.check_output(['ffmpeg','-loglevel','error','-i','D:/MV-Hald-5s/'+src+'.mp4','-vf','fps=30,scale=400:400','-pix_fmt','rgb24','-f','rawvideo','-'])

  for i in range(r-l):
   j=min(l+i,len(ref)//480000-1)
   orig=Image.frombytes('RGB',(400,400),ref[j*480000:(j+1)*480000])
   out=Image.new('RGB',(1640,536),'#101c26');g=ImageDraw.Draw(out)
   label(g,22,10,'HALD    /    T-'+task+'     •     '+name,big)
   label(g,1295,17,'D-155    /    Unity 6000.7.0f1')
   for col,(im,t) in enumerate([(orig,'Source   %.2f s'%((l+i)/30))]+[(Image.open(lab/('Equipped'+tag)/('f%04d.png'%(k+view))),tag+'   /   '+['front','3/4'][view]) for tag,view in [("Base",0),("New",0),("New",1)]]):
    x=16+col*402
    label(g,x,58,t,small,'#7ae3c1' if t.startswith('New') else '#cad7df')
    out.paste(im,(x,89))
   q=3 if src=='arco' else 0
   label(g,20,498,'Preview props    /    T-008' if task=='008' else ('PF_Escudo_Hald    /    PR 91' if src=='escudo' else 'Hald_Physics    /    D-153'),small,'#7ae3c1')
   label(g,1140,498,'Unity Editor    /    30 fps    /    source before blend')
   if (name,i) in [('ArcoApuntar',12),('ArcoTensar',10),('FilaA',12),('BallestaRecargar',50),('MuroMantener',30),('Huir',12),('Vitorear',28)]:out.save(d/(name+'.jpg'),quality=96)
   v.stdin.write(out.tobytes());k+=2
 v.stdin.close();assert v.wait()==0
assert k==1698


