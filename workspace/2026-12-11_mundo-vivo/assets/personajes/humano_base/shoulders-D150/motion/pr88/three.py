from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1440x540','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','Trapecios.mp4'],stdin=sp.PIPE)
font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',26)
for id,j,x,y,w in [('M','a',135,83,450),('M','c',90,156,558),('H','a',107,116,513),('H','c',205,142,510)]:
 block=[]
 for f in range(30 if id=='M' else 26):
  z=Image.new('RGB',(1440,540),'#182530')
  for i,(tag,title) in enumerate(zip(['raw','prior','new'],['Juego actual','Propuesta anterior','Ajuste de trapecios'])):
   ImageDraw.Draw(z).text((240+i*480,30),title,font=font,anchor='mm',fill='white')
   im=Image.open(f'audit/{id}{tag}{j}{f:03}.png').convert('RGB')
   z.paste(im.crop((x,y,x+w,y+w)).resize((480,480)),(480*i,60))
  block.append(z.tobytes())
 for t in range(3):
  for b in block:p.stdin.write(b)
p.stdin.close()
assert not p.wait()
