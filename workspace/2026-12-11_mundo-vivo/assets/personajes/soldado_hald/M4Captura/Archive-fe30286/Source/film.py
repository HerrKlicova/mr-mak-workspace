from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
r=Path(__file__).parent
src=r/'qa/final'
font=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',17)
text=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',15)
def film(filename,groups):
 proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','768x458','-r','25','-i','-','-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','15','-movflags','+faststart',str(r/(filename+'.mp4'))],stdin=sp.PIPE)
 for title,steps,slow in groups:
  for name,cut in steps:
   frames=sorted(int(p.stem.split('_')[-1]) for p in src.glob(name+'_0_*.png'))
   end=cut or frames[-1]
   for t in range(0,end,4):
    i=min(frames,key=lambda x:abs(x-t))
    pic=Image.new('RGB',(768,458),'#192227')
    for j in range(2):pic.paste(Image.open(src/f'{name}_{j}_{i}.png'),(j*384,40))
    draw=ImageDraw.Draw(pic)
    draw.text((16,19),'HALD    /    '+title,font=font,fill='#ffd697',anchor='lm')
    draw.text((751,19),'Unity   ·   '+('0,5×' if slow else '1×'),font=text,anchor='rm')
    draw.text((16,440),name+'     '+f'{i/100:.2f} s',font=text,anchor='lm')
    draw.text((750,440),'Frente    /    Perfil',font=text,anchor='rm')
    if name.startswith('Golpe'):
     a,b=(18.2,32.2) if name=='Golpe3' else (13,23)
     draw.rectangle((284,439,484,442),fill='#59656c')
     draw.rectangle((284+200*a/frames[-1],439,284+200*b/frames[-1],442),fill='#e69e44')
     x=284+200*i/frames[-1];draw.line((x,434,x,447),fill='white',width=2)
    for _ in range(2 if slow else 1):proc.stdin.write(pic.tobytes())
  for _ in range(10):proc.stdin.write(pic.tobytes())
 proc.stdin.close();assert proc.wait()==0
combo=[('Golpe1',23),('Golpe2',23),('Golpe3',0)]
film('Combate',[('Combo completo',combo,False),('Combo completo',combo,True),('Salida tras el primer golpe',[('Golpe1',0)],True),('Salida tras el segundo golpe',[('Golpe1',23),('Golpe2',0)],True),('Bloqueo',[(n,0) for n in ('BloqueoEntrar','BloqueoMantener','BloqueoSalir')],False),('Reacciones',[('RecibirFrente',0),('RecibirEspalda',0)],True)])
film('Caidas',[('Herido · caída, reposo y vuelta',[(n,0) for n in ('CaerHerido','HeridoSuelo','Levantarse')],False)]+[('Caída '+k,[('Muerte'+k,0)],False) for k in 'ABC'])
