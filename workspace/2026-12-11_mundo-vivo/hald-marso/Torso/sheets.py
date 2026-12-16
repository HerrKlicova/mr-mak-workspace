from pathlib import Path
import os,json
from PIL import Image,ImageDraw,ImageFont
import numpy as np
root=Path(os.environ['REVIEW'])/'Torso'
root.mkdir(exist_ok=True)
keys=['Tripo','Edit','New','Manual']
labels=['Tripo','Marso  ·  Edit Texture','Marso  ·  New Texture','Edit  +  ajuste manual']
for name in ['Detalle','Frente','Espalda','GuardiaDetalle','Carrera','Juego','Bajo','Paso','Guardia']:
 group=[Image.open('P1/'+name+k+'.png').convert('RGB') for k in keys]
 assert all(i.size==(1920,1080) for i in group)
 delta=np.max(abs(np.asarray(group[1],dtype='f')-np.asarray(group[2],dtype='f')),axis=2)
 y,x=np.where(delta>12)
 print(name,len(y),min(x),max(x),min(y),max(y))
 for k,im in zip(keys,group):
  (root/(name+k+'.png')).write_bytes(Path('P1/'+name+k+'.png').read_bytes())
 if name in ['Detalle','Espalda','Frente','GuardiaDetalle']:
  box={'Detalle':(448,264,1472,1032),'Espalda':(486,70,1434,781),'Frente':(528,0,1392,1080),'GuardiaDetalle':(448,264,1472,1032)}[name]
  w=456;h=round(w*(box[3]-box[1])/(box[2]-box[0]))
  for count in (3,4):
   sheet=Image.new('RGB',(w*count,h+48),'#19212b')
   for j,im in enumerate(group[:count]):
    sheet.paste(im.crop(box).resize((w,h),Image.Resampling.LANCZOS),(w*j,48))
    ImageDraw.Draw(sheet).text((j*w+16,10),labels[j],fill='white',font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',19))
   sheet.save(root/(name+str(count)+'.jpg'),quality=96,subsampling=0)
