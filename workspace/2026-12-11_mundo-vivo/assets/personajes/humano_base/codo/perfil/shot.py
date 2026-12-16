from video import *
img=Image.new('RGB',(800,1600))
for i,v in enumerate([6,7,8,1]):
 for j in [0,1]:
  a=pic(('' if j else 'prev' if v>=6 else '../../neutro/frames/')+f'full{v}_016')
  if v==1:a=a.crop((100,150,700,750))
  img.paste(a.resize((400,400)),(400*j,400*i))
img.save('shot.png')
