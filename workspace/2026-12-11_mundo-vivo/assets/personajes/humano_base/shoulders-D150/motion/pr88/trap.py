from PIL import Image,ImageDraw,ImageFont
z=Image.new("RGB",(1200,820),'#182530')
for j,(n,t) in enumerate(zip(['raw','prior','new'],['Juego actual','Propuesta anterior','Ajuste de trapecios'])):
 ImageDraw.Draw(z).text((j*400+200,30),t,fill='white',anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',24))
 for i,(p,f,x,y) in enumerate([('a',0,160,148),('a',14,160,148),('c',14,135,275)]):
  im=Image.open(f'audit/M{n}{p}{f:03}.png')
  z.paste(im.crop((x,y,x+400,y+250)),(j*400,60+254*i))
z.save('Trapecios.png')
