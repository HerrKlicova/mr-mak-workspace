from pathlib import Path
import subprocess as sp,csv
def run(*a):sp.run(['ffmpeg','-loglevel','error','-y',*a],check=True)
rows=list(csv.DictReader(open('frames/motion.csv')))
baseline=0
prefix='V3-V4'
timeline=[]
chapters=[]
def chapter(j,frames,title,detail,rate=1):
 a=len(timeline)
 for i in frames:
  for _ in range(rate):timeline.append((j,80 if j==1 and i==0 else i,rate))
 chapters.append((a,len(timeline),title,detail))
chapter(7,range(120),'Flexion / extension','Steady forearm')
chapter(8,range(120),'Side to side','Palm down')
chapter(9,range(120),'Palm rotation','Forearm twist')
chapter(10,range(120),'Circles','Both directions')
chapter(6,range(120),'Full reach','Shoulder and elbow')
chapter(1,range(80),'Field work','Two-handed grip')
chapter(2,list(range(26))*3,'Hammering','Grip adjustment')
chapter(4,range(120),'Shoulder close-up','Load transfer')
chapter(5,range(120),'Elbow extension','Soft stop')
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
put(0,len(timeline),28,32,'V3    PREVIOUS','CFCCC5')
put(0,len(timeline),668,32,'V4    REVISED',gold)
for start,end,title,detail in chapters:
 put(start,end,28,735,title,'EDEFF3',25)
 put(start,end,668,735,detail,'CFCCC5',23)
for t,(j,f,rate) in enumerate(timeline):
 row=next(x for x in rows if int(x['clip'])==j and int(x['frame'])==f)
 if j==9:
  import math
  put(t,t+1,614,735,'Roll   %.0f%s'%(75-75*math.cos(math.pi*f/60),chr(176)),gold,22,6)
  put(t,t+1,1252,735,'Roll   %.0f%s'%(75-75*math.cos(math.pi*f/60),chr(176)),gold,22,6)
  continue
 if j==5:
  for x in (614,1252):put(t,t+1,x,735,'Elbow   %.0f%s'%(float(row['final_deg']),chr(176)),gold,22,6)
  continue
 for x,pitch,side in [(614,'beforePitch','beforeSide'),(1252,'afterPitch','afterSide')]:
  put(t,t+1,x,735,'Flex   %.0f%s     Side   %.0f%s'%(abs(float(row[pitch])),chr(176),abs(float(row[side])),chr(176)),gold,22,6)
Path('title.ass').write_text(sub,encoding='utf-8-sig')
cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-vcodec','png','-i','-','-filter_complex',"[0:v]select='not(mod(n,2))',setpts=N/30/TB[a];[0:v]select='mod(n,2)',setpts=N/30/TB[b];[a][b]hstack,pad=1280:768:0:64:color=0x171C23,drawbox=x=639:y=0:w=2:h=768:c=0x353942:t=fill,ass=title.ass,fps=30,format=yuv420p",'-c:v','libx264','-crf','15','-preset','veryfast','-movflags','+faststart',prefix+'-FullArm.mp4']
with sp.Popen(cmd,stdin=sp.PIPE) as proc:
 for j,f,r in timeline:
  for i in [baseline,1]:proc.stdin.write(Path(f'frames/{j}_{f:03d}_{i}.png').read_bytes())
if proc.returncode:raise ValueError(proc.returncode)
run('-ss','1.0','-i',prefix+'-FullArm.mp4','-frames:v','1',prefix+'-Compare.png')

