from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
from pathlib import Path
src=Path('D:/MundoVivo/Mocap/M4Loops/shield/motion')
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',19)
title=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',23)
pairs=[('Reposo','Alerta','Reposo libre','Reposo en guardia',132),('Avance','Atras','Avance    1,05 m/s','Retroceso    0,85 m/s',90),('Izquierda','Derecha','Izquierda    0,65 m/s','Derecha    0,65 m/s',72),('AI','AD','Avance izquierda','Avance derecha',84),('TI','TD','Retroceso izquierda','Retroceso derecha',78),('Andar','Correr','Marcha','Carrera',80),('Correr','Esprint','Carrera','Esprint',76)]
proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x496','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','Hald.mp4'],stdin=sp.PIPE)
for a,b,la,lb,n in pairs:
 frames=[]
 for model in [a,b]:
  for side in ['front','rear']:
   frames.append([Image.open(src/f'{model}_{side}{i}.png').convert('RGB').crop((48,0,368,416)) for i in range(len(list(src.glob(model+'_'+side+'*.png'))))])
 for f in range(n):
  pic=Image.new('RGB',(1280,496),'#171b20')
  draw=ImageDraw.Draw(pic)
  for i,seq in enumerate(frames):pic.paste(seq[f%len(seq)],(320*i,48))
  for i,label in enumerate([la,lb]):draw.text((320+640*i,23),label,anchor='mm',font=title,fill='#f3daaa')
  draw.line([(639,0),(639,464)],fill='#171b20',width=3)
  draw.text((640,479),'MUNDO VIVO     /     HALD      •      Unity     /     '+ 'Vista frontal y posterior     /     Ciclos sin desplazamiento',font=font,anchor='mm',fill='#bdc9cd')
  if a=='Avance' and f==10:pic.save('Guardia.jpg',quality=95)
  proc.stdin.write(pic.tobytes())
proc.stdin.close()
assert proc.wait()==0
