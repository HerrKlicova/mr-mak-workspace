from PIL import Image,ImageDraw,ImageFont
import sys
for j in range(3):
 variants=[0,7]+list(map(int,sys.argv[1:]))
 w=340
 page=Image.new('RGB',(w*len(variants),824),'#162536')
 d=ImageDraw.Draw(page)
 for col,n in enumerate(variants):
  d.text((w*col+w//2,24),['Juego','Punto de partida','Propuesta','B','C'][col],anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',22))
  for row,sex in enumerate('FM'):
   im=Image.open(f'{sex}{n}_{j}.png')
   page.paste(im.crop((78,0,642,640)).resize((w,386)),(col*w,48+row*389))
 page.save('Forma'+str(j)+'.png')
