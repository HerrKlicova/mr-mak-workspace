from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,sys
run=Path(sys.argv[1])
names=['Juego','Frente','Detalle','Espalda','Bajo','Paso','Carrera','Guardia','GuardiaDetalle']
for n in names:
 p=[run/(n+c+'.png') for c in 'AB']
 if not all(x.exists() for x in p):continue
 a,b=[Image.open(x).convert('RGB') for x in p];assert a.size==b.size==(1920,1080)
 delta=np.abs(np.array(a,dtype='f')-np.array(b,dtype='f')).max(2)
 mask=delta>12
 print(n,round(mask.mean()*100,2),round(delta.mean(),2))
 out=Image.new('RGB',(1260,660),'#172029')
 for i,im in enumerate([a,b]):
  crop=im.crop((420,0,1500,1080))
  out.paste(crop.resize((630,630),Image.Resampling.LANCZOS),(630*i,30))
  ImageDraw.Draw(out).text((630*i+10,3),['Original','Manual 2K'][i],font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',16))
 out.save(run/(n+'.jpg'),quality=95,subsampling=0)
 out.resize((840,440)).save(run/(n+'-s.jpg'),quality=92)
