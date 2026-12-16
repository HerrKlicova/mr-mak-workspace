from PIL import Image,ImageDraw
from pathlib import Path
import sys
a,b=map(int,sys.argv[1:3])
size=192
out=Image.new('RGB',(size*6,size*((b-a+2)//3)))
for j in range(a,b+1):
 n=int(Path('frames/clips.txt').read_text(encoding="utf-8-sig").splitlines()[j].split('|')[5])
 for i in [0,1]:
  f=n//2 if len(sys.argv)<4 else (n-1 if sys.argv[3]=='end' else int(sys.argv[3]))
  path=Path(f'frames/a{j:02}_{i}_{f:03}.png')
  if not path.exists():continue
  im=Image.open(path).resize((size,size))
  ImageDraw.Draw(im).text((3,4),str(j),fill='white')
  out.paste(im,(size*((j-a)%3*2+i),size*((j-a)//3)))
out.save('grid.jpg',quality=94)
