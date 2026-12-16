from pathlib import Path
src=Path('qa.py').read_text().split('out=[]')[0].replace('np.ptp(q,axis=0)[1:]','[q[:,2].max(),q[:,2].min()]').replace('90,241','50,241')
exec(src)
for path in ['../neutro/','']:
 exec(Path('inspectpose.py').read_text().split('history=[]')[0].replace('frames/',path+'frames/'))
 for f in [5,16]:
  p,t,s,e,h,x,y,z,r=data(f)
  print(f,widths(p[1],t[1],e,h,x,y).T.round().astype(int).tolist())
