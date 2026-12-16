"""M6 Hald · Blender 5.2 --background --python kit.py -- <Unity project>. Dimensions in metres."""
import bpy,sys,math,json,random
import numpy as np
from pathlib import Path
from mathutils import Vector as V,Matrix as M
from math import sin,cos,tan,pi,radians
base=Path(__file__).parent
out=Path(sys.argv[sys.argv.index('--')+1])/'Assets/unity-ready/arquitectura_hald'
out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
random.seed(613)
rng=np.random.default_rng(413)
# One atlas, 16 swatches with directional grain. Island margins are repeated per face.
palette=['503729','785236','996d45','382920','706c68','93897e','564f49','bba998','424856','505868','303742','262324','c7ae83','a98552','cf9945','772f24']
N=1024;k=N//4
tex=bpy.data.images.new('Hald_Atlas',width=N,height=N,alpha=False)
pix=np.ones((N,N,4),dtype='float32')
y,x=np.mgrid[:k,:k]/k
for i,h in enumerate(palette):
 c=np.array([int(h[n:n+2],16)/255 for n in (0,2,4)])
 f=rng.normal(0,.034,(k,k))
 for freq,amp in [(4,.067),(13,.038),(39,.023)]:
  import math
  a=rng.normal(0,amp,(freq+1,freq+1));u=x*freq;v=y*freq;ii=u.astype(int);jj=v.astype(int);s=u-ii;t=v-jj
  f+=((1-s)*a[jj,ii]+s*a[jj,ii+1])*(1-t)+((1-s)*a[jj+1,ii]+s*a[jj+1,ii+1])*t
 if i<4 or i==13:
  q=x+.015*np.sin(9*y+3*x)+.04*np.exp(-((y-.4)**2+(x-.6)**2)*38)
  f+=.073*np.sin(160*q)+.044*np.sin(740*q)-.17*(np.sin(74*q)>.965)
  for a in range(13):
   f-=.19*(abs(q-rng.random())<.003)*(abs(y-rng.random())<.14)
 elif 4<=i<=10:
  f+=.043*np.sin(26*y+np.sin(12*x))-.12*(np.sin(x*57+y*8+np.sin(7*y))>.998)
 ax=i%4*k;ay=i//4*k
 pix[ay:ay+k,ax:ax+k,:3]=np.clip(c*(1+f[:,:,None]),0,1)
