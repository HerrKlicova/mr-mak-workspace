from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
r=Path(__file__).parent
out=Image.new('RGB',(768,414),'#192227')
for i,name in enumerate(['old','contact']):
 im=Image.open(r/f'qa/{name}2.png')
 out.paste(im.crop((0,48,384,324)),(384*i,42))
 im=Image.open(r/f'qa/{name}0.png')
 out.paste(im.crop((0,221,384,317)),(384*i,318))
 ImageDraw.Draw(out).text((i*384+14,9),['Antes','Ahora'][i],font=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',18),fill='#ffd697')
 vals=[list(map(float,l.split()[1:])) for l in (r/f'qa/{name}.txt').read_text().splitlines() if 'Piernas' in l]
 for lo,hi in [(-.32,-.14),(-.14,-.04)]:
  print(name, min((y,z) for x,y,z in vals if lo<z<hi))
out.save(r/'Rodilla.png')
