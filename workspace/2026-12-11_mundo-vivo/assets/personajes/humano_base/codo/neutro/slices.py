exec(open('inspectpose.py').read().split('history=[]')[0])
for f in [0,5,16]:
 p,t,s,e,h,x,y,z,r=data(f)
 a=(h-e)/np.linalg.norm(h-e);d=np.cross(a,y)
 local=(p[1]-e)@np.stack([a,y,d]).T*1000
 for i in range(90,251,10):
  v=local[t[1][:,[0,1,2]]];u=np.roll(v,-1,axis=1)
  valid=(v[:,:,0]<i)&(u[:,:,0]>=i)
  v,u=v[valid],u[valid];q=v+(u-v)*((i-v[:,0])/(u[:,0]-v[:,0]))[:,None]
  if len(q):print(f,i,len(q),np.ptp(q,axis=0)[1:].round(),np.round((q.min(0)+q.max(0))[1:]/2))
