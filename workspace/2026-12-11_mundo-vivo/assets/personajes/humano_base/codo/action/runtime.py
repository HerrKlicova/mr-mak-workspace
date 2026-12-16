from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
labels=['Talar','Labrar','Martillear','Cargar','Recoger','Comer','Dormir','Diagonal derecha','Diagonal izquierda','Atrás derecha','Atrás izquierda','Reposo','Reposo en guardia','Caminar','Bloqueo · Entrada','Bloqueo · Mantener','Bloqueo · Salida','Caer herido','Correr','Esprint','Golpe 1','Golpe 2','Golpe 3','Guardia · Avance','Guardia · Retroceso','Guardia · Derecha','Guardia · Izquierda','Herido en el suelo','Levantarse','Caída A','Caída B','Caída C','Reacción por detrás','Reacción frontal']
lines=Path('frames/clips.txt').read_text(encoding='utf-8-sig').splitlines()
def film(name,ids,preview=False):
 out=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1800x1000','-r','30','-i','-','-vcodec','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],stdin=sp.PIPE)
 title=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',38);small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',27)
 for k,j in enumerate(ids):
  n=int(lines[j].split('|')[5])
  if lines[j].split('|')[4]=='False':n+=1
  reps=(3 if j==2 else 2 if n<55 else 1) if preview or lines[j].split('|')[4]=='True' else 1
  for i in range(reps*n):
   f=i%n
   im=Image.new('RGB',(1800,1000),'#101721');d=ImageDraw.Draw(im)
   for v in range(2):
    with Image.open(f'play/a{j:02}_{v}_{f:03}.jpg') as pic:
     assert pic.width==900,(j,v,f)
     im.paste(pic,(v*900,86))
   d.text((35,17),f'{k+1:02}   /   '+labels[j],font=title,fill='#f8edd9')
   d.text((1760,42),'MUNDO VIVO     /     HUMANO     ·     UNITY',anchor='rm',font=small,fill='#e8b879')
   d.line((900,85,900,986),fill='#354454',width=2)
   d.line((0,994,1800*(i+1)/(n*reps),994),fill='#e5b272',width=4)
   if k==0 and f==39:im.resize((990,550)).save(name+'.jpg',quality=95)
   out.stdin.write(im.tobytes())
 out.stdin.close();assert out.wait()==0
if __name__=='__main__':
 import sys
 if 'sample' in sys.argv:film('EnAccion',[0,1,2,3,4,5,13,18,19],True)
 if 'full' in sys.argv:film('Todas',[11,13,18,19,0,1,2,3,4,5,6,12,23,24,25,26,7,8,9,10,14,15,16,20,21,22,33,32,17,27,28,29,30,31])
