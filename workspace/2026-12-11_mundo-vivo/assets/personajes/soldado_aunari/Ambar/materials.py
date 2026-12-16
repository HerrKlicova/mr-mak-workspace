# Original periodic material maps for the Aunari metalwork and resin.
import numpy as np
rng=np.random.default_rng(154)
size=1024
y,x=np.mgrid[0:size,0:size].astype('f')/size
def noise(n,m):
 a=rng.random((m,n),dtype='f')
 u=x*n;v=y*m;i=u.astype(int);j=v.astype(int);u-=i;v-=j
 u=u*u*(3-2*u);v=v*v*(3-2*v)
 return ((1-u)*a[j,i]+u*a[j,(i+1)%n])*(1-v)+((1-u)*a[(j+1)%m,i]+u*a[(j+1)%m,(i+1)%n])*v
def sat(a):return np.clip(a,0,1)
def blend(a,b,t):return np.asarray(a)*(1-t[...,None])+np.asarray(b)*t[...,None]
def mapfile(name,arr,linear=False):
 im=bpy.data.images.new(name,size,size,alpha=False)
 if linear:im.colorspace_settings.name='Non-Color'
 buf=np.ones((size,size,4),dtype='f');buf[:,:,:3]=sat(arr)
 im.pixels.foreach_set(buf.ravel());im.update()
 im.filepath_raw=str(D/(name+'.png'));im.file_format='PNG';im.save();im.pack()
 return im
def tex(m,im,socket):
 tree=m.node_tree;nd=tree.nodes.new('ShaderNodeTexImage');nd.image=im
 nd.location=(-650,-280*len([o for o in tree.nodes if o.type=='TEX_IMAGE'])+500)
 p=tree.nodes.get('Principled BSDF')
 if socket=='Normal':
  norm=tree.nodes.new('ShaderNodeNormalMap');norm.location=(-320,-340)
  tree.links.new(nd.outputs[0],norm.inputs['Color']);tree.links.new(norm.outputs[0],p.inputs['Normal'])
 else:tree.links.new(nd.outputs[0],p.inputs[socket])
 return nd
def normal(height,strength):
 a,b=np.gradient(height);n=np.stack([-b*strength,-a*strength,x*0+1],axis=2)
 return .5+.5*n/np.maximum(np.linalg.norm(n,axis=2,keepdims=True),.0001)
def uvwrap(o,n):
 mesh=o.data;uv=mesh.uv_layers.new(name='Surface')
 zs=[v.co.z for v in mesh.vertices];lo=min(zs);hi=max(zs)
 for f in mesh.polygons:
  for idx in f.loop_indices:
   j=mesh.loops[idx].vertex_index
   u=j%n/n
   if f.index%n==n-1 and j%n==0:u=1
   uv.data[idx].uv=(u,.008+.984*(zs[j]-lo)/(hi-lo))
def aged():
 grain=noise(550,340);wear=.42*noise(7,4)+.27*noise(19,10)+.17*noise(60,30)+.14*grain
 patina=sat((wear-.65)*16)*.76
 scratch=sat((noise(13,392)-.84)*9)*sat((noise(27,8)-.4)*3)
 flecks=sat((noise(125,68)-.73)*8)*sat((grain-.5)*4)
 col=blend([.21,.097,.038],[.77,.49,.22],sat(wear*1.52-.21))
 col=blend(col,[.041,.124,.091],patina)
 col=blend(col,[.87,.52,.21],.45*scratch+.24*flecks)
 col*=.89+.21*grain[...,None]
 rough=.25+patina*.44+.19*(1-grain)-.09*scratch
 bump=.3*wear+.035*grain-.045*scratch-.042*flecks
 tex(bronze,mapfile('Bronce_Color',col),'Base Color')
 tex(bronze,mapfile('Bronce_Roughness',rough[...,None],True),'Roughness')
 tex(bronze,mapfile('Bronce_Normal',normal(bump,3.8),True),'Normal')
aged()
uvwrap(neck,16)
ring.data.materials[0]=bronze
# A controlled color gradient simulates absorption through honey-coloured resin.
def resin():
 grain=noise(80,24);w=.7*noise(12,6)+.25*noise(28,16)+.05*grain
 t=sat(1-abs(y-.46)*2.12+.32*(w-.5))
 col=blend([.49,.136,.003],[1,.755,.046],t)
 col=blend(col,[1,.65,.07],.3*sat((w-.56)*6)*t)
 col=blend(col,[1,.49,.004],sat((y-.79)*6))
 col=blend(col,[1,.66,.095],sat((y-.935)*16))
 # Uneven suspended inclusions and tiny refracted glints.
 for _ in range(150):
  u,v=rng.uniform(.02,.98),rng.uniform(.09,.89)
  r=.0025+.018*rng.random()**3
  a=(x-u)*2.65/r;b=(y-v)/r
  h=np.sqrt(a*a+b*b)
  col=blend(col,[.37,.12,.005],.63*sat((1.12-h)*6))
  col=blend(col,[1,.78,.08],.8*sat((.85-h)*8))
  col=blend(col,[1,.94,.54],sat((.42-np.sqrt((a+.25)**2+(b-.4)**2))*6))
 nd=tex(liquid,mapfile('Ambar_Color',col),'Base Color')
 p=liquid.node_tree.nodes.get('Principled BSDF')
 liquid.node_tree.links.new(nd.outputs[0],p.inputs['Emission Color'])
 p.inputs['Emission Strength'].default_value=.58;p.inputs['Metallic'].default_value=.19
 p.inputs['Roughness'].default_value=.27
resin()
uvwrap(body,N)
uvwrap(bottle,N)
# Subtle handblown edge distortion in the clear coat.
tex(glass,mapfile('Cristal_Normal',normal(noise(19,14)+.16*noise(38,40),1.25),True),'Normal')
# Raised collar piping and fine incised bands. Proportions in millimetres.
for index,(z,r,w,ma) in enumerate([(-14.6,5.6,.46,gold),(-19.1,10,.34,bronze),(-21.75,8.05,.29,gold),(-28.45,8.05,.29,gold),(-31,9,.36,bronze),(-33.3,8.02,.37,dark)]):
 bpy.ops.mesh.primitive_torus_add(major_radius=r*.001,minor_radius=w*.001,major_segments=24,minor_segments=6,location=(0,0,z*.001))
 band=bpy.context.object;band.name='Filete_%02d'%index;band.parent=root;band.data.materials.append(ma)
 for f in band.data.polygons:f.use_smooth=True
for i in range(12):
 a=i*pi/6
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.00078,location=(.00835*cos(a),.00835*sin(a),-.025))
 rivet=bpy.context.object;rivet.name='Remache_%02d'%i;rivet.parent=root;rivet.data.materials.append(bronze)
for ob in root.children:
 if not ob.data.uv_layers:
  uv=ob.data.uv_layers.new()
  for f in ob.data.polygons:
   for j,idx in enumerate(f.loop_indices):
    theta=2*pi*j/len(f.loop_indices)
    uv.data[idx].uv=(.5+.45*cos(theta),.5+.45*sin(theta))
