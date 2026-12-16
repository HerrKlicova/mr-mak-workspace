import numpy as np
from pathlib import Path
lines=[s.split() for s in Path('qa.log').read_text(encoding="utf-8",errors="replace").splitlines() if s.startswith('HIP ')]
for k in sorted({s[1] for s in lines}):
 a=np.array([v[4:] for v in lines if v[1]==k and v[2]=='0'],float)
 print(k,'XYZ mm',np.round(np.ptp(a[:,:3],axis=0)*1000,1),'roll yaw chest deg',np.round(np.degrees(np.ptp(np.arcsin(a[:,3:6]),axis=0)),1),'knee/hand',np.corrcoef(a[:,6]-a[:,7],a[:,8])[0,1].round(2))
