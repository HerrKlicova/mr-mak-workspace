from PIL import Image
import numpy as np
from pathlib import Path
src=Path('runtime')
for file in src.glob('*Color.png'):
 k=file.name.split('Color')[0]
 im=Image.open(file).convert('RGB')
 out=im.copy()
 for y in range(0,im.height,256):
  a=np.asarray(im.crop((0,y,im.width,y+256)),dtype='f')/255
  r,g,b=a.transpose(2,0,1)
  l=.28*r+.56*g+.16*b
  if k in ['Botas','Cinturon']:
   c=np.clip((.09+b-g)*6,0,1)*np.clip((.77-l)*3,0,1)
   brown=np.stack([l*1.14+.036,l*.91+.018,l*.74+.012],-1)
   a=a+(brown-a)*c[:,:,None]
  if k in ['Tabardo','Bufanda']:
   a=np.stack([.87*r+.045*g, .88*g+.093*r, .61*b+.25*g],-1)
  if k=='Torso':
   steel=np.clip((b-r+.14)*4.1,0,1)
   tint=np.stack([l*1.035,l*.93,l*.83],-1)
   a=a+(tint-a)*steel[:,:,None]
   a=a*(1-.18*np.clip((l-.44)/.41,0,1))[:,:,None]
  if k=='Piernas':
   a=a+(.046*np.clip((.36-l)*4,0,1))[:,:,None]*[1,.9,.83]
  if k in ['Brazos','Cabeza']:a*=.95
  out.paste(Image.fromarray(np.uint8(np.clip(a*255+.5,0,255))),(0,y))
 out.save(src/(k+'Grade.png'),compress_level=2)
