from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from collections import Counter
import subprocess as sp
clips=[x.split('|') for x in Path('frames/clips.txt').read_text(encoding='utf-8-sig').splitlines()]
x=np.loadtxt('play/play0.txt')
assert len(clips)==34
ms=[]
summary=[]
for i,row in enumerate(clips):
 n=int(row[5])+int(row[4]=='False')
 samples=x[x[:,0]==i]
 assert len(samples)==n,(i,len(samples),n)
 f=np.arange(n)
 assert np.array_equal(f,samples[:,1])
 expected=f/(n if row[4]=='True' else n-1)
 assert abs(samples[:,2]-expected).max()<.0001,(i,abs(samples[:,2]-expected).max())
 assert np.all(samples[:,4]==14)
 for view in range(2):
  for k in f:
   path=Path(f'play/a{i:02}_{view}_{k:03}.jpg')
   assert path.is_file() and path.stat().st_size>10000,path
 ms.extend(samples[1:,5])
 summary.append(f'{i:02} {row[1]} {n} {1000*samples[:,3].min():.2f} {1000*samples[:,3].max():.2f} {np.median(samples[1:,5]):.3f}')
print('clips',len(clips),'poses',len(x),'frames',2*len(x))
print('ms median p95 max',np.percentile(ms,[50,95,100]))
print('first-frame', np.percentile(x[x[:,1]==0,5],[50,95,100]))
print('walk',summary[13])
Path('play-checks.txt').write_text('index clip poses lowest_mm highest_minimum_mm median_ms\n'+'\n'.join(summary)+'\n')

