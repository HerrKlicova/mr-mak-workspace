from pathlib import Path
import numpy as np,re
d=Path(__file__).parent
def read(tag):
 lines=[x for x in Path('C:/Dev/MV-Axilas/'+tag+'.log').read_text(errors='ignore').splitlines() if x.startswith(('POSE ','ARM ','TAKE ','DONE ','TRACE ','CONTACT '))]
 (d/(tag+'.txt')).write_text('\n'.join(lines))
 return lines
a,b=map(read,['GloveBase','GloveFinal'])
for t in ('ARM','POSE','TAKE'):
 x,y=[[l for l in ls if l.startswith(t)] for ls in [a,b]]
 print(t,len(x),len(y),x==y)
for n in ('ArcoTensar','ArcoApuntar','ArcoSoltar','BallestaRecargar'):
 p=np.array([list(map(float,re.findall(r'-?\d+\.\d+',x))) for x in b if x.startswith('TRACE') and n in x])
 if len(p)<2:continue
 for k in (6,10):
  q=p[:,k:k+4];ang=np.degrees(2*np.arccos(np.clip(abs((q[:-1]*q[1:]).sum(1)),0,1)));print(n,k,ang.argmax(),round(ang.max(),2))
 c=[float(x.split()[-1].replace(',','.')) for x in b if x.startswith('CONTACT') and n in x]
 print('contact',len(c),max(c or [0]))

