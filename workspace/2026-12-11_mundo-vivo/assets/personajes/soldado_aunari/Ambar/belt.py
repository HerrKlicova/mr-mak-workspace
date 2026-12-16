# Rebuild a belt-size version from the same material and shape definitions.
from pathlib import Path
src=Path(__file__).parent
D=src/'Belt';D.mkdir(exist_ok=True)
m=(src/'materials.py').read_text('utf8')
m=m[:m.index('for index,(z,r,w,ma)')]+m[m.index('for ob in root.children:'):]
(D/'materials.py').write_text(m.replace('size=1024','size=512').replace('uvwrap(neck,16)','uvwrap(neck,12)'),encoding='utf8')
s=(src/'build.py').read_text('utf8')
s=s.replace('N=24','N=12').replace('bronze,16','bronze,12').replace('major_segments=20,minor_segments=8','major_segments=12,minor_segments=5')
s=s.replace('range(12):\n a=i*pi/6','range(8):\n a=i*pi/4')
s=s.replace('s.render.resolution_x=768;s.render.resolution_y=960','s.render.resolution_x=96;s.render.resolution_y=120')
s=s.replace("s.render.filepath='//final/f'","s.render.filepath='//check/f'")
(D/'build.py').write_text(s,encoding='utf8')
exec(compile(s,'build.py','exec'),{'__file__':str(D/'build.py')})
