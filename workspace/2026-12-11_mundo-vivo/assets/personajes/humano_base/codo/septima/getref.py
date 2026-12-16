from pathlib import Path
import urllib.request as u,json,re
p=Path('reference');p.mkdir(exist_ok=True)
repo='GodotVR/godot-xr-tools'
sha='6c6189bdfcdf855052ef1aeb9f3e0ec4c7a7eb60'
base='https://raw.githubusercontent.com/'+repo+'/'+sha+'/'
for f in ['addons/godot-xr-tools/hands/blend/animations/animations_hand_r.blend','addons/godot-xr-tools/hands/blend/hand_r.blend','LICENSE','README.md']:
 try:
  data=u.urlopen(base+f,timeout=12).read()
  (p/Path(f).name).write_bytes(data)
  print(f,len(data),data[:12])
 except Exception as e:print(e)
r=json.load(u.urlopen('https://api.github.com/repos/'+repo+'/git/trees/'+sha+'?recursive=1'))
print([i['path'] for i in r['tree'] if ('license' in i['path'].lower() or 'credit' in i['path'].lower())][:12])
for repo in ['SanjoSolutions/hand-posing','Ozbrett/handhold']:
 lines=u.urlopen('https://raw.githubusercontent.com/'+repo+'/main/README.md').read().decode().splitlines()
 print(repo,[x[:140] for x in lines if re.search('thumb|Blender [45]|limitation|finger bones',x,re.I)][:4])
