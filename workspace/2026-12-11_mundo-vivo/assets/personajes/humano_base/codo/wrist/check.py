exec(open('both.py').read().split('history=[]')[0])
new=data
exec(open('both.py').read().split('history=[]')[0].replace('frames/','../perfil/frames/'))
def holes(t,n):
 e=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]])
 u,c=np.unique(np.sort(e,axis=1),axis=0,return_counts=True)
 b=u[c==1]
 return len(b[(b.max(1)<n)&(b.max(1)>n-45)])
for i in range(27):
 a,t,*bones=data(i)
 b,u,*joints=new(i)
 assert all(np.array_equal(x,y) for x,y in zip(a+bones,b+joints))
 for k,n,h in [(2,6737,3),(5,6739,6)]:
  assert holes(t[k],n)==h and holes(u[k],n)==0
  assert np.array_equal(t[k][:-75 if k==2 else -73],u[k][:-76 if k==2 else -75])
joins=[l.split() for l in open('run.log',encoding='utf8') if l.startswith('XRJOIN ')]
assert len(joins)==242 and all(float(j[-1])==0 for j in joins)
print('27 poses, all vertices and joints unchanged, no open palm rim edges, 242 joins with zero reported gap')
