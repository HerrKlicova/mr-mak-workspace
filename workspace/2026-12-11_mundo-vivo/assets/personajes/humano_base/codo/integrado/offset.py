import numpy as np
from pathlib import Path
p=Path('frames')
def read(f):
 with open(p/f'tool{f}xr.bin','rb') as fp:
  n=np.fromfile(fp,'<i4',1)[0];return np.fromfile(fp,'<f4',3*n).reshape(n,3)
v=read(190)
s=Path('helpers.txt').read_text(encoding='utf-8-sig')
s=s.replace('static V LoadOffset(int f)=>V.zero;', 'static V LoadOffset(int f){switch(f){'+''.join('case %d:return new V(%.8ff,%.8ff,%.8ff);'%(k,*(read(k)[0]-v[0])) for k in range(2,150,2))+'default:return V.zero;}}')
Path('helpers.txt').write_text(s)
