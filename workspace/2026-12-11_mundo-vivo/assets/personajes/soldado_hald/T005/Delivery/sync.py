import numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
lines=[s.split() for s in Path('qa.log').read_text(encoding="utf-8",errors="replace").splitlines() if s.startswith('CONTACT ')]
keys=['A_Humano_GuardiaAdelante','A_Humano_GuardiaAtras']
for level in '012':
 a,b=[np.array([v[4:] for v in lines if v[1]==key and v[2]==level],float) for key in keys]
 assert len(a)==len(b)==44
 for j in [2,5,8,11]:
  assert np.array_equal(a[:,j]<a[:,j].min()+.003,b[:,j]<b[:,j].min()+.003)
 print('Avatar',level,'peak ankle height difference mm',np.max(abs(a[:,[2,5]]-b[:,[2,5]]))*1000,'peaks',np.argmax(b[:,[2,5]],axis=0))
font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',22)
with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','832x464','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart','Guardias.mp4'],stdin=subprocess.PIPE) as proc:
 for view in ['side','front']:
  for i in range(132):
   im=Image.new('RGB',(832,464),'#17262c')
   draw=ImageDraw.Draw(im)
   for j,key in enumerate(keys):
    im.paste(Image.open(f'{key}_{view}{i%44}.png'),(j*416,48))
    draw.text((j*416+208,23),['Avance    0,70 m/s','Retroceso    0,52 m/s'][j],font=font,fill='#ffde9e',anchor='mm')
   proc.stdin.write(im.tobytes())
 proc.stdin.close()
 assert proc.wait()==0
