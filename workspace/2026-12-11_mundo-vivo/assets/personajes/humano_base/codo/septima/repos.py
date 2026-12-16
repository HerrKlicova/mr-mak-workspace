import urllib.request as u,json
for repo in ['SanjoSolutions/hand-posing','Ozbrett/handhold','GodotVR/godot-xr-tools']:
 r=json.load(u.urlopen('https://api.github.com/repos/'+repo+'/git/trees/HEAD?recursive=1',timeout=10));print(repo,r['sha'])
 for i in [i for i in r['tree'] if ('hand' in i['path'].lower() or repo[:5]!='Godot') and i['path'].lower().endswith(('.blend','.glb','.fbx','license','readme.md','grip.tres','fist.tres'))][:13]:print(i['path'],i.get('size'))
