# Procedural UV masks, source triangle positions in Blender metres.
import json,sys,numpy as np
from PIL import Image,ImageFilter
from pathlib import Path
for tag in ['Humano','Humana']:
 layers={k:np.zeros((1024,1024),np.uint8) for k in ('Body','Head')}
 for part,tri in json.load(open(tag+'UV.json')):
  face=part=='Head'
  v,uv=map(np.array,zip(*tri));p=uv*[1024,-1024]+[0,1024]
  a,b=p.min(0).astype(int).clip(0,1023);c,e=p.max(0).astype(int).clip(0,1023)
  y,x=np.mgrid[b:e+1,a:c+1];x=x.flatten();y=y.flatten()
  try:w=np.linalg.inv(np.c_[p,np.ones(3)]).T@np.array([x+.5,y+.5,np.ones(len(x))])
  except:continue
  keep=w.min(0)>=0
  X,Y,Z=v.T@w[:,keep];X=abs(X)
  if face:u=X-.045;t=Z-1.633;length=.017;width=.0014
  elif part=='Torso':u=X-.064;t=Z-1.276;length=.064;width=.003
  else:u=X-(.36 if part.startswith('Arm') else .68);t=Z-1.403;length=.036;width=.0028
  q=(t+.68*u)/length;r=(u-.66*t+.0009*np.sin(q*7))/width
  value=np.clip((1-q*q-r*r)*2.5,0,1)*255*(Y<0)
  np.maximum.at(layers['Head' if face else 'Body'],(y[keep],x[keep]),value.astype('uint8'))
 for key,layer in layers.items():
  print(tag,key,np.count_nonzero(layer))
  Image.fromarray(layer).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.65)).save(Path(sys.argv[-1])/('Scar_'+tag+'_'+key+'.png'))
