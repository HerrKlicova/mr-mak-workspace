from pathlib import Path
import numpy as np
exec(Path('inspectpose.py').read_text().split('history=[]')[0])
def widths(mesh,tri,e,h,x,y):
 a=(h-e)/np.linalg.norm(h-e);d=np.cross(a,y)
 local=(mesh-e)@np.stack([a,y,d]).T*1000
 def section(i):
  v=local[tri];u=np.roll(v,-1,axis=1);valid=(v[:,:,0]<i)&(u[:,:,0]>=i)
  v,u=v[valid],u[valid];q=v+(u-v)*((i-v[:,0])/(u[:,0]-v[:,0]))[:,None]
  return np.ptp(q,axis=0)[1:]
 return np.array([section(i) for i in range(90,241,10)])
out=[];roll=[];travel=[];up=[];drift=[];grip=[]
for f in range(27):
 p,t,s,e,h,x,y,z,r=data(f)
 out.append(widths(p[1],t[1],e,h,x,y))
 fore=(h-e)/np.linalg.norm(h-e)
 plane=np.cross(fore,e-s);plane/=np.linalg.norm(plane)
 roll.append(np.degrees(np.arctan2(np.linalg.norm(np.cross(plane,y)),plane@y)))
 up.append(np.degrees(np.arcsin(-y[1])))
 basis=np.stack([x,y,z]).T
 drift.append((p[3]-h)@basis*1000)
 grip.append(((p[2]-h)@basis)[0]*1000)
print("range of inward palm elevation",min(up),max(up),"max axial offset",max(roll))
print("first, low and neutral cross-sections mm")
for i in [0,5,16]: print(i,np.round(out[i]).astype(int).T.tolist())
print('width max adjacent frame change',np.max(np.abs(np.diff(out,axis=0))))
print('tool drift mm',np.max(np.ptp(drift,axis=0)))
print('shaft placed',np.round(np.mean(drift[0],axis=0)))
print('max adjacent wrist-local hand mesh sample step',np.max(np.abs(np.diff(grip,axis=0))))
