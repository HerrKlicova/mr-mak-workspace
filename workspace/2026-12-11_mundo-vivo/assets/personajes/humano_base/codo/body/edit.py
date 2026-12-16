from video import *
import sys
def upper(mode,name,views):
 proc=writer(name)
 for start,end,a,b in views:
  for f in range(start,end):
   draw(proc,f'anat{mode}0_{f:03d}',f'anat{mode}1_{f:03d}',a,b,2,name if f==24 else None)
 close(proc)
if 'head' in sys.argv:
 upper(0,'Neck',[(0,95,'01    /    Head turn','Neck and shoulders    ·    Profile'),(95,143,'02    /    Looking down and up','Neck and shoulders    ·    Profile'),(143,180,'03    /    Side tilt','Neck and shoulders    ·    Profile')])
if 'torso' in sys.argv:
 upper(2,'Torso',[(0,89,'04    /    Trunk rotation','Spine    ·    Rear three-quarter'),(89,124,'05    /    Forward bend','Spine    ·    Rear three-quarter'),(124,156,'06    /    Side bend','Spine    ·    Rear three-quarter')])
if 'walk' in sys.argv:
 proc=writer('Walk')
 for cycle in range(5):
  n=36 if cycle<3 else 72
  for i in range(n):
   f=round(i*100/n)%100
   draw(proc,f'anat10_{f:03d}',f'anat11_{f:03d}','07    /    Walking','Hip and knee    ·    '+('Side' if n==36 else 'Half speed'),1,'Walk' if cycle==0 and i==5 else None)
 close(proc)
 proc=writer('Feet')
 for j in range(3):
  for f in range(100):
   img=Image.new('RGB',(1600,900),'#141b25')
   img.paste(pic(f'anat11_{f:03d}'),(0,76));img.paste(pic(f'anat12_{f:03d}'),(800,76))
   d=ImageDraw.Draw(img)
   for x,title,col in [(28,'08    /    Weight transfer','#f3eddc'),(828,'Ankle and toes    ·    10 cm intervals','#f6b971')]:
    d.text((x,18),title,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',28),fill=col)
   d.line((800,0,800,875),fill='#49556a',width=2)
   scale=800/1.11;y=76+400+round(.345*scale)
   d.line((801,y+1,1599,y+1),fill='#deb17c',width=2)
   for k in range(-10,50):
    x=round(1200+scale*(k*.1-1.18*(j+f/100)))
    if 804<x<1596:d.line((x,y+1,x,y+(23 if k%5==0 else 12)),fill='#deb17c',width=2)
   if j==0 and f==53:img.resize((960,540),Image.Resampling.LANCZOS).save('Feet.png')
   proc.stdin.write(img.tobytes())
 close(proc)
if 'all' in sys.argv:
 Path('playlist.txt').write_text(''.join(f"file '{name}.mp4'\n" for name in ['Neck','Torso','Walk','Feet']))
 sp.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','playlist.txt','-c','copy','-movflags','+faststart','Body.mp4'],check=True)
