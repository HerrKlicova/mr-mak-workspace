import subprocess as sp
from pathlib import Path
assert all(len(list(Path('frames').glob(f'v{v}_*.png')))==394 for v in [6,8])
args=['ffmpeg','-loglevel','error','-y']
end=['-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast','-crf','15','-movflags','+faststart']
def seq(v):return ['-framerate','30','-i',f'frames/v{v}_%04d.png']
font="fontfile='C\\:/Windows/Fonts/segoeuib.ttf'"
f="[0:v][1:v]hstack,pad=1600:800:0:80:color=0x141C25,drawbox=x=799:y=0:w=2:h=800:c=0x495766:t=fill"
def label(s,x,y,color,enable="1"):
 global f
 f+=",drawtext="+font+":text='"+s+"':fontsize=28:x="+str(x)+":y="+str(y)+":fontcolor="+color+":enable='"+enable+"'"
label('V6    /    Original trial     ·     35.5 mm',35,24,'0xCBD3DD')
label('V8    /    XR hand     ·     46 mm',835,24,'0xffbc69')
label('MUNDO VIVO     /     D-084',35,748,'0x9FB5CB')
for start,endf,name in [(0,15,'Relaxed'),(16,78,'Fist'),(79,112,'Release'),(113,149,'Approach'),(150,273,'Hammer grip'),(274,393,'360°   /   Grip inspection')]:label(name,835,748,'0xF5F2ED',f'between(n,{start},{endf})')
sp.run(args+seq(6)+seq(8)+['-filter_complex',f]+end+['V6-V8.mp4'],check=True)
sp.run(args+seq(8)+end+['Hand-V8.mp4'],check=True)
