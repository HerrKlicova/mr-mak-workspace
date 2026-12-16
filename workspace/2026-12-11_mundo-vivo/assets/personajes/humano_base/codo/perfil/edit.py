from pathlib import Path
src=Path('video.py').read_text().split("if __name__")[0]
exec(src)
proc=writer('Compare')
for v in [1,4]:
 for n in range(52):
  j=(n+5)%26
  name=f'full{v}_{j:03d}'
  draw(proc,'../../neutro/frames/'+name,name,'Before    /    Forearm','Revised    /    Forearm',2,'Compare' if v==1 and n==0 else None)
for v in [6,7]:
 for i in range(1,96):
  name=f'intro{v}_{i:03d}' if i<95 else f'full{v}_016'
  draw(proc,'prev'+name,name,'Before    /    Thumb','Revised    /    Thumb',1 if i<95 else 39,'Thumb' if i==95 and v==6 else None)
close(proc)
proc=writer('Profile')
for i in range(1,95):
 draw(proc,f'intro0_{i:03d}',f'intro6_{i:03d}','01   /   Both arms','Grip    /    35.5 mm',2)
draw(proc,'full0_016','full6_016','01   /   Both arms','Grip    /    35.5 mm',24)
for v in [1,3,4]:
 for n in range(52):
  j=(n+16)%26
  draw(proc,f'full0_{j:03d}',f'full{v}_{j:03d}','02   /   Hammer cycle','Right arm    /    Unity',1 if v==1 else 2,'Profile' if v==1 and n==4 else None)
close(proc)
