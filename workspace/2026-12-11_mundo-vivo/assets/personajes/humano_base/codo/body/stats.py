from qa import *
for side in [0,1]:
 pp,vv=map(np.array,zip(*[data((k+side*50)%100)[side] for k in range(100)]))
 low=vv[:,:,1].min(1)*1000
 drift=[]
 for k in range(62):
  ix=vv[k,:,1].argmin()
  drift.append(1000*(vv[k+1,ix]-vv[k,ix]+[0,0,.0118]))
 print(side,'support abs mm',max(abs(low[:63])),'swing max',max(low),'drift mm summed xz',np.abs(drift).sum(0)[::2])
 flex=np.array([angle(*p[:3]) for p in pp])
 for title,a in [('knee',flex),('hip',pp[:,0,1]*1000),('ankle Z',pp[:,2,2]*1000)]:
  d=np.abs(np.roll(a,1)-a)
  print(title,'max change',round(d.max(),2),'at',d.argmax(),'range',a.min(),a.max())
