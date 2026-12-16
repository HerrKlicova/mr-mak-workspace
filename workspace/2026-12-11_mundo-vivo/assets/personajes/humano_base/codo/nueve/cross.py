import os,sys
sys.path.insert(0,os.environ['TEMP']+'/mv-handfit')
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
d=np.load('../octava/rig.npz');w=d['w'];w/=w.sum(1,keepdims=True)
parent=d['parent'];rest=d['rest'];inv=np.linalg.inv(rest);w=w.astype(float);v=np.c_[d['v'],np.ones(len(w))]
pose=d['poses'][2].astype(float);rel=np.linalg.inv(pose[parent])@pose;rel[0]=pose[0]
ids=[1,2,3,6,7,8,11,12,13,16,17,18,21,22,23]
group=w.argmax(1);masks=[np.where(group==i)[0] for i in ids]
def poseof(x):
 mat=rel.copy()
 rot=np.zeros((15,3));rot[:3]=x[4:13].reshape(3,3);rot[3:,2]=x[13:25];rot[3::3,0]=x[25:]
 mat[ids,:3,:3]=mat[ids,:3,:3]@Rotation.from_rotvec(np.radians(rot)).as_matrix()
 for i in range(1,len(mat)):mat[i]=mat[parent[i]]@mat[i]
 a=((w@((mat@inv)[:,:3].reshape(26,12))).reshape(-1,3,4)@v[:,:,None])[:,:,0]*1000
 return mat,a
x0=np.r_[-42,74,.05,.22,-10,12,32,-14,0,-13,-23,0,-22, -5,4,22, -4,7,22, -9,10,24,-15,14,24, -4,0,1,2]
def distances(a,x):
 ax=np.r_[x[2:4],1];ax/=np.linalg.norm(ax);b=a-[x[0],x[1],0];return np.linalg.norm(b-(b@ax)[:,None]*ax,axis=1)
pairs=np.empty((2,0),int)
def loss(x):
 mat,a=poseof(x);r=distances(a,x)
 contacts=np.array([r[i].min() for i in masks])
 c=np.linalg.norm(a[pairs[0]]-a[pairs[1]],axis=1)
 return np.r_[np.minimum(r-18.49,0)*5, (contacts-18.49)*[.1,.6,.01,.6,1,1,.6,1,1,.6,1,1,.6,1,1],(x-x0)/np.r_[3,4,.09,.07,10,12,11,11,5,7,12,4,8,[5,7,6]*4,[2.7]*4],np.minimum(c-3.4,0)*3,(mat[4,:3,3]*1000-[-70,103,23])*.72,(mat[3,:3,3]*1000-[-68,75,38])*.55,(mat[[9,14,19,24],:2,3]*1000-[[-49,78],[-47,73],[-48,72],[-46,72]]).ravel()*.34]
x=np.load("../octava/tight.npz")["x"]
for k in range(5):
 x=least_squares(loss,x,max_nfev=48,diff_step=.0001).x
 mat,a=poseof(x);r=distances(a,x)
 print(x.round(2),r.min(),[round(float(r[i].min()),1) for i in masks],mat[[1,2,3,4,9,14,19,24],:3,3]*1000)
 pairs=cKDTree(a).query_pairs(10,output_type='ndarray').T
 i,j=group[pairs];pairs=pairs[:,(i//5!=j//5)&(i%5>=2)&(j%5>=2)]
np.savez('tight.npz',mat=mat,x=x,a=a)






