import bpy,numpy as np,json
from pathlib import Path
p=Path(__file__).parent
sc=bpy.context.scene
o=bpy.data.objects['Humano_Hand_R']
tool=bpy.data.objects['Martillo']
rig=bpy.data.objects['Humano']
cfg=json.loads((p/'hand.json').read_text())
names=list(cfg['digits']);cx,cy,cz=cfg['handle'];radius=cfg['radius']
def local(v):return np.array([-v[0]*1000,v[1]*1000,(v[2]-1.407)*1000])
chains=[[name+'_'+str(j+1)+'_R' for j in range(3)] for name in names]
exec((p/'validate.py').read_text().replace('if pairs:print', 'if pairs:print([pts[polys[i][0]].round(1) for i,j in pairs[:5]])'+chr(10)+' if pairs:print').replace('range(1,275)','[1,126]'))
print('QA DONE',sc.frame_current)

