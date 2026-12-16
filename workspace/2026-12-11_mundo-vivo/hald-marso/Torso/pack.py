from pathlib import Path
from PIL import Image
import numpy as np,sys
k=sys.argv[1]
src=Path('../runtime') if k=='Edit' else Path('runtime')
out=Path('Prueba/Acabado')
for role in ['Color','Normal','Metal']:
 im=Image.open(src/('Torso'+role+'.png'))
 assert im.size==(4096,4096)
 def reduce(im):return im.resize((2048,2048),Image.Resampling.LANCZOS)
 if role=='Metal': im=Image.merge('RGBA',tuple(reduce(c) for c in im.split()))
 elif role=='Normal':
  a=np.asarray(reduce(im),dtype='f')/127.5-1
  a/=np.maximum(np.linalg.norm(a,axis=2,keepdims=True),.001)
  im=Image.fromarray(np.uint8(np.clip((a+1)*127.5+.5,0,255)))
 else: im=reduce(im)
 im.save(out/(k+role+'.png'),compress_level=2)
 print(k,role,im.size,im.mode)
