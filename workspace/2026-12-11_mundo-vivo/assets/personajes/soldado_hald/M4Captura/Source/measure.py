from pathlib import Path
import numpy as np,re,json,sys
r=Path(__file__).parent
rows={}
for line in (r/'qa/metrics.txt').read_text().splitlines():
 n,i,y,z,b,coords=line.split(' ',5)
 vals=[float(v.replace(',','.')) for v in [y,z,b]]+list(map(float,re.findall(r'-?\d+\.\d+',coords)))
 rows.setdefault(n,[]).append(vals)
fix={}
for k,v in rows.items():
 a=np.array(v)
 if a.shape[1]!=21:print(k,a.shape);continue
 print(k,len(a),'low mm',*(np.round(1000*a[:,0].min(axis=0),1),np.round(1000*a[-1,0],1)),'body range',*(np.round(1000*np.array([a[:,2].min(),a[:,2].max(),a[-1,2]]),1)),'feet drift',np.round(np.linalg.norm(a[:,9:15]-a[0,9:15],axis=1).max(),3))
 if k.startswith(('Caer','Herido','Levantarse','Muerte')):
  fix[k]=list(.0015-a[:,2])
for k,j,i in [('Golpe1','Golpe2',23),('Golpe2','Golpe3',23),('BloqueoEntrar','BloqueoMantener',-1),('BloqueoMantener','BloqueoSalir',-1),('CaerHerido','HeridoSuelo',-1),('HeridoSuelo','Levantarse',-1),('Levantarse','Golpe1',-1)]:
 if k in rows and j in rows and i<len(rows[k]):print(k,j,round(np.abs(np.subtract(rows[k][i][3:],rows[j][0][3:])).max(),5))
if 'save' in sys.argv:
 assert len(fix)==6 and len(fix['CaerHerido'])==109
 fix['CaerHerido'][0]=fix['Levantarse'][-1]=0
 for n in ('MuerteA','MuerteB','MuerteC'):fix[n][0]=0
 (r/'fixes.json').write_text(json.dumps(fix))
