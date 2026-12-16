import json,numpy as np
from pathlib import Path
lines=[s.split() for s in Path('qa.log').read_text().splitlines() if s.startswith('CONTACT ')]
rates={'Correr':(0,3.05),'Esprint':(0,4.35),'GuardiaAdelante':(0,.70),'GuardiaAtras':(0,-.52),'GuardiaIzquierda':(-.40,0),'GuardiaDerecha':(.40,0)}
for clip,rate in rates.items():
 k='A_Humano_'+clip
 mask=np.array(json.loads(Path(k+'.targets').read_text()))[:,:,3].astype(bool)
 maximum=0
 for level in '012':
  arr=np.array([v[3:] for v in lines if v[1]==k and v[2]==level],float)
  assert len(arr)==len(mask)
  for side in range(2):
   for j in [2+side*3,8+side*3]:
    world=arr[:,[j,j+2]]+np.arange(len(arr))[:,None]*rate/30
    groups=np.split(world,np.where(~mask[:,side])[0])
    for g in groups:
     if len(g)>2:maximum=max(maximum,np.linalg.norm(np.ptp(g[1:],axis=0)))
 print(k,round(maximum*1000,4),'mm')
 assert maximum<.0001
