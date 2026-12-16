import numpy as np,struct
from pathlib import Path
root=Path('../quinta')
exec((root/'compare.py').read_text().split('def sample')[1].split('parts,faces=sample')[0].join(['def sample','']))
for f in [0,5,16]:
 parts,faces=sample(2,f,1)
 i,j=np.where(np.linalg.norm(parts[1][:,None,:]-parts[2][None,:,:],axis=2)<.00001)
 a=np.loadtxt(root/f'frames/target{f}.txt',delimiter=',')
 e,w,z,y,t,fw,up=a[:7];R=np.stack([np.cross(y,z),y,z]).T
 q=(parts[1][np.unique(i)][:,[0,2,1]]-w)@R
 print(f,len(q), (q.min(0)*1000).round(),(q.max(0)*1000).round(),(R.T@(t-w)*1000).round())
 a1=(parts[1][:,[0,2,1]]-w)@R;print([(x,np.ptp(a1[np.abs(a1[:,0]*1000-x)<10,1:]*1000,axis=0).round().tolist()) for x in range(-120,1,20)])

