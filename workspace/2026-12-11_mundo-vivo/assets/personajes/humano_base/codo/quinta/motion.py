from solve import *
from pathlib import Path
import sys
e0=trial(17,-.04,13,0)[5]
E,W,T,M,A=e0[1:4],e0[4:7],e0[7:10],e0[10:19].reshape(3,3).T,e0[19:].reshape(3,3).T
def rot(axis,ang):
 x,y,z=axis/np.linalg.norm(axis)
 k=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
 t=radians(ang)
 return np.eye(3)+sin(t)*k+(1-cos(t))*k@k
for f,(sh,el,wr,an,up,rt,fw,*_) in enumerate(data):
 t=(asin(up[1])-asin(data[5,4,1]))/(asin(data[0,4,1])-asin(data[5,4,1]))
 U=rot([0,1,.65],21*t)
 L=rot([1,0,0],-21*t)@rot([.55,0,.84],-32*t)
 e=sh+U@(E-s)
 w1=e+L@(W-E)
 palm=L@M
 tool=L@A
 tip=e+L@(T-E)
 origin=tip-tool@p
 if f in (0,3,5,9,15,20):print(f,*[x.round(3) for x in (e,w1,tip,origin)],round(degrees(acos((e-sh)@(w1-e)/(.305*.256))),1))
 np.savetxt(f"frames/target{f}.txt",np.array([e,w1,palm[:,2],palm[:,1],origin,tool[:,2],tool[:,1],tip,p]),delimiter=',')

