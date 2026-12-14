from PIL import Image,ImageFilter
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
src=root.parent/'runtime'
dest=root/'Prueba'/'Acabado'
dest.mkdir(exist_ok=True,parents=True)
def ramp(x,lo,hi):
 t=np.clip((x-lo)/(hi-lo),0,1)
 return t*t*(3-2*t)
def rgb(a):return Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))
def read(im):return np.array(im,dtype='f')/255
def size(im):return im.resize((2048,2048),Image.Resampling.LANCZOS)
for f in sorted(src.glob('*Grade.png')):
 k=f.name[:-9]
 color=size(Image.open(f).convert('RGB'))
 orig=Image.open(src/(k+'Metal.png'))
 metal=size(orig.getchannel('R'));smooth=size(orig.getchannel('A'))
 normal=read(size(Image.open(src/(k+'Normal.png')).convert('RGB')))*2-1
 normal/=np.maximum(np.linalg.norm(normal,axis=2,keepdims=True),.001)
 a=read(color);r,g,b=a.transpose(2,0,1)
 m=read(metal);s=read(smooth);L=.27*r+.57*g+.16*b
 if k=='Torso':
  # Compress pale nonmetal trim, leave brass, rivets and plate wear intact.
  cloth=(1-ramp(m,.08,.54))*ramp(L,.37,.62)*(1-ramp(r-b,.15,.29))
  stain=ramp(r-g,.09,.19)*(1-ramp(g,.075,.15))*ramp(r,.16,.28)*(1-ramp(m,.05,.32))
  stain=read(rgb(stain).filter(ImageFilter.GaussianBlur(1.6)))
  linen=np.stack([L*.49+.084,L*.435+.075,L*.38+.061],-1)
  a=a*(1-cloth[...,None])+linen*cloth[...,None]
  a=a*(1-.94*stain[...,None])+np.array([.39,.31,.235],dtype='f')*.94*stain[...,None]
  s*=1-.45*cloth
 if k in ['Cinturon','Botas','Brazos','Torso']:
  lift=(1-ramp(m,.08,.51))*(1-ramp(L,.17,.4))*ramp(L,.012,.08)
  a+=lift[...,None]*np.array([.093,.072,.054],dtype='f')*(1 if k in ['Cinturon','Botas'] else .5)
 if k=='Piernas':
  # Recover folds near black, excluding the metal and exposed buckles.
  fabric=(1-ramp(m,.04,.32))*(1-ramp(L,.13,.29))*ramp(L,.038,.06)
  v=np.clip(.165+(L-.08)*.85,.055,.18)*fabric
  a+=v[...,None]*np.array([1,.94,.87],dtype='f')
  s*=1-.3*fabric
 if k in ['Bufanda','Tabardo']:
  dye=ramp(r-g,.09,.23)
  a+=dye[...,None]*np.array([.023,.01,.004],dtype='f')
  s*=1-.38*dye
 if k=='Brazos':
  cloth=(1-ramp(m,.08,.5))*ramp(L,.42,.7)
  a*=1-.20*cloth[...,None]
 rgb(a).save(dest/(k+'Color.png'),compress_level=2)
 rgb(normal*.5+.5).save(dest/(k+'Normal.png'),compress_level=2)
 black=Image.new('L',m.shape,0)
 Image.merge('RGBA',(metal,black,black,rgb(s))).save(dest/(k+'Metal.png'),compress_level=2)
 print(k,flush=True)
