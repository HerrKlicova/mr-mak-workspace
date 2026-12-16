from pathlib import Path
r=Path(__file__).parent
rows={}
for line in (r/'qa/audit.txt').read_text().splitlines():
 n,*a=line.split();rows.setdefault(n,[]).append(list(map(float,a)))
for n,a in rows.items():
 if n.startswith(('Golpe','Bloqueo','Recibir','Reposo')):
  print(n,'outer,inner mm',*[round(max(v[i] for v in a)*1000,1) for i in [1,2]],'frames outside',sum(v[1]>0 for v in a))
 if n in ('CaerHerido','HeridoSuelo','Levantarse'):
  print(n,'lowest',min(v[-1] for v in a),'knees height, forward, min',a[0 if n=='Levantarse' else -1][3:])
