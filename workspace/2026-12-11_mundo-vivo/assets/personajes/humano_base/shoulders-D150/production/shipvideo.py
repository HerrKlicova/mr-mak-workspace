from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',25)
small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',22)
def encode(file,blocks):
 p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1200x864','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',file+'.mp4'],stdin=sp.PIPE)
 for title,sub,l,r,count,loops,delay in blocks:
  frames=[]
  for i in range(count):
   out=Image.new('RGB',(1200,864),'#182530')
   d=ImageDraw.Draw(out)
   d.text((25,31),title,font=font,anchor='lm',fill='#f8fbff')
   d.text((1174,31),sub,font=small,anchor='rm',fill='#b9d8db')
   for j,(k,x,y,w) in enumerate([l,r]):
    im=Image.open(f'verify/{k if k.startswith('S') or len(k)>2 else k[0]+'new'+k[1]}{i:03}.png').convert('RGB').crop((x,y,x+w,y+w*4//3))
    if w!=600:im=im.resize((600,800),Image.Resampling.LANCZOS)
    out.paste(im,(j*600,64))
   d.line((599,64,599,864),fill='#374955',width=2)
   frames.append(out.tobytes())
  for _ in range(loops):
   for f in frames:
    for _ in range(delay):p.stdin.write(f)
 p.stdin.close()
 assert p.wait()==0
encode('Colonos',[(title,sub,('F'+j,x,y,w),('M'+j,x,y,w),30,3,1) for title,sub,j,x,y,w in [
 ('Andar    /    Frente','Ciclo de marcha   ·   1×','a',60,90,600),
 ('Andar    /    Perfil','Ciclo de marcha   ·   1×','b',60,90,600),
 ('Hombros y brazos    /    Frente','Detalle   ·   1×','a',174,104,375),
 ('Hombros y brazos    /    Tres cuartos trasero','Detalle   ·   1×','c',78,100,600)]])
encode('Martillo',[
 ('Martilleo    /    Frente oblicuo y perfil','Velocidad normal   ·   1×',('Ha',90,90,600),('Hb',120,100,600),26,5,1),
 ('Martilleo    /    Perfil y vista trasera oblicua','Cámara lenta   ·   0,5×',('Hb',223,151,489),('Hc',228,146,492),26,3,2)])

encode('Hald',[
 ('Hald    /    Marcha','Manga y brazal   ·   1×',('S0a',60,68,600),('S0b',60,92,600),40,2,1),
 ('Hald    /    Carrera','Flexión del codo   ·   1×',('S1a',60,68,600),('S1b',60,92,600),23,4,1),
 ('Hald    /    Guardia','Manga y brazal   ·   1×',('S2a',60,68,600),('S2b',60,92,600),96,1,1)])
encode('Cuello',[
 ('Unión del cuello    /    Marcha','Detalle   ·   1×',('Mneck',60,70,600),('Fneck',60,70,600),30,4,1),
 ('Unión del cuello    /    Martilleo','Detalle   ·   0,5×',('Hneck',60,70,600),('Hnewc',120,84,600),26,2,2)])
