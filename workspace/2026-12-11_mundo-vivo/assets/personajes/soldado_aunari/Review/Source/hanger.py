import bpy as b, math, mathutils as m, os
from mathutils.bvhtree import BVHTree
def fit_belt(belt,chest):
 t=BVHTree.FromObject(chest,b.context.evaluated_depsgraph_get())
 for v in belt.data.vertices:
  p=v.co
  a=math.atan2(p.x,-p.y)
  radius=math.hypot(p.x,p.y+.006)
  # Preserve relief of the buckle, rivets and raised edges.
  source=1/math.hypot(math.sin(a)/.218,math.cos(a)/.192)
  skin=[]
  for offset in [-.05,0,.05]:
   dr=m.Vector((math.sin(a+offset),-math.cos(a+offset),0))
   z=min(1.11,max(1.045,p.z))
   for height in [1.044,1.05,1.075,1.092,1.112]:
    q=t.ray_cast(dr*.4+m.Vector((0,0,height)),-dr,.35)[0]
    if q is not None:skin.append(q.dot(dr))
  dst=max(skin)+.010+max(-.003,radius-source)-.009*max(0,min(1,(p.z-1.047)/.05))*abs(math.sin(a*.5))**2
  p.x=math.sin(a)*dst;p.y=-math.cos(a)*dst
 belt.data.update()
def mount():
 import numpy as np
 N=512
 y,x=np.mgrid[:N,:N];x=x/N;y=y/N
 rng=np.random.default_rng(103)
 def noise(n,m):
  a=rng.standard_normal((n+1,m+1));u=x*m;v=y*n
  i=u.astype(int);j=v.astype(int);u-=i;v-=j
  return ((1-u)*a[j,i]+u*a[j,i+1])*(1-v)+v*((1-u)*a[j+1,i]+u*a[j+1,i+1])
 grain=noise(320,210)*.020+noise(60,40)*.014+noise(13,10)*.029
 def gauss(x,r):return np.exp(-(x/r)**2)
 u=(x-.25)/.21;v=(y-.5)/.45
 border=np.maximum(abs(u),abs(v))
 edge=.17*gauss(border-.97,.026)-.12*gauss(border-.89,.025)
 seam=gauss(abs(u)-.766,.022)*(abs(v)<.88)
 stitches=seam*np.clip(9*np.cos(v*math.pi*19)+3,0,1)
 crack=gauss(noise(13,8)+noise(35,21)*.3+noise(105,107)*.1,.048)
 leather=np.array([.395,.218,.126])+((grain+edge-.13*seam+.064*crack+.025*v)[:,:,None])*[1,.76,.56]+stitches[:,:,None]*[.56,.43,.27]
 bronze=np.array([.665,.418,.163])+((grain*1.6+.06*noise(18,30)+.11*np.sin(y*18)+.09*crack+.08*np.cos(x*95))[:,:,None])*[1,.82,.41]
 rgb=np.where((x<.5)[:,:,None],leather,bronze)
 pixels=np.ones((N,N,4),np.float32);pixels[:,:,:3]=np.clip(rgb,0,1)
 im=b.data.images.new('T_Aunari_Presilla',N,N,alpha=False);im.pixels.foreach_set(pixels.ravel())
 im.filepath_raw=os.path.abspath('Game/T_Aunari_Presilla.png');im.file_format='PNG';im.save()
 mat=b.data.materials.new('Presilla');mat.use_nodes=True
 tree=mat.node_tree;tex=tree.nodes.new('ShaderNodeTexImage');tex.image=im
 bs=tree.nodes.get('Principled BSDF');tree.links.new(tex.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.58
 pieces=[]
 def part(o,leather=False):
  o.data.materials.append(mat)
  b.ops.object.transform_apply(location=True,rotation=True,scale=True)
  layer=o.data.uv_layers.active or o.data.uv_layers.new()
  for l in o.data.loops:
   x,y,z=o.data.vertices[l.vertex_index].co
   layer.data[l.index].uv=(.25+.21*x/.019,.5+.445*(z+.006)/.046) if leather else (.76+6*x+2*y,.51+z*9)
  pieces.append(o)
 # Folded leather keeper with rolled lips at both ends.
 for y,z,w,d,h in [(.042,-.006,.038,.018,.09),(.071,-.006,.036,.009,.085),(.056,.034,.035,.038,.011),(.056,-.046,.035,.038,.011)]:
  b.ops.mesh.primitive_cube_add(size=1,location=(0,y-.010,z));o=b.context.object;o.dimensions=(w,d,h)
  b.ops.object.transform_apply(location=False,rotation=False,scale=True)
  mod=o.modifiers.new('Edges','BEVEL');mod.width=.003;mod.segments=3
  b.ops.object.modifier_apply(modifier=mod.name);part(o,True)
 for z in [.024,-.033]:
  b.ops.mesh.primitive_cylinder_add(vertices=12,radius=.0034,depth=.054,location=(0,.049,z),rotation=(math.pi/2,0,0))
  part(b.context.object)
  b.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.006,location=(0,.023,z))
  o=b.context.object;o.scale.y=.57;part(o)
 # Solid D in a plane perpendicular to the vial eye. Lower straight bar is the pivot.
 path=[(.028,0),(.012,0),(-.003,0)]
 for j in range(1,13):
  a=math.pi*j/12;path.append((-.003-.00891*math.sin(a),.012-.012*math.cos(a)))
 path+=[(.012,.024),(.028,.024)]
 verts=[];faces=[]
 for i,(y,z) in enumerate(path):
  a=m.Vector(path[i-1]);c=m.Vector(path[(i+1)%len(path)]);dy,dz=(c-a).normalized()
  for j in range(10):
   t=2*math.pi*j/10;r=.00435
   verts.append((r*math.cos(t),y-r*dz*math.sin(t),z+r*dy*math.sin(t)))
   p=i*10+j;q=i*10+(j+1)%10
   faces.append((p,q,(q+10)%(10*len(path)),(p+10)%(10*len(path))))
 me=b.data.meshes.new('D');me.from_pydata(verts,[],faces);me.update()
 o=b.data.objects.new('D',me);b.context.collection.objects.link(o)
 b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o
 b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT')
 for f in me.polygons:f.use_smooth=True
 part(o)
 b.ops.object.select_all(action='DESELECT')
 for o in pieces:o.select_set(True)
 b.context.view_layer.objects.active=pieces[0];b.ops.object.join()
 o=b.context.object;o.name='SM_Aunari_Presilla'
 b.ops.export_scene.fbx(filepath=os.path.abspath('Game/SM_Aunari_Presilla.fbx'),use_selection=True,add_leaf_bones=False,bake_anim=False,path_mode='STRIP',apply_scale_options='FBX_SCALE_UNITS')
 o.location=(.057,-.210,1.083)
 return o

