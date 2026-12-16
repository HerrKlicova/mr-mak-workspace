from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
clips=Path('frames/clips.txt').read_text(encoding='utf-8-sig').splitlines()
def sheet(name,pairs):
 w=320
 o=Image.new('RGB',(4*w,(len(pairs)+3)//4*w))
 for j,(k,i,v) in enumerate(pairs):
  p=Path(f'play/a{k:02}_{v}_{i:03}.jpg')
  if not p.exists():continue
  img=Image.open(p).resize((w,w))
  ImageDraw.Draw(img).text((8,5),f'{k} / {i}',fill='white')
  o.paste(img,(j%4*w,j//4*w))
 o.save(name+'.jpg',quality=94)
sheet('grips',[(j,i,0) for j,i in [(0,19),(0,20),(0,36),(0,37),(5,17),(5,19),(5,20),(5,43),(3,12),(4,24),(4,38),(6,2)]])
sheet('steps',[(j,i,1) for j,i in [(13,0),(13,8),(13,18),(13,30),(18,1),(18,7),(18,15),(19,14),(20,5),(21,6),(22,7),(28,15)]])
