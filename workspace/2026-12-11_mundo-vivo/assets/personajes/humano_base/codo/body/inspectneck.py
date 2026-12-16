import numpy as np
def data(f):
 with open(f'frames/neck{f}.bin','rb') as fp:
  def n():return int(np.fromfile(fp,'i',1)[0])
  for i in range(2):
   r,p,v=np.fromfile(fp,'f',n()*9).reshape(3,-1,3)
   t=np.fromfile(fp,'i',n()).reshape(-1,3)
   yield r,p,v,t
if __name__=='__main__':
 for r,p,v,t in data(70):
  print(r.shape,r.min(0),r.max(0),p.min(0),p.max(0))
  _,ix=np.unique(r.round(5),axis=0,return_inverse=True)
  a=ix.flatten()[t];u,c=np.unique(np.sort(np.vstack([a[:,[0,1]],a[:,[1,2]],a[:,[2,0]]]),1),axis=0,return_counts=True)
  k=np.isin(ix.flatten(),u[c==1]) & (r[:,1]>1.41)&(r[:,1]<1.55)
  print('edges',k.sum(), np.round(np.c_[r[k],p[k]][::max(1,int(k.sum()/8))],3))
  print('rings',[(round(y,3),int((np.abs(r[:,1]-y)<.001).sum())) for y in np.unique(np.round(r[(r[:,1]>1.455)&(r[:,1]<1.53),1],3)) if (np.abs(r[:,1]-y)<.001).sum()>10])
