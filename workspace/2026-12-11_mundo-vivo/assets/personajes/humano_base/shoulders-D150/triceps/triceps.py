from PIL import Image,ImageDraw,ImageFont
for j,title in [(1,'Perfil'),(0,'Frente'),(3,'Posterior'),(4,'Detalle')]:
 w,h=(348,480) if j in [1,4] else (470,480)
 z=Image.new('RGB',(w*2+4,h*2+56),'#172532')
 for i,n in enumerate([9,14]):
  ImageDraw.Draw(z).text((i*(w+4)+w//2,25),['Anterior','Tríceps revisado'][i],anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',23))
  for k,s in enumerate('FM'):
   im=Image.open(f'{s}{n}_{j}.png')
   x=360 if j!=3 else 375
   z.paste(im.crop((x-w//2,80,x+w//2,560)),(i*(w+4),k*(h+4)+52))
 z.save(title+'-V2.png')
