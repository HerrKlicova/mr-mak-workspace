from video import writer,draw,close,pic
from PIL import Image
from pathlib import Path
proc=writer('Neutral')
for i in range(1,95):
 draw(proc,f'intro0_{i:03d}',f'intro2_{i:03d}','01   /   Both arms','Grip detail    ·    35.5 mm',2)
draw(proc,'full0_016','full2_016','01   /   Both arms','Grip detail    ·    35.5 mm',20,'Grip')
for v,reps,loops,title in [(1,1,3,'Side view    ·    Neutral grip'),(3,2,2,'Front view    ·    Half speed'),(4,2,2,'Forearm from above    ·    Half speed')]:
 for n in range(26*loops):
  j=(n+16)%26
  draw(proc,f'full0_{j:03d}',f'full{v}_{j:03d}','02   /   Hammer cycle    ·    Unity',title,reps,'Neutral' if v==1 and n==0 else None)
close(proc)
proc=writer("Details")
for k in range(2):
 for n in range(26):
  j=(16+n)%26
  draw(proc,f"full1_{j:03d}",f"full5_{j:03d}","Right elbow and forearm","Left wrist    /    Relaxed",4,"Details" if n==10 and k==0 else None)
close(proc)
proc=writer('Comparison')
for k in range(3):
 for n in range(26):
  i=(16+n)%26
  draw(proc,f'../../integrado/frames/full0_{i:03d}',f'full0_{i:03d}','Previous    /    Palm up','Revised    /    Palm inward',3 if k==0 else 2,'Comparison' if k==0 and i==5 else None)
close(proc)

