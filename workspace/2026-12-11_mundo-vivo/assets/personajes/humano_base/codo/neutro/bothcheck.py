from pathlib import Path
from mathutils.bvhtree import BVHTree as B
import numpy as np
exec(Path('both.py').read_text().split('history=[]')[0])
for f in range(27):
 p,t,s,e,h,x,y,z,r=data(f)
 trees=[B.FromPolygons(a*1000,b,all_triangles=True) for a,b in zip(p,t)]
 for i in [1,2]:
  if trees[i].overlap(trees[3]):print("TOOL",f,i,len(trees[i].overlap(trees[3])))
 bad=[]
 for i,j in trees[1].overlap(trees[1]):
  if i>=j or set(t[1][i])&set(t[1][j]):continue
  if min(r[t[1][i]])<.67:continue
  if np.min(np.linalg.norm(p[1][t[1][i]][:,None]-p[1][t[1][j]],axis=2))<.00001:continue
  bad.append((i,j))
 if bad:print("FOLD",f,len(bad))
 for i,j in [(0,1),(4,5)]:
  extra=[(l,m) for l,m in trees[i].overlap(trees[j]) if np.min(np.linalg.norm(p[i][t[i][l]][:,None]-p[j][t[j][m]],axis=2))>.00001]
  if extra:print("ADJ",f,i,len(extra))
 overlap=trees[1].overlap(trees[2])
 gaps=[(i,j) for i,j in overlap if np.min(np.linalg.norm(p[1][t[1][i]][:,None]-p[2][t[2][j]],axis=2))>.00001]
 if gaps:print('SEAM',f,len(gaps))
print('Checked 27')


