from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib
im=Image.new("RGB",(8*148,6*148))
for j,f in enumerate(sorted(Path('.').glob('A*.targets'))):
 n=len(json.loads(f.read_text()))
 for side in ['front','side']:
  print(f.stem,side,len(set(hashlib.sha256(Path(f'{f.stem}_{side}{i}.png').read_bytes()).digest() for i in range(n))),n)
 for i in range(8):
  im.paste(Image.open(f'{f.stem}_{"side" if i<4 else "front"}{round((i%4)*n/4)}.png').resize((148,148)),(148*i,148*j))
im.save('sheet.jpg',quality=92)
