# Hammer-scale iron. One shared, edge-worn swatch for hardware only.
import numpy as np
rng=np.random.default_rng(7513)
W,H=256,512
yy,xx=np.mgrid[0:H,0:W]
def noise(k):
 a=rng.standard_normal((H//k+2,W//k+2))
 i,j=yy//k,xx//k
 v,u=(yy%k)/k,(xx%k)/k
 return (a[i,j]*(1-u)+a[i,j+1]*u)*(1-v)+(a[i+1,j]*(1-u)+a[i+1,j+1]*u)*v
scale=noise(16)*.6+noise(8)*.5+noise(4)*.3+noise(2)*.17
oxide=np.clip((noise(32)*.65+scale*.65-.48)*1.3,0,1)
d=np.minimum.reduce([xx-9,yy-9,W-10-xx,H-10-yy])
edge=np.exp(-np.maximum(d,0)/(3+np.clip(scale*2,-2,5)))
wear=edge*np.clip(.7+noise(8)*.6+noise(2)*.2,0,1)
grain=noise(1)
value=94+10*noise(64)+12*scale+4*grain+wear*90-22*oxide
for i in range(92):
 x,y=rng.integers(0,W),rng.integers(0,H)
 r=rng.uniform(.7,3.8)
 mask=(xx-x)**2+(yy-y)**2
 value[mask<r*r]-=rng.uniform(14,46)
 value[(mask>r*r)&(mask<(r+1)**2)&(yy<y)]+=24
for i in range(56):
 x,y=rng.integers(0,W),rng.integers(0,H)
 a=rng.uniform(-1,1);length=rng.uniform(3,24)
 value[(np.abs(yy-y-a*(xx-x))<.7)&(abs(xx-x)<length)]+=rng.uniform(12,56)
rgba=np.ones((H,W,4),dtype=np.float32)
rgba[:,:,:3]=np.clip((value[:,:,None]+[4,1,-2]+oxide[:,:,None]*[34,12,-2]+wear[:,:,None]*[18,12,5])/255,0,1)
tile=bpy.data.images.new('T_Hald_Forged',width=W,height=H,alpha=False)
tile.pixels.foreach_set(rgba.ravel());tile.filepath_raw=str(root/'T_Hald_Forged.png');tile.file_format='PNG';tile.save();tile.pack()
iron=bpy.data.materials.new('M_Hald_Forged');iron.use_nodes=True
nt=iron.node_tree;tex=nt.nodes.new('ShaderNodeTexImage');tex.image=tile
bs=nt.nodes.get('Principled BSDF');nt.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
bs.inputs['Metallic'].default_value=.38;bs.inputs['Roughness'].default_value=.56
def coords(u,v):
 return (.04+.92*u,.02+.96*v)

