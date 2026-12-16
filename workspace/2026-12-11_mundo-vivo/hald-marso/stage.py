from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw,ImageOps
d=Path(__file__).parent
r=d/'runtime';r.mkdir(exist_ok=True)
def patch(im,k):
 f=d/('uv'+k+'.json')
 if not f.exists():return im
 orig=np.load(d/(k+'.npy')).reshape(-1,3,2)
 moved=np.load(d/(k+'Fix.npy')).reshape(-1,3,2)
 out=im.copy()
 for i in json.loads(f.read_text())[0]:
  tri=orig[i]*[im.width,-im.height]+[0,im.height]
  x,y=np.floor(tri.min(0)).astype(int)
  w,h=np.ceil(tri.max(0)).astype(int)-[x,y]+1
  X,Y=np.round((moved[i,0]-orig[i,0])*[im.width,-im.height]).astype(int)+[x,y]
  mask=Image.new("L",(w,h));ImageDraw.Draw(mask).polygon([tuple(p) for p in tri-[x,y]],fill=255)
  out.paste(im.crop((X,Y,X+w,Y+h)),(x,y),mask)
 return out
def prepare(k,paths):
 for role,name in [("Color","albedo"),("Normal","normal"),("Metal","metallic")]:
  file=paths["marso_"+name]
  output=r/(k+role+'.png')
  if output.exists():continue
  im=Image.open(file).convert('RGB')
  if role=='Metal':
   blue=im.getchannel(0)
   green=Image.open(paths["marso_roughness"]).convert("L")
   zero=Image.new('L',im.size)
   im=Image.merge('RGBA',(blue,zero,zero,ImageOps.invert(green)))
  patch(im,k).save(output,compress_level=2)
  print(k,role,im.size,flush=True)
if __name__=='__main__':
 for k,v in json.loads((d/'sources.json').read_text()).items():prepare(k,v)
