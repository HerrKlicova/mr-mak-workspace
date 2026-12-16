import subprocess as sp
from PIL import Image,ImageDraw
for f in ['arco','ballesta','escudo','vitorear','esperaformacion','huir']:
 data=sp.check_output(['ffmpeg','-loglevel','error','-i','D:/MV-Hald-5s/'+f+'.mp4','-vf','fps=30,scale=200:200','-pix_fmt','rgb24','-f','rawvideo','-'])
 a=Image.new('RGB',(1000,600));g=ImageDraw.Draw(a)
 for j,i in enumerate(range(0,150,10)):
  x=j%5*200;y=j//5*200
  a.paste(Image.frombytes('RGB',(200,200),data[i*120000:(i+1)*120000]),(x,y))
  g.text((x+3,y+3),str(i))
  for k in range(20,200,20):
   for t in range(20,200,20):g.point((x+k,y+t),'white')
 a.save(f+'.jpg',quality=95)
