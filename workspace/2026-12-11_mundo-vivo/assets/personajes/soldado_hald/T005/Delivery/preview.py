from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import os,json,subprocess
labels=['Correr','Esprint','GuardiaAdelante','GuardiaAtras','GuardiaIzquierda','GuardiaDerecha']
titles=['Carrera    3,05 m/s','Esprint    4,35 m/s','Avance    0,70 m/s','Retroceso    0,52 m/s','Izquierda    0,40 m/s','Derecha    0,40 m/s']
font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',21)
out=Path(os.environ['OUTPUT'])
def load(k,view):
 k='A_Humano_'+k
 return [Image.open(f'{k}_{view}{i}.png').convert('RGB').resize((352,352)) for i in range(len(json.loads(Path(k+'.targets').read_text())))]
with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1056x768','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Hald_M4.mp4')],stdin=subprocess.PIPE) as proc:
 for v in range(2):
  clips=[load(k,'side' if (j<4) != bool(v) else 'front') for j,k in enumerate(labels)]
  for i in range(156):
   im=Image.new('RGB',(1056,768),'#17262c')
   draw=ImageDraw.Draw(im)
   for j,clip in enumerate(clips):
    x,y=(j%3)*352,(j//3)*384
    im.paste(clip[i%len(clip)],(x,y))
    draw.text((x+176,y+366),titles[j],font=font,fill='#ffde9e',anchor='mm')
   if not v and i==5:im.save(out/'Hald_M4.jpg',quality=95)
   proc.stdin.write(im.tobytes())
 proc.stdin.close()
 assert proc.wait()==0

