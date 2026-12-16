from video import *
img=Image.new('RGB',(960,960))
for i,(v,f) in enumerate([(1,5),(4,16),(2,5),(0,15)]):
 for j in [0,1]:
  a=pic(('' if j else '../../neutro/frames/')+f'full{v}_{f:03}')
  if v==1:a=a.crop((112,319,752,639))
  elif v==4:a=a.crop((80,240,720,560))
  elif v==2:a=a.crop((200,245,600,445))
  else:a=a.crop((28,330,628,630))
  img.paste(a.resize((480,240)),(480*j,240*i))
img.save('arm.png')
