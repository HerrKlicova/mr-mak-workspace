import numpy as np
d=np.load('134.npz');a=d['a'];print(a[a[:,1]<-15].round()[:25])
def calc(x):
 u,v,i,j=x;pt=a-[u,v,0];ax=np.array([i,j,1]);ax=ax/np.linalg.norm(ax);r=np.linalg.norm(pt-(pt@ax)[:,None]*ax,axis=1);return r
rng=np.random.default_rng(42);x=np.array([-30.,78.,0.,.21])
for s in np.geomspace(4,.01,1000):
 y=x+rng.normal(size=4)*s*[1,1,.03,.03]
 if abs(y[0]+30)<10 and abs(y[1]-78)<12 and calc(y).min()>calc(x).min():x=y
print(x,calc(x).min())
for g in np.unique(d['g']):print(g,round(calc(x)[d['g']==g].min(),1))
