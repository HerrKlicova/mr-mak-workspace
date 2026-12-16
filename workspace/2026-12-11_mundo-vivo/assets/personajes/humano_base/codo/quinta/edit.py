from pathlib import Path
import subprocess as sp,csv
def run(*a):sp.run(['ffmpeg','-loglevel','error','-y',*a],check=True)
rows=list(csv.DictReader(open('frames/motion.csv')))
baseline=0
prefix='V4-V5'
timeline=[]
chapters=[]
def chapter(j,frames,title,detail,rate=1):
 a=len(timeline)
 for i in frames:
  for _ in range(rate):timeline.append((j,i,rate))
 chapters.append((a,len(timeline),title,detail))
import sys
seam=len(sys.argv)>1
def seq(view,n,title,detail,rate):
 chapter(view,list(range(26))*n,title,detail,rate)
if seam:
 prefix='V5-Joins'
 seq(4,2,'Wrist tracking','Same V5 motion',3)
 seq(5,2,'Shoulders and chest','Same V5 motion',3)
 seq(6,3,'Full body','Same V5 motion',1)
else:
 seq(0,4,'Hammering','Fixed grip',1)
 seq(2,2,'Profile','Shoulder and elbow',3)
 seq(1,2,'Oblique view','Wrist path',3)
 seq(3,2,'Inside grip','Hand and thumb',2)
 seq(0,3,'Full speed','Full speed',1)
sub="""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 768
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Segoe UI,28,&H00EDEFF3,&H00000000,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,4,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def ts(f):
 c=round(f*100/30);return '0:00:%02d.%02d'%(c//100,c%100)
def put(a,b,x,y,t,color='EDEFF3',size=26,align=4):
 global sub
 sub+='Dialogue: 0,%s,%s,Main,,0,0,0,,{\\pos(%d,%d)\\an%d\\fs%d\\c&H%s&}%s\n'%(ts(a),ts(b),x,y,align,size,color,t)
gold='81BDEF'
put(0,len(timeline),28,32,'V5    ORIGINAL JOINS' if seam else 'V4    PREVIOUS','CFCCC5')
put(0,len(timeline),668,32,'V5    SOFTENED JOINS' if seam else 'V5    REVISED',gold)
for start,end,title,detail in chapters:
 put(start,end,28,735,title,'EDEFF3',25)
 put(start,end,668,735,detail,'CFCCC5',23)
for t,(j,f,rate) in enumerate(timeline):
 row=rows[f]
 for x,key in [(614,'beforeSide'),(1252,'afterSide')]:
  txt=('1x' if rate==1 else '1/'+str(rate)+' speed')
  if not seam:txt+='     Side  %.0f%s'%(abs(float(row[key])),chr(176))
  put(t,t+1,x,735,txt,gold,22,6)
 if f==5 and not seam:put(t,t+1,640,32,'CONTACT',gold,21,5)
Path('title.ass').write_text(sub,encoding='utf-8-sig')
cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-vcodec','png','-i','-','-filter_complex',"[0:v]select='not(mod(n,2))',setpts=N/30/TB[a];[0:v]select='mod(n,2)',setpts=N/30/TB[b];[a][b]hstack,pad=1280:768:0:64:color=0x171C23,drawbox=x=639:y=0:w=2:h=768:c=0x353942:t=fill,ass=title.ass,fps=30,format=yuv420p",'-c:v','libx264','-crf','15','-preset','veryfast','-movflags','+faststart',prefix+'-FullArm.mp4']
with sp.Popen(cmd,stdin=sp.PIPE) as proc:
 for j,f,r in timeline:
  for i in [baseline,1]:proc.stdin.write(Path(f'frames/{j}_{f:03d}_{i}.png').read_bytes())
if proc.returncode:raise ValueError(proc.returncode)
run('-ss','0.17','-i',prefix+'-FullArm.mp4','-frames:v','1',prefix+'-Compare.png')

