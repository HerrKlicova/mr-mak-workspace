from pathlib import Path
import numpy as np,struct,csv
rows=list(csv.DictReader(open('frames/motion.csv')))
for j in range(1,11):
 data=[r for r in rows if int(r['clip'])==j]
 if not data:continue
 print(j,len(data),min(float(r['final_deg']) for r in data),*[max(abs(float(r[k])) for r in data) for k in ('beforePitch','afterPitch','beforeSide','afterSide')])
 for i in [0,1]:
  prev=None;d=[]
  for r in data:
   with open(f"frames/arm{j}_{int(r['frame']):03d}_{i}.bin",'rb') as fp:
    def count():return struct.unpack('<i',fp.read(4))[0]
    for part in range(2):
     v=np.fromfile(fp,'<f4',count()*3).reshape(-1,3)
     fp.seek(count()*4,1)
    if prev is not None:d.append(np.linalg.norm(v-prev,axis=1).max())
    prev=v
  if d:print(' max step mm',i,round(max(d)*1000,2),np.argmax(d)+1)
