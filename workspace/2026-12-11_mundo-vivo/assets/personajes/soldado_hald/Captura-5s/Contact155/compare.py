from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess as sp
d=Path(__file__).parent
lab=Path('C:/Dev/MV-Axilas')
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',n)
big,small=font(26),font(19)
def label(x,y,t,f=small,c='#e1ecf3'):g.text((x,y),t,font=f,fill=c)
def stream(n):
 return sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1656x960','-r','30','-i','-','-c:v','libx264','-threads','4','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(d/n)],stdin=sp.PIPE)
v=stream('Contact.mp4')
for i in range(308):
 out=Image.new('RGB',(1656,960),'#101c26');g=ImageDraw.Draw(out)
 title=next(n for j,n in [(154,'BallestaRecargar'),(92,'ArcoSoltar'),(64,'ArcoApuntar'),(0,'ArcoTensar')] if i>=j)
 label(20,10,'HALD    /    T-008     •     '+title,big)
 label(1160,16,'D-155    /    Unity 6000.7.0f1    /    Preview props')
 for x,t in enumerate(['Full pose','Three-quarter view','Left glove','Right glove']):
  label(20+x*406,57,t)
  for y,k in enumerate(['GloveBase','GloveFinal']):
   a=Image.open(lab/k/('f%04d.png'%(i*4+[0,3,1,2][x])))
   out.paste(a,(20+x*406,86+y*433))
 label(20,489,'BEFORE     /     Arms153')
 label(20,923,'AFTER     /     Contact155',small,'#7ae3c1')
 label(1280,923,'30 fps    /    Frame %03d of 308'%(i+1))
 if i in (76,188,264):
  out.save(d/(str(i)+'.jpg'),quality=96)
  out.crop((832,46,1642,919)).save(d/('detail%d.jpg'%i),quality=96)
 v.stdin.write(out.tobytes())
v.stdin.close();assert v.wait()==0
