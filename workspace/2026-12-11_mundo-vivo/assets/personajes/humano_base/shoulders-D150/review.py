from PIL import Image,ImageDraw,ImageFont
out=Image.new('RGB',(1260,1004),'#162536')
for i,name in enumerate(['Frente','Tres cuartos','Perfil']):
 ImageDraw.Draw(out).text((i*420+210,24),name,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',22),anchor='mm')
 for row,sex in enumerate('FM'):
  im=Image.open(f'{sex}9_{[0,2,1][i]}.png')
  out.paste(im.crop((90,0,630,610)).resize((420,474)),(i*420,50+row*477))
out.save('Review.png')
out.resize((756,602)).save('Proof.png')
