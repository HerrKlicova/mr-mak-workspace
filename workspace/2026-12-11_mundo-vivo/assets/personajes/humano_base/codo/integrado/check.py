from pathlib import Path
import numpy as np,struct,re
s=Path('../quinta/compare.py').read_text()
exec(s[s.index('def sample('):s.index('parts,faces=sample(')])
delta=[]
for f in range(27):
 root=Path('../quinta');before=sample(2,f,1)[0]
 root=Path('.');after=sample(2,f,1)[0]
 delta.append([np.linalg.norm(b-a,axis=1).max()*1000 for b,a in zip(before,after)])
print('V5 maximum pre-adapter differences mm, right arm, forearm, original hand and bilateral torso',np.max(delta,axis=0))
assert np.max(np.array(delta)[:,:2])<.001
assert Path('frames/motion.csv').read_bytes()==Path('../quinta/frames/motion.csv').read_bytes()
log=Path('run.log').read_text(encoding='utf-8',errors='ignore')
for i in [0,1]:
 n=re.findall('^XRJOIN '+str(i)+r' (\d+) (\d+) (\S+)',log,re.M)
 print('wrist',i,len(n),set(k for _,k,_ in n),max(float(v) for _,_,v in n))
 assert len(n)==121 and all(k=='31' and float(v)<.001 for _,k,v in n)
print('Angles and positions match all samples')
