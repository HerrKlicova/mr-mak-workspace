import cv2,numpy as np,sys,json
from pathlib import Path
P=Path(sys.argv[1])
for job in ['talar','martillear']:
 cap=cv2.VideoCapture(str(P/(job+'.mp4')))
 rows=[]
 for i in range(124):
  ok,img=cap.read()
  b,g,r=cv2.split(img[:380 if job=='talar' else 315].astype('int16'))
  bg=np.median(g[:,220:290],axis=1)[:,None];mask=((b-r>6)&(b-g>=0)&(abs(g-bg)>7)&(b>45)&(b<238)).astype('uint8')
  mask[:,:300]=0;mask[:,825 if job=='martillear' else 920:]=0
  l,cc,stats,centers=cv2.connectedComponentsWithStats(cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)))
  ids=[k for k in range(1,l) if stats[k,4]>140 and stats[k,2]<170 and stats[k,3]<150]
  ids.sort(key=lambda k: (-stats[k,4]+(12000 if job=='talar' and centers[k][0]>809 and centers[k][1]>285 and i%62<25 else 0)))
  if i%4==0 and i<48:print(job[:1],i,[(int(centers[k][0]),int(centers[k][1]),stats[k,4]) for k in ids[:2]])
  rows.append(centers[ids[0]].tolist() if ids else None)
 (P/(job+'-screen.json')).write_text(json.dumps(rows))
