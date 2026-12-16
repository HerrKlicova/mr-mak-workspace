from pathlib import Path
src=Path('both.py').read_text().split('history=[]')[0]
exec(src.replace('frames/','../neutro/frames/'))
old=data
exec(src)
for f in range(27):
 a,t,*bones=old(f)
 b,u,*joints=data(f)
 assert all(np.array_equal(x,y) for x,y in zip(t+bones,u+joints))
 assert all(np.array_equal(a[i],b[i]) for i in [0,3])
 r=bones[-1]
 for mask in [r<.616,r>.812]:
  assert np.max(np.linalg.norm(a[1][mask]-b[1][mask],axis=1))<.000002
print('27 matched skeletons, topology, upper arm, hammer and preserved ends')
