from pathlib import Path
src=Path('../integrado/sequence.py').read_text()
exec(src.split(' tri=')[0]+"""
 arm=bpy.data.objects['Humano']
 def joint(name):
  a=arm.matrix_world@arm.pose.bones[name].head
  return np.array([-a.x-.824,a.z-1.407,-a.y])
 m=joint('Thumb_Proximal_R')
 ip=joint('Thumb_Distal_R')
 groups={g.index for g in ob.vertex_groups if 'Thumb' in g.name}
 layer=bm.verts.layers.deform.active
 weights=np.array([sum(w for k,w in x[layer].items() if k in groups) for x in bm.verts])
 raw=np.fromfile(p/'frames'/(side+'xr.bin'),dtype='<f4',offset=4,count=v.size).reshape(-1,3)
 assert np.max(abs(raw-v))<.000001
 if f in (1,70,190):print(f,m,ip,groups,weights.max(),np.sum(weights>.1))

 # Extend the thenar pad toward the moving MCP. Protect the inner surface.
 def smooth(t):
  t=np.clip(t,0,1)
  return t*t*(3-2*t)
 d=ip-m;d/=np.linalg.norm(d)
 n=np.array([0.,-.64,.77]);n-=d*(d@n);n/=np.linalg.norm(n)
 mid=m*.58+np.array([.026,-.012,.019])*.42
 def bell(anchor,width):
  return np.exp(-np.sum(((v-anchor)/width)**2,axis=1))
 shell=smooth(((v-m)@n+.004)/.016)
 knuckle=bell(m+n*.012,.017)*shell*smooth(weights/.68)
 pad=bell(mid+np.array([-.002,-.009,.008]),[.024,.019,.019])*smooth((.002-v[:,1])/.017)*smooth((v[:,2]+.002)/.018)
 delta=(.0052*knuckle[:,None]*n+.0037*pad[:,None]*np.array([-.12,-.91,.4]))*smooth((v[:,0:1]-.023)/.015)
 import shutil
 dest=p/'frames'/(side+'shape.bin')
 shutil.copyfile(p/'frames'/(side+'xr.bin'),dest)
 with open(dest,'r+b') as out:
  out.seek(4);out.write((raw+delta).astype('<f4').tobytes())
 if f==190:print('peak',np.max(np.linalg.norm(delta,axis=1)),n)
 bm.free()
""")
for k in [1,*range(2,191,2)]:export('Humano_XR_Right',k,'left' if k==1 else 'right'+str(k))

