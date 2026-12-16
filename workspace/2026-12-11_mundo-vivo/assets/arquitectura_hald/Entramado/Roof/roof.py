"""Blender 5.2 --factory-startup -b -P roof.py -- UNITY"""
from pathlib import Path
src=(Path(__file__).parent.parent.parent/'kit.py').read_text().split('def wall(')[0]
src=src[:src.index('# One atlas')]+"""tex=bpy.data.images.load(str(out/'T_Hald_Atlas.png'));tex.pack()
"""+src[src.index("mat=bpy.data.materials.new"):]
exec(src.replace('mod.width=.009','mod.width=.004'))
kit=json.loads((out/'Kit.json').read_text())
s=tan(radians(52))
start('Faldon','Tablilla')
def shake(x,X,y,Y,h,H,c):
 v=[V((a,b,b*s+z)) for a,b,z in [(x,y,h),(X,y,h),(X,Y,H),(x,Y,H)]]
 prism([p-V((0,0,.052)) for p in v],v,c)
shake(0,2,0,2,-.045,-.045,3)
for j in range(16):
 y=j/8
 edges=[0]+[(i+.5*(j%2))/9*2 for i in range(1-j%2,9)]+[2]
 for l,r in zip(edges,edges[1:]):
  lip=random.uniform(.024,.043)
  shake(l+.0025,r-.0025,y+random.uniform(0,.007),y+.125,lip,-.019,random.choice([0,1,1,1,1,2]))
for x in [.048,1,1.952]:beam((x,.035,-.076),(x,1.965,1.93*s-.076),.047,0)
box((0,0,-.139),(2,.06,.02),0)
col((0,1-1/cos(radians(52)),s-.16),(2,1+1/cos(radians(52)),s),-52)
finish()
start('Cumbrera','Tablilla')
for side in [-1,1]:
 beam((0,side*.098,.018),(2,side*.098,.018),.115,0,8)
beam((0,0,.104),(2,0,.104),.11,1,8)
for x in (.12,1.05,1.88):
 for side in (-1,1):
  beam((x,side*.21,.062),(x,0,.204),.032,11)
  beam((x,side*.151,.124),(x,side*.172,.15),.015,14,8)
col((0,-.22,-.1),(2,.22,.21));finish()
start('Hastial','Entramado')
prism([(0,.09,0),(2,.09,0),(1,.09,s)],[(0,-.09,0),(2,-.09,0),(1,-.09,s)],12)
for side in (-1,1):
 y=side*.105
 for x in [.058,1.942,1]:beam((x,y,.046),(1,y,s-.055),.038,0)
 for x in (.45,1.55):beam((x,y,.07),(x,y,.51),.025,0)
 beam((.405,y,.468),(1.595,y,.468),.03,0)
 for x in (.615,1.385):beam((x,y,.485),(1,y,.904),.026,1)
 for x in (.45,1,1.55):beam((x,y,.47),(x,side*.15,.47),.014,14,8)
box((0,-.15,0),(2,.15,.082),0)
cs=next(el['boxes'] for el in kit['items'] if el['name']==name)
finish()
start('Cuernos','Madera')
for i in [-1,1]:
 y=i*.04
 def p(t):return (i*(t-.5)*1.17,y,t*.98)
 beam(p(0),p(.83),.065,0);beam(p(.83),p(1),.072,1,8,.35)
 for j in (.14,.74,.8):beam(p(j),p(j+.023),.088,11,8)
# Ridge saddle and king post inside the existing normalized bounds.
box((-.095,-.113,-.035),(.095,.113,.588),0)
box((-.231,-.124,.126),(.231,.124,.222),1)
for z in (.154,.387,.536):
 box((-.109,-.132,z-.026),(.109,.132,z+.026),11)
for side in (-1,1):
 beam((0,side*.116,.49),(0,side*.157,.49),.053,14,8)
 for x in (-.166,.166):beam((x,side*.12,.174),(x,side*.149,.174),.026,11,8)
col((-.61,-.1,-.035),(.61,.1,1));finish()
start('Lena','Madera')
for x in [-.78,.78]:
 box((x-.052,-.47,0),(x+.052,.47,.105),0)
 for y in (-.43,.43):box((x-.044,y-.04,0),(x+.044,y+.04,.7),1)
for j in range(5):
 for i in range(6-j//2):
  y=(i-(5-j//2)*.5)*.148;z=.17+j*.139
  x=random.uniform(.81,.9)
  beam((-x,y,z),(x,y,z),.08,random.choice([0,1,3]),9)
  for side in [-1,1]:beam((x*side,y,z),((x+.009)*side,y,z),.065,2,9)
col((-.88,-.47,0),(.88,.47,.83));finish()
start('Farol','Hierro')
box((-.102,-.102,.062),(.102,.102,.31),14)
for x in [-.11,.11]:
 for y in [-.11,.11]:box((x-.012,y-.012,.04),(x+.012,y+.012,.326),11)
for z in [.036,.16,.306]:box((-.129,-.129,z),(.129,.129,z+.022),11)
beam((0,0,.324),(0,0,.419),.19,11,8,.24)
beam((0,0,.41),(0,0,.46),.033,14,8)
col((-.134,-.134,.034),(.134,.134,.46));finish()
for entry in catalog:
 i=next((i for i,it in enumerate(kit['items']) if it['name']==entry['name']),len(kit['items']))
 kit['items'][i:i+1]=[entry]
 print(entry['name'],entry['tris'])
assert len(kit['items'])==54
(out/'Kit.json').write_text(json.dumps(kit,indent=1),encoding='utf8')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(base/'Roof.blend'))
