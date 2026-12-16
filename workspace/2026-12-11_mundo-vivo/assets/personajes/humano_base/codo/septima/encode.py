from pathlib import Path
import subprocess as sp
font="fontfile='C\\:/Windows/Fonts/segoeuib.ttf'"
f="[0:v][1:v]hstack,pad=1280:720:0:72:color=0x141C25,drawbox=x=639:y=0:w=2:h=720:c=0x495766:t=fill"
def label(s,x,color,enable="1"):
 global f
 f+=",drawtext="+font+":text='"+s+"':fontsize=24:x="+str(x)+":y=19:fontcolor="+color+":enable='"+enable+"'"
label('XR Tools   /   Right hand',25,'0xF5F2ED')
label('Thumb',666,'0xffbc69')
label('Finger bones',792,'0x84d8ff')
for start,end,name in [(0,11,'Default'),(12,69,'Grip'),(70,102,'Release'),(103,237,'Grip Shaft')]:label(name,1070,'0xF5F2ED',f'between(n,{start},{end})')
args=['ffmpeg','-loglevel','error','-y']
for v in ['skin','bones']:
 args+=['-framerate','24','-i','frames/'+v+'_%04d.png']
sp.run(args+['-filter_complex',f,'-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast','-crf','15','-movflags','+faststart','Hand-Reference.mp4'],check=True)
