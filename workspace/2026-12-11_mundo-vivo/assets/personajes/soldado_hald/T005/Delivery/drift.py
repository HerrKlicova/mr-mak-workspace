import json,numpy as np
from pathlib import Path
lines=[s.split() for s in Path('qa.log').read_text(encoding='utf8',errors='ignore').splitlines() if s.startswith('CONTACT ')]
for file in sorted(Path('.').glob('A*.targets')):
 k=file.stem
 a=np.array(json.loads(file.read_text()))
 errors=[]
 for level in '012':
  arr=np.array([v[3:] for v in lines if v[1]==k and v[2]==level],float)
  assert len(arr)==len(a)
  for side in range(2):
   for j in [2+side*3,8+side*3]:
    real=arr[:,[j,j+2,j+1]]*[-1,-1,1]
    delta=real-a[:,side,:3]
    live=a[:,side,3]>0
    contact=delta[live]
    err=np.linalg.norm(np.ptp(contact,axis=0))
    errors.append(err)
    if err>.004 and level=='1':print('drift',j, np.round(np.ptp(contact,axis=0)*1000,1))
 print(k,len(arr),'peak-to-peak bound mm',round(max(errors)*1000,3),'sole range mm',np.round([min(arr[:,1])*1000,max(arr[:,1])*1000],2))
