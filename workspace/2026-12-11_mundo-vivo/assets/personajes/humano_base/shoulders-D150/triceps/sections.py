import numpy as np
from PIL import Image
def read(s,n):
 l=open(f'{s}{n}tri.txt').readlines()
 return np.array([list(map(float,x.split())) for x in l if ' ' in x]),np.array([int(x) for x in l if ' ' not in x]).reshape(-1,3)
def section(s,n):
 v,t=read(s,n);a=v[t];b=a[:,[1,2,0]]
 def z(y):
  i=(a[:,:,1]<y)!=(b[:,:,1]<y)
  v1=a[i];v2=b[i]
  p=v1[:,2]+(v2[:,2]-v1[:,2])*(y-v1[:,1])/(v2[:,1]-v1[:,1])
  return round(float(p.min()*100),1),round(float((p.max()-p.min())*100),1)
 return [z(h/100) for h in range(114,142,2)]
for s in 'FM':
 for n in [9,13,14,15]:
  v,t=read(s,n);w,_=read(s,9)
  print(s,n,section(s,n),'xy',abs(v[:,:2]-w[:,:2]).max())