tex.pixels.foreach_set(pix.ravel());tex.filepath_raw=str(out/'T_Hald_Atlas.png');tex.file_format='PNG';tex.save();tex.pack()
mat=bpy.data.materials.new('Hald_Atlas');mat.use_nodes=True
nt=mat.node_tree;im=nt.nodes.new('ShaderNodeTexImage');im.image=tex;nt.links.new(im.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
catalog=[];models=[]
def start(piece,material):
 global name,vs,fs,ms,cs
 name='ARQ_Hald_'+piece+'_'+material;vs=[];fs=[];ms=[];cs=[]
def poly(points,faces,color):
 n=len(vs);vs.extend(points)
 for face in faces:fs.append([n+i for i in face]);ms.append(color)
def prism(bottom,top,c):
 n=len(bottom);poly(bottom+top,[list(reversed(range(n))),list(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c)
def box(a,b,c,rot=None):
 mid=(V(a)+V(b))/2
 def pt(x,y,z):
  p=V((x,y,z));return mid+rot@(p-mid) if rot else p
 def ring(h):return [pt(x,y,h) for x,y in [(a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1])]]
 prism(ring(a[2]),ring(b[2]),c)
def beam(a,b,r,c,round=0,tip=1):
 a,b=V(a),V(b);u=(b-a).normalized();q=u.orthogonal().normalized();v=u.cross(q)
 if not round:
  q=V((0,1,0)) if abs(u.y)<.001 else V((1,0,0)) if abs(u.x)<.001 else q
  v=u.cross(q);ring=[(q*i+v*j)*r for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 else:ring=[(q*cos(i*2*pi/round)+v*sin(i*2*pi/round))*r for i in range(round)]
 prism([a+p for p in ring],[b+p*tip for p in ring],c)
def col(a,b,tilt=0):
 cs.append(dict(center=[(a[i]+b[i])/2 for i in (0,2,1)],size=[b[i]-a[i] for i in (0,2,1)],tilt=tilt))
def stone():return random.choice([4,4,4,5,5,6,7])
def masonry(a,b,n,scale=.48):
 x,y,z=a;X,Y,Z=b
 if X-x<.02 or Z-z<.02:return
 for row in range(n):
  lo=z+(Z-z)*row/n;hi=lo+(Z-z)/n
  count=max(1,math.ceil((X-x)/scale));w=(X-x)/count
  borders=[x]+[x+w*(j-(.48 if row%2 else 0)) for j in range(1,count+row%2)]+[X]
  for l,r in zip(borders,borders[1:]):
   box((l if l==x else l+.002,y if row==0 else y+random.uniform(0,.014),lo if row==0 else lo+.002),(r if r==X else r-.002,Y,hi if row==n-1 else hi-.002),stone())
def stud(x,y,z):beam((x,y,z),(x,y-.012,z),.015,14,8,.75)
def board(x,X,z,Z,y,n,c=1):
 for j in range(n):
  w=(X-x)/n;box((x+w*j+.002,y,z),(x+w*(j+1)-.002,y+.055,Z),random.choice([0,c,c,2]))
def panel(x,X,z,Z,y=-.106):
 board(x,X,z,Z,y,max(3,round((X-x)*7)))
 for h in (z+.14,Z-.14):
  box((x,y-.022,h-.04),(X,y,h+.04),11)
  for p in (x+.052,X-.052):stud(p,y-.023,h)
def finish():
 mesh=bpy.data.meshes.new(name);mesh.from_pydata([(-p[0],-p[1],p[2]) for p in vs],[],fs)
 mesh.update();mesh.materials.append(mat)
 uv=mesh.uv_layers.new(name='Atlas')
 for face,c in zip(mesh.polygons,ms):
  ids=list(face.loop_indices);p=[mesh.vertices[mesh.loops[l].vertex_index].co for l in ids]
  axis=max((q-p[i-1] for i,q in enumerate(p)),key=lambda a:a.length).normalized()
  across=face.normal.cross(axis);coords=[(a.dot(across),a.dot(axis)) for a in p]
  lo=[min(a[i] for a in coords) for i in (0,1)];hi=[max(a[i] for a in coords) for i in (0,1)]
  for l,t in zip(ids,coords):uv.data[l].uv=[(offset+.047+.906*(t[i]-lo[i])/max(.000001,hi[i]-lo[i]))/4 for i,offset in enumerate((c%4,c//4))]
 obj=bpy.data.objects.new(name,mesh);sc.collection.objects.link(obj)
 bpy.ops.object.select_all(action='DESELECT');obj.select_set(True);bpy.context.view_layer.objects.active=obj
 mod=obj.modifiers.new('Hand cut bevels','BEVEL');mod.width=.009;mod.segments=1;mod.use_clamp_overlap=True;mod.harden_normals=True
 bpy.ops.object.modifier_apply(modifier=mod.name)
 import bmesh
 bm=bmesh.new();bm.from_mesh(mesh)
 bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00004)
 bmesh.ops.triangulate(bm,faces=list(bm.faces))
 bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_area()<1.e-9],context='FACES')
 bm.to_mesh(mesh);bm.free();mesh.update()
 mesh.calc_loop_triangles()
 assert cs and all(min(a['size'])>0 for a in cs),name
 bpy.ops.export_scene.fbx(filepath=str(out/(name+'.fbx')),use_selection=True,object_types={'MESH'},axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,path_mode='STRIP')
 bpy.ops.export_scene.gltf(filepath=str(base/(name+'.glb')),use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=85)
 catalog.append(dict(name=name,tris=len(mesh.loop_triangles),boxes=cs,span=[round(obj.dimensions[i],4) for i in (0,2,1)]))
 models.append(obj);obj.location=(-(len(models)%7)*5,(len(models)//7)*6,0)
def wall(style,kind,broken):
 start(kind+('Danada' if broken else ''),style)
 H=1.5 if kind=='MediaPared' else 3
 win=kind=='ParedVentana';door=kind=='ParedPuerta';sill=1.02 if win else 0
 top=2.19 if door else 2.03
 def fill(x,X,z,Z):
  if Z-z<.04:return
  col((x,-.15,z),(X,.15,Z))
  if style=='Piedra':
   masonry((x,-.139 if win or door or broken else -.15,z),(X,.15,Z),max(1,round((Z-z)/.286)))
  else:
   box((x,-.084,z),(X,.084,Z),12 if style=='Entramado' else 13)
   if style=='Barro':
    for k in range(round((Z-z)*11)):
     h=z+.035+k*.09
     if h+.026<Z:box((x,-.093,h),(X,-.084,h+.026),random.choice([12,13]))
   elif X-x>.27 and Z-z>.75:
    beam((x+.08,-.107,z+.075),(X-.08,-.107,Z-.075),.042,0)
 if broken:
  for i,t in enumerate([.91,.73,.47,.29,.45,.65,.79,.87]):
   if door and i in range(2,6):continue
   fill(i*.25,(i+1)*.25,0,min(H*t,sill if win and i in range(2,6) else H))
  for x,h in [(.09,.92*H),(1.91,.89*H)]:
   beam((x,0,0),(x,0,h),.086,3)
   beam((x,0,h),(x+.04,0,min(H,h+.09)),.069,1,5,.05)
  for j in range(9):
   x=random.uniform(.07,1.93)
   if not door or x<.45 or x>1.55:box((x-.064,-.15,.01),(x+.064,-.08,.115),6 if style=='Piedra' else 3,M.Rotation(random.uniform(-.24,.24),3,'Y'))
 else:
  if win or door:
   fill(0,.48,0,H);fill(1.52,2,0,H);fill(.48,1.52,top,H)
   if win:fill(.48,1.52,0,sill)
   for x in [.425,1.455]:box((x,-.144,sill),(x+.12,.14,top),0)
   box((.36,-.15,top),(1.64,.14,top+.14),0)
   if win:
    box((.36,-.15,sill-.08),(1.64,.14,sill),1)
    for x in [.55,1.005]:panel(x,x+.445,sill,top)
   else:
    # Keep the aperture clear for navigation and an interactive leaf.
    for x in [.424,1.516]:
     for z in [.26,1.94]:
      box((x-.058,-.15,z-.049),(x+.058,-.131,z+.049),11)
      stud(x,-.138,z)
  else:fill(0,2,0,H)
  if style!='Piedra':
   for x in [0,1.86]:
    box((x,-.15,0),(x+.14,.15,H),0)
    for h in [.18,H-.17]:stud(x+.07,-.136,h)
   for h in [0,H-.13]:box((.14,-.143,h),(1.86,.143,h+.13),0)
   if style=='Barro':
    for i in range(43):
     x=.145+i*.0396;box((x,-.15,H-random.uniform(.17,.248)),(x+.035,-.143,H),13 if i%3 else 12)
 finish()
for style in ['Barro','Entramado','Piedra']:
 for kind in ['Pared','ParedVentana','ParedPuerta','MediaPared']:
  for broken in (False,True):wall(style,kind,broken)
for inside in [False,True]:
 start('EsquinaInterior' if inside else 'EsquinaExterior','Entramado')
 for a,b in [((-.15,-.15,0),(.15,.15,3)),((.15,-.15,0),(.48,.15,3)),((-.15,.15,0),(.15,.48,3))]:
  box(a,b,0 if a[0]==a[1] else 12);col(a,b)
 for z in [0,.28,.56]:
  box((-.155,-.155,z),(.49,.155,z+.269),stone());box((-.155,.155,z),(.155,.49,z+.269),stone())
 for h in [.84,2.83]:
  box((-.16,-.16,h),(.49,.16,h+.159),1);box((-.16,.16,h),(.16,.49,h+.159),1)
 x=.183 if inside else -.179
 beam((x,x,.86),(x,x,2.87),.049,3)
 finish()
start('Pilar','Madera')
box((-.132,-.132,0),(.132,.132,3),0)
for i in range(3):box((-.184,-.184,i*.184),(.184,.184,i*.184+.18),stone())
for h in [.55,2.69,2.91]:
 box((-.15,-.15,h),(.15,.15,h+.09),11)
 for x in [-.09,.09]:stud(x,-.15,h+.045)
col((-.15,-.15,0),(.15,.15,3));finish()
for frame in (False,True):
 start('Forjado' if frame else 'Suelo','Madera')
 for j in range(10):
  box((0,j*.2+.002,-.081),(2,j*.2+.198,0),random.choice([0,1,1,2]))
 if frame:
  for x in [0,.618,1.236,1.85]:box((x,0,-.249),(x+.15,2,-.081),0)
 col((0,0,-.249 if frame else -.081),(2,2,0));finish()
start('Escalera','Madera')
for i in range(16):
 z=(i+1)*3/16;box((.05,i*.25,z-.083),(1.95,(i+1)*.25,z),1)
for x in [.092,1.908]:beam((x,.055,.101),(x,3.94,2.921),.09,0)
col((0,-.5,1.39),(2,4.5,1.51),-math.degrees(math.atan(.75)));finish()
slope=tan(radians(55))
def roof(a,b,c,d,material):
 v=[V(p) for p in (a,b,c,d)]
 prism([p-V((0,0,.058)) for p in v],v,material)
def tiles(typ):
 # Rectangular run with diagonal clipping along the hip or valley.
 for j in range(10):
  y=j*.2;Y=y+.2
  for i in range(8):
   x=i*.25;X=x+.25
   pts=[(x,y),(X,y),(X,Y),(x,Y)]
   def test(p):return (p[0]-p[1])*(1 if typ==1 else -1)
   if typ:
    pp=[]
    for a,b in zip(pts[-1:]+pts[:-1],pts):
     u,v=test(a),test(b)
     if u*v<0:pp.append(tuple(a[l]+(b[l]-a[l])*u/(u-v) for l in (0,1)))
     if v>=0:pp.append(b)
    pts=pp
   if len(pts)<3:continue
   def layer(swap):
    vv=[V((b,a,b*slope)) if swap else V((a,b,b*slope)) for a,b in pts]
    if swap:vv.reverse()
    prism([p-V((0,0,.086)) for p in vv], [p+V((0,0,.018*(1-(p[2]/slope-y)*5))) for p in vv], random.choice([8,8,9,10]))
   layer(False)
   if typ:layer(True)
for typ,piece in [(0,'Faldon'),(1,'TejadoExterior'),(-1,'TejadoInterior')]:
 start(piece,'Pizarra');tiles(typ)
 if typ:
  beam((.034,.034,.036),(1.968,1.968,1.968*slope+.036),.063,0 if typ>0 else 10,8)
  for i in range(4):
   for j in range(4):
    z=(min(i,j) if typ==1 else max(i,j))*.5*slope
    col((i*.5,j*.5,z-.065),((i+1)*.5,(j+1)*.5,z+.5*slope))
 else:
  for x in [.073,1,1.927]:beam((x,.062,-.069),(x,1.95,1.95*slope-.118),.069,0)
  col((0,1-1/cos(radians(55)),slope-.16),(2,1+1/cos(radians(55)),slope),-55)
 finish()
start('Cumbrera','Pizarra')
for j in range(8):beam((j*.25,0,.01),((j+1)*.25,0,.01),.132,8 if j%2 else 9,8,.93)
col((0,-.117,-.1),(2,.117,.13));finish()
start('Hastial','Entramado')
prism([(0,.09,0),(2,.09,0),(1,.09,slope)],[(0,-.09,0),(2,-.09,0),(1,-.09,slope)],12)
for x in [.066,1.934,1]:beam((x,-.105,.056),(1,-.105,slope-.058),.047,0)
box((0,-.15,0),(2,.15,.117),0)
for x,w in [(0,.25),(.25,.5),(.75,.5),(1.25,.5),(1.75,.25)]:col((x,-.15,0),(x+w,.15,slope*min(x+w,2-x)))
finish()
start('Alero','Madera')
box((0,-.25,-.16),(2,.12,0),0)
for x in [.17,.72,1.28,1.83]:
 box((x-.063,-.29,-.29),(x+.063,.095,-.16),1)
 beam((x,-.135,0),(x,-.135,.19),.021,11,8)
beam((.045,-.135,.173),(1.955,-.135,.173),.024,11,8)
col((0,-.28,-.27),(2,.12,.19));finish()
start('Chimenea','Piedra')
masonry((-.321,-.321,0),(.321,.321,1.58),8,.36)
box((-.37,-.37,1.58),(.37,.37,1.71),6);beam((0,0,1.71),(0,0,2.114),.183,11,10)
beam((0,0,2.114),(0,0,2.29),.286,8,10,.06)
col((-.324,-.324,0),(.324,.324,2.26));finish()
for kind in ['Empalizada','EsquinaEmpalizada','PuertaEmpalizada','EmpalizadaDanada']:
 start(kind,'Madera')
 edge=kind.startswith('Esquina');gate=kind.startswith('Puerta');broken=kind.endswith('Danada')
 for j in range(10):
  if gate and 1<=j<=8:continue
  x=.1+j*.2 if not edge else (.2*j if j<5 else 0);y=0 if not edge or j<5 else .2*(j-4)
  h=3.12 if gate else (1.15+.32*abs(j-5) if broken else 2.67)+random.uniform(-.135,.115)
  beam((x,y,0),(x,y,h),.107,random.choice([0,1,3]),9)
  beam((x,y,h),(x,y,h+.287),.108,2,9,.036)
  for t in [.59,h-.41]:beam((x,y,t),(x,y,t+.084),.112,11,9)
  col((x-.098,y-.098,0),(x+.098,y+.098,h+.22))
 if gate:
  box((0,-.134,2.85),(2,.134,3.1),0);col((0,-.134,2.85),(2,.134,3.1))
  for x in [.18,1.82]:beam((x,0,2.38),(1,0,3.45),.073,1)
  for j in range(7):
   for s in [-1,1]:box((1+s*.13*j-.071,-.31,3.45-.16*j),(1+s*.13*j+.071,.31,3.56-.16*j),8)
 finish()
for kind in ['Muro','EsquinaMuro','Adarve','MuroDanado','Torre','PuertaMuralla']:
 start(kind,'Piedra')
 if kind=='Torre':
  for j in range(24):
   n=17
   for i in range(n):
    if j in range(12,16) and i%4==0:continue
    a=(i+(j%2)*.5)*2*pi/n
    box((1.595,-.367,j*.25),(1.963,.367,j*.25+.249),stone())
    rot=M.Rotation(a,3,'Z')
    vs[-8:]=[rot@V(v) for v in vs[-8:]]
  beam((0,0,0),(0,0,6),1.635,6,24)
  for z in [.02,4.72,5.86]:beam((0,0,z),(0,0,z+.155),2,5,24)
  for i in range(12):
   x,y=1.69*cos(i*pi/6),1.69*sin(i*pi/6);beam((x,y,6),(x,y,6.94),.081,0,8)
  for i in range(9):beam((0,0,6.94+i*.246),(0,0,7.19+i*.246),2.02-i*.22,8+i%2,24,.87)
  beam((0,0,9),(0,0,9.54),.12,14,8,.039)
  col((-1.7,-1.7,0),(1.7,1.7,9.36))
 elif kind=='PuertaMuralla':
  for x in [0,3]:
   masonry((x,-.75,0),(x+1,.75,5.65),19)
   col((x,-.75,0),(x+1,.75,5.65))
   for y in [-.76,.39]:box((x-.03,y,5.65),(x+1.03,y+.37,6),4)
   box((x+.153,-.81,2.6),(x+.847,-.758,5.02),10)
   for s in [-1,1]:
    beam((x+.5,-.83,3.17),(x+.5+s*.22,-.83,4.43),.034,14)
  masonry((1,-.59,3),(3,.59,4.71),6)
  col((1,-.59,3),(3,.59,4.71))
  for j in range(9):
   a=pi*(j+.5)/9;mid=V((2+cos(a)*1.13,-.65,2.39+sin(a)*1.13))
   box(mid-V((.198,.115,.172)),mid+V((.198,.115,.172)),5,M.Rotation(-a,3,'Y'))
  for j in range(8):beam((1.1+.256*j,-.37,2.75),(1.1+.256*j,-.37,3.32),.036,11,6)
 elif kind=='Adarve':
  box((0,-.4,-.14),(2,1.6,0),4);col((0,-.4,-.14),(2,1.6,0))
  masonry((0,-.4,0),(2,-.09,.57),2);col((0,-.4,0),(2,-.09,.57))
  for x in [.02,1.02]:masonry((x,-.4,.57),(x+.543,-.09,1.13),2,.56)
 elif kind=='EsquinaMuro':
  masonry((-.4,-.4,0),(.4,.4,3.94),14);col((-.4,-.4,0),(.4,.4,3.94))
 else:
  for i,h in enumerate(([2.89,2.41,1.62,1.19,.84,1.24,2.14,2.7] if kind.endswith('Danado') else [3])):
   x=i*.25;X=x+.25 if kind.endswith('Danado') else 2
   masonry((x,-.4,0),(X,.4,h),round(h/.28));col((x,-.4,0),(X,.4,h))
 finish()
start('Cimientos','Piedra')
for y in [0,1.7]:masonry((0,y,0),(2,y+.3,.36),2)
for x in [0,1.7]:masonry((x,.3,0),(x+.3,1.7,.36),2)
box((.3,.3,0),(1.7,1.7,.26),6);col((0,0,0),(2,2,.36));finish()
start('Andamio','Madera')
for x in [.078,1.922]:
 for y in [.08,1.18]:
  beam((x,y,0),(x,y,3),.065,1,8)
  for z in [.32,1.76,2.66]:beam((x,y,z),(x,y,z+.095),.072,13,9)
  col((x-.06,y-.06,0),(x+.06,y+.06,3))
 beam((x,0,1.76),(x,1.24,1.76),.053,0)
for j in range(6):box((0,j*.205,1.81),(2,j*.205+.195,1.9),j%3)
for y in [.094,1.18]:
 beam((.064,y,.18),(1.925,y,1.77),.047,0)
 beam((0,y,2.68),(2,y,2.68),.044,0)
col((0,0,1.81),(2,1.23,1.9));finish()
assert len(catalog)==len(set(i['name'] for i in catalog))==49
(out/'Kit.json').write_text(json.dumps({'items':catalog},indent=1),encoding='utf8')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(base/'Hald.blend'))
print('KIT',len(catalog),sum(i['tris'] for i in catalog))
