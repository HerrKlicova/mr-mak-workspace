from pathlib import Path
import numpy as np,re
d=Path(__file__).parent
def read(n):
 lines=[x for x in Path('C:/Dev/MV-Axilas/Equipped'+n+'.log').read_text(errors='ignore').splitlines() if x.startswith(('POSE ','ARM ','TAKE ','DONE '))]
 (d/(n+'.txt')).write_text('\n'.join(lines))
 poses=np.array([x.replace(',','.').split()[3:9] for x in lines if x.startswith('POSE ')],float)
 out={}
 for x in lines:
  if x.startswith('ARM '):
   out.setdefault(x.split()[1][9:],[]).append(list(map(float,re.findall(r'-?\d+\.\d+',x))))
 return poses,{k:np.array(v).reshape(-1,4,3) for k,v in out.items()}
p,a=read('Base');q,b=read('New')
print('poses',p.shape,'max delta',np.abs(p-q).max(axis=0))
for k,v in b.items():
 m=np.linalg.norm(np.diff(v,axis=0),axis=-1)
 print(k,'peak step',round(m.max(),3),m.max(axis=1).argmax(),'seam',round(np.linalg.norm(v[-1]-v[0],axis=1).max(),4))
for k,j in [('ArcoTensar','ArcoApuntar'),('ArcoApuntar','ArcoSoltar'),('MuroEntrar','MuroMantener')]:print(k,j,np.abs(b[k][-1]-b[j][0]).max())
