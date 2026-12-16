from mathutils.bvhtree import BVHTree as B
import numpy as np
def mesh(name,hand=True):
 with open('frames/'+name+'.bin','rb') as fp:
  def read(dtype):
   return np.fromfile(fp,dtype,3*np.fromfile(fp,'<i4',1)[0]).reshape(-1,3)
  a=read('<f4');t=read('<i4')
 if hand:
  f=np.clip((.060-a[:,0])/.039,0,1);f=f*f*(3-2*f)
  a[:,1]*=1+.125*f;a[:,2]*=1+.12*f
 return B.FromPolygons(a*1000,t,all_triangles=True),t,a
def check(name,tool):
 b,t,v=mesh(name)
 return {(i,j) for i,j in b.overlap(b) if i<j and not set(t[i])&set(t[j])},set(b.overlap(tool)) if tool else set(),v
peak=[]
for k in range(2,191,2):
 tool=mesh('tool%dxr'%k,False)[0] if k>102 else None
 a,b,v=check('right%dxr'%k,tool)
 c,d,w=check('right%dshape'%k,tool)
 if c-a or d-b:print(k,'new',len(c-a),len(d-b))
 peak.append(np.linalg.norm(w-v,axis=1).max()*1000)
print('95 poses',max(peak),peak[-1])
