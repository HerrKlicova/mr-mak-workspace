from pathlib import Path
import subprocess as sp
def encode(name,inputs,*filters):
 sp.run(['ffmpeg','-loglevel','error','-y',*inputs,*filters,'-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',name+'.mp4'],check=True)
def source(name,fps=30):
 return ['-framerate',str(fps),'-start_number','1','-i','frames/'+name+'_%04d.png']
def motion(fps):
 return source('clean',fps)+source('final',fps)
intro="[0:v]trim=end_frame=121,setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=121,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0"
encode('Right-Hand-V6',motion(30),'-filter_complex',intro+',fps=30')
encode('Thumb-Grip',source('ref',20))
font="fontfile='C\\:/Windows/Fonts/segoeuib.ttf'"
f="[0:v][1:v]hstack,scale=1536:540,pad=1536:608:0:68:color=0x141C25,drawbox=x=767:y=0:w=2:h=608:c=0x515966:t=fill,drawtext="+font+":text='01   Initial thumb':fontsize=27:x=28:y=17:fontcolor=0xd6dce3,drawtext="+font+":text='02   Revised thumb':fontsize=27:x=795:y=17:fontcolor=0xecc28b,select='between(n,0,96)+between(n,157,221)',setpts=N/20/TB,fps=20"
encode('Thumb-Comparison',source('hand',20)+motion(20),'-filter_complex',intro.replace('1:v','2:v').replace('0:v','1:v')+'[new];'+f.replace('[1:v]','[new]'))

