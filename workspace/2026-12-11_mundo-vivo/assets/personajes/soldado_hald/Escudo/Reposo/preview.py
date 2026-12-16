from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,subprocess as sp,hashlib
src=Path('D:/MundoVivo/Mocap/M4Loops/shield/idle')
data=np.loadtxt(src/'frames.txt')
assert data.shape==(721,16)
assert np.all(np.isfinite(data))
changes=np.flatnonzero(np.diff(data[:,-1]))+1
print(changes)
assert len(changes)==8
assert abs(data[:180,1]).max()<.5
assert max(data[:180,2:4].min(1))<.002
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',18)
bold=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',21)
p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x552','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','Reposo.mp4'],stdin=sp.PIPE)
hashes=set()
for f in range(0,720,2):
 pic=Image.new('RGB',(960,552),'#1c2026')
 for i,v in enumerate(['front','side']):
  im=Image.open(src/f'{v}{f}.png').convert('RGB')
  pic.paste(im,(480*i,42))
  hashes.add(hashlib.md5(im.tobytes()).hexdigest())
 draw=ImageDraw.Draw(pic)
 tag='Reposo'
 if 180<=f<286:tag='Marcha'
 if 420<=f<532:tag='Carrera'
 if data[f,-1]:tag='Volver al reposo' if f>=532 or 286<=f<300 else 'Inicio de '+tag.lower()
 draw.text((20,20),'HALD     /     '+tag,font=bold,fill='#ffdea4',anchor='lm')
 draw.text((938,20),'Unity    ·    1×    ·    '+f'{f/60:04.1f} s',font=font,fill='#e8f0f3',anchor='rm')
 draw.line((480,42,480,522),fill='#19252b',width=2)
 for i,label in enumerate(['Frente','Perfil']):draw.text((240+480*i,535),label,anchor='mm',font=font,fill='#dce2e5')
 if f==72:pic.save('Reposo.jpg',quality=96)
 p.stdin.write(pic.tobytes())
p.stdin.close()
assert p.wait()==0 and len(hashes)>600
print(len(hashes),'unique frames')
print('idle tilt',abs(data[:180,1]).max(),'sole',data[:180,2:4].max())
