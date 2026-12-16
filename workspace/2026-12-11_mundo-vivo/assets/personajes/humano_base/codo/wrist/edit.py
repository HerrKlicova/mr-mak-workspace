from video import draw,writer,close
p=writer('Compare')
def pair(n,title,reps,poster=None):
 draw(p,'../../perfil/frames/'+n,n,'Before    /    '+title,'Revised    /    '+title,reps,poster)
for i in range(1,95):pair(f'intro6_{i:03d}','Palm',1)
pair('full6_016','Palm',40,'Palm')
for v,title in [(1,'Right arm'),(5,'Left wrist'),(4,'Forearm'),(0,'Both arms')]:
 for i in range(52):
  pair(f'full{v}_{(i+16)%26:03d}',title,2 if v in [1,5] else 1,title.replace(' ','') if i==4 else None)
close(p)
p=writer('Wrist')
for i in range(1,95):draw(p,f'intro0_{i:03d}',f'intro6_{i:03d}','Both arms','Palm    /    35.5 mm',2)
for v in [1,3,4]:
 for i in range(52):
  j=(i+16)%26
  draw(p,f'full0_{j:03d}',f'full{v}_{j:03d}','Both arms','Right arm    /    Unity',1 if v==1 else 2)
close(p)
