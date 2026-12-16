from PIL import Image
import numpy as np,glob
for id in ['Fa','Ma','Fb','Mb','Fc','Mc','Ha','Hb','Hc']:
 imgs=[np.asarray(Image.open(f)) for f in sorted(glob.glob('motion/'+id+'*.png'))]
 masks=[np.any(x!=x[0,0],axis=2) for x in imgs]
 bounds=[np.where(m) for m in masks]
 dif=[np.count_nonzero(m!=masks[i-1]) for i,m in enumerate(masks)]
 print(id,len(set(x.tobytes() for x in imgs)),min(x.min() for y,x in bounds),max(x.max() for y,x in bounds),min(y.min() for y,x in bounds),max(y.max() for y,x in bounds),'wrap',dif[0],max(dif))
