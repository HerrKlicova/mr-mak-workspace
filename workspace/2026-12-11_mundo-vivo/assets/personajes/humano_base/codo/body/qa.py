import numpy as np
from pathlib import Path
def data(i):
 with open(f'frames/gait{i}.bin','rb') as fp:
  def read():
   a=np.fromfile(fp,'f',12).reshape(4,3)
   return a,np.fromfile(fp,'f',int(np.fromfile(fp,'i',1)[0])*3).reshape(-1,3)
  return [read(),read()]
def angle(a,b,c):
 v=a-b;w=c-b
 return 180-np.degrees(np.arccos(np.clip(v@w/np.linalg.norm(v)/np.linalg.norm(w),-1,1)))
if __name__=='__main__':
 for i in range(0,100,5):
  if not Path(f'frames/gait{i}.bin').exists():continue
  (p,v),(q,w)=data(i)
  print(i,'hip',round(500*(p[0,1]+q[0,1])),'R/L floor',round(1000*v[:,1].min(),2),round(1000*w[:,1].min(),2),'knee',round(angle(*p[:3]),1),'ankle z',round(p[2,2]*1000))
