from pathlib import Path
import re,uuid,shutil,sys
r=Path(__file__).parent
dest=Path(sys.argv[1])/'Assets/unity-ready/soldado_hald/Animaciones'
src=(dest/'A_Humano_GuardiaAdelante.fbx.meta').read_text()
for k,n in re.findall(r'CLIP (A_Humano_\w+) (\d+)',(r/'build.log').read_text()):
 f=r/'output'/(k+'.fbx')
 m=src.replace('560bad70f4dc2a04ab514f3f17b34949',uuid.uuid5(uuid.NAMESPACE_URL,'mundo-vivo/hald/'+k).hex).replace('A_Humano_GuardiaAdelante',k).replace('lastFrame: 45','lastFrame: '+str(int(n)+1))
 if not k.endswith(('Mantener','Suelo')):m=m.replace('loopTime: 1','loopTime: 0')
 (dest/(f.name+'.meta')).write_text(m)
 shutil.copyfile(f,dest/f.name)
