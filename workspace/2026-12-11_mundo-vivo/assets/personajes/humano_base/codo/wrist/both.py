import numpy as np
from pathlib import Path
def data(f):
 with open(f'frames/final{f}.bin','rb') as fp:
  def arr(t,n):
   return np.fromfile(fp,t,n)
  def size():return arr('<i4',1)[0]
  p=[];tri=[]
  for k in range(4):
   p.append(arr('<f4',size()*3).reshape(-1,3));tri.append(arr('<i4',size()).reshape(-1,3))
  sh,e,h,x,y,z=arr('<f4',18).reshape(6,3);rest=arr('<f4',len(p[1]))
  for k in range(2):
   p.append(arr("<f4",size()*3).reshape(-1,3));tri.append(arr("<i4",size()).reshape(-1,3))
 return p,tri,sh,e,h,x,y,z,rest
history=[];ends=[];tips=[]
for f in range(27):
 p,t,s,e,h,x,y,z,r=data(f)
 a=(h-e)/np.linalg.norm(h-e);d=np.cross(a,y)
 local=(p[1]-e)@np.stack([a,y,d]).T*1000
 history.append(local);ends.append((p[3]-h)@np.stack([x,y,z]).T*1000)
 tips.append(np.mean(p[3][np.unique(t[3][-10:])],axis=0))
 if f in (0,5,16):
  print(f,'palm',-y.round(3),'elbow',e.round(3),'wrist',h.round(3))
  print('slices',[(i,np.ptp(local[np.abs(1000*r-i)<14,1:],axis=0).round().astype(int).tolist()) for i in [600,660,700,745,773,795,824]])
print('drift mm',np.max(np.ptp(ends,axis=0)))
print('step mm in forearm frame',np.max(np.linalg.norm(np.diff(history,axis=0),axis=-1)))
print('end displacement',np.max(np.linalg.norm(history[0]-history[-1],axis=1)))
print('tool travel',np.round(np.linalg.norm(np.diff(tips,axis=0),axis=1)*1000))

