exec(open('inspectpose.py').read().split('history=[]')[0])
for f in [0,5,16]:
 p,t,s,e,h,x,y,z,r=data(f)
 a=(h-e)/np.linalg.norm(h-e);d=np.cross(a,y)
 local=(p[1]-e)@np.stack([a,y,d]).T*1000
 for i in range(10,101,15):
  v=local[t[1][:,[0,1,2]]];u=np.roll(v,-1,axis=1)
  valid=(v[:,:,0]<i)&(u[:,:,0]>=i)
  v,u=v[valid],u[valid];q=v+(u-v)*((i-v[:,0])/(u[:,0]-v[:,0]))[:,None]
  if len(q):print(f,i,np.round(q[:,2].min()),np.round(q[:,2].max()),np.round(np.ptp(q[:,1])))

