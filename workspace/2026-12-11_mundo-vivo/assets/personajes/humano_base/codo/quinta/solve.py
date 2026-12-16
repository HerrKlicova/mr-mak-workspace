import numpy as np
from math import *
data=np.array([np.loadtxt(f'frames/data{i}.txt',delimiter=',') for i in range(27)])
def R(t):
 c,s=cos(radians(t)),sin(radians(t))
 return np.array([[c,0,s],[0,1,0],[-s,0,c]])
s,e,w,a,u,r,z,*m=data[5]
h=np.stack([r,u,z]).T
p=h.T@[-.001,-.12727,.29036]
def trial(roll,shift,side,flex,verbose=False):
 b=R(roll)@h.T
 d=b@(w-a)+[0,shift,0]
 mat=b@np.array(m).T
 v=mat@R(-side)@np.array([cos(radians(flex)),sin(radians(flex)),0])
 out=[]
 for i,(sh,el,wr,an,up,rt,fw,*_) in enumerate(data):
  H=np.stack([rt,up,fw]).T
  hit=an+H@p
  D=hit-sh
  B=H@(d-p-.256*v)
  x=D[0]*B[0]+D[2]*B[2];y=D[0]*B[2]-D[2]*B[0]
  t=((.305**2-D@D-B@B)*.5-D[1]*B[1])/hypot(x,y)
  if abs(t)>1:return
  opts=[degrees(atan2(y,x)+k*acos(t)) for k in [1,-1]]
  yaw=min([(o+180)%360-180 for o in opts],key=abs)
  A=R(yaw)@H
  E=hit+R(yaw)@B;W=hit+A@(d-p)
  if verbose and i in (0,3,5,9,15,20):print(i,round(yaw,1),E.round(3),W.round(3))
  out.append([yaw,*E,*W,*hit,*(A@mat).T.ravel(),*A.T.ravel()])
 return np.array(out)
if __name__=='__main__':
 for roll in (-45,-20,0,20,45,75):
  print(roll);trial(roll,-.05,15,0,True)
