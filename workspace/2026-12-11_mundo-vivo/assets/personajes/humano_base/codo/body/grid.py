from PIL import Image
from pathlib import Path
for mode,poses in [(0,[20,70,110,130,160]),(1,[0,10,30,50,60,70,80,90]),(2,[20,60,110,140])]:
 w=260;out=Image.new('RGB',(w*len(poses),2*w))
 for j,k in enumerate(poses):
  for i in [0,1]:
   name=f'frames/anat{mode}{i}_{k:03d}.png'
   if Path(name).exists():out.paste(Image.open(name).resize((w,w)),(j*w,i*w))
 out.save(f'grid{mode}.jpg',quality=92)
