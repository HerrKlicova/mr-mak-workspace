from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
r=Path(__file__).parent
src=r/'qa/final'
font=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',21)
def pose(n,i):
 out=Image.new('RGB',(960,424),'#192227')
 for j,v in enumerate([0,2,1]):
  frame=Image.open(src/f'{n}_{v}_{i}.png')
  out.paste(frame.crop((32,0,352,368)),(320*j,56))
 dr=ImageDraw.Draw(out)
 dr.text((18,14),'HALD    /    '+dict(CaerHerido='Caída',HeridoSuelo='Herido',Levantarse='Incorporación')[n],font=font,fill='#ffd697')
 dr.text((942,14),'Frente    /    Izquierda    /    Derecha',font=font,anchor='ra',fill='#f5f2e7')
 return out
proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x424','-r','25','-i','-','-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','14','-movflags','+faststart',str(r/'Herido.mp4')],stdin=sp.PIPE)
for n in ('CaerHerido','HeridoSuelo','HeridoSuelo','Levantarse'):
 for i in range(0,dict(CaerHerido=108,HeridoSuelo=200,Levantarse=159)[n],4):
  proc.stdin.write(pose(n,i).tobytes())
proc.stdin.close()
assert proc.wait()==0
pose('HeridoSuelo',100).save(r/'Herido.png')
