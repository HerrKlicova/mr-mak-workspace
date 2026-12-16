import numpy as np
d=np.load('hand.npz');a=d['v'];e=d['e']
def split(mask):
 free=set(np.where(mask)[0]);out=[]
 while free:
  g={free.pop()}
  while True:
   t={j for i,j in e if i in g}|{i for i,j in e if j in g}
   n=t&free
   if not n:break
   g|=n;free-=n
  out.append(list(g))
 return sorted(out,key=lambda k:a[k,1].mean())
for x in [855,875,890,900,910,915,920,930,940,950,960,970]:
 print(x,[(len(g),*np.round(a[g].mean(0)).astype(int).tolist()) for g in split(a[:,0]>x)])
for i,g in enumerate(split(a[:,0]>920)):
 print(i,a[g].min(0).round(),a[g].max(0).round())
for y in [-50,-60,-70]:
 print(y,[(len(g),a[g].min(0).round(),a[g].max(0).round()) for g in split(a[:,1]<y)])
v=np.loadtxt('../quinta/frames/meshMartillo.txt',delimiter=',')*1000
for y in (-130,-80,-40,0,50,100):
 b=v[abs(v[:,1]-y)<30]
 if len(b):print('handle',y,b.min(0).round(),b.max(0).round())
