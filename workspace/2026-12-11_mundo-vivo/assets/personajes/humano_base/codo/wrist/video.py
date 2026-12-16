import subprocess as sp
from pathlib import Path
import numpy as np
from functools import lru_cache
from PIL import Image,ImageFont,ImageDraw
from io import BytesIO
def writer(name,width=1600,height=900):
 return sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{width}x{height}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],stdin=sp.PIPE)
@lru_cache(maxsize=40)
def pic(f):
 return Image.open('frames/'+f+'.png').convert('RGB').resize((800,800),Image.Resampling.LANCZOS)
def draw(proc,l,r,a,b,reps=1,poster=None):
 img=Image.new('RGB',(1600,900),'#141b25')
 img.paste(pic(l),(0,76));img.paste(pic(r),(800,76));d=ImageDraw.Draw(img)
 for x,title,col in [(28,a,'#f3eddc'),(828,b,'#f6b971')]:d.text((x,18),title,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',28),fill=col)
 d.line((800,0,800,875),fill='#49556a',width=2)
 if poster:img.resize((960,540),Image.Resampling.LANCZOS).save(poster+'.png')
 proc.stdin.write(img.tobytes()*reps)
def close(proc):
 proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':
 proc=writer('Integrated')
 for i in range(1,95):
  draw(proc,f'intro0_{i:03d}',f'intro2_{i:03d}','01   /   Both arms','Right hand    ·    35.5 mm',2)
 draw(proc,'full0_005','full2_005','01   /   Both arms','Right hand    ·    35.5 mm',20,'Grip')
 for v,reps,loops,title in [(1,1,3,'Shoulder, elbow and wrist'),(3,2,2,'Front view    ·    Half speed'),(4,2,2,'Elbow fold    ·    Half speed')]:
  for n in range(26*loops):
   j=(n+5)%26
   draw(proc,f'full0_{j:03d}',f'full{v}_{j:03d}','02   /   Hammer cycle    ·    Unity',title,reps,'Integrated' if v==1 and n==15 else None)
 close(proc)
