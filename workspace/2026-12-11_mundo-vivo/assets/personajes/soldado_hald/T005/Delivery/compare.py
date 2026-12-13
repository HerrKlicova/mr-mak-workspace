from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',22)
with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','832x880','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','Comparativa.mp4'],stdin=subprocess.PIPE) as proc:
 for pair in [[('Correr',23),('Esprint',19)],[('GuardiaAdelante',44),('GuardiaAtras',44)],[('GuardiaIzquierda',39),('GuardiaDerecha',39)]]:
  clips=[]
  for k,n in pair:
   side='side' if k in ['Correr','Esprint'] else 'front'
   for path in [Path('..'),Path('.')]:
    count=52 if k=="GuardiaAtras" and path==Path("..") else n
    clips.append([Image.open(path/f'A_Humano_{k}_{side}{i}.png').convert('RGB') for i in range(count)])
  for i in range(156):
   im=Image.new('RGB',(832,880),'#17262c')
   draw=ImageDraw.Draw(im)
   for j,clip in enumerate(clips):
    x,y=(j%2)*416,48+(j//2)*416
    im.paste(clip[i%len(clip)],(x,y))
   for j,txt in enumerate(['Anterior','Revisión']):
    draw.text((j*416+208,23),txt,font=font,fill='#ffde9e',anchor='mm')
   proc.stdin.write(im.tobytes())
 proc.stdin.close()
 assert proc.wait()==0
