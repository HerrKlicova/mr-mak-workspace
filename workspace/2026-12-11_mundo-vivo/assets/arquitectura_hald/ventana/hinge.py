# Pin axis in wall space. Front plane of the outer knuckles stays at 150 mm.
axis=.139
def hinge(b,side,uv,metal):
 global wood
 old=set(b.faces)
 metal=(0,0)
 wood=metal
 for sign in ([side] if side else [-1,1]):
  for level in (.348,.694):
   z=fit(level,.131,.851,1.021,2.029)
   def block(x,X,y,Y,h,H):
    a,c=sorted([sign*x,sign*X])
    before=set(b.verts)
    addbox(b,(a,y,z+h),(c,Y,z+H),uv)
    for f in {f for v in set(b.verts)-before for f in v.link_faces}:
     spans=[(a,c),(y,Y),(z+h,z+H)]
     axes=[i for i in range(3) if len({l.vert.co[i] for l in f.loops})>1]
     for l in f.loops:
      l[uv].uv=coords(*[fit(l.vert.co[i],*spans[i],0,1) for i in axes])
   def sleeve(low,high,outer,inner):
    rings=[]
    for radius,height in [(inner,low),(outer-.001,low),(outer,low+.001),(outer,high-.001),(outer-.001,high),(inner,high)]:
     rings.append([b.verts.new((sign*.455+radius*cos(i*pi/6),axis+radius*sin(i*pi/6),z+height)) for i in range(12)])
    for k,(a,c) in enumerate(zip(rings,rings[1:]+rings[:1])):
     for i in range(12):
      f=b.faces.new([a[i-1],a[i],c[i],c[i-1]])
      t=[0,.03,.065,.935,.97,1,.04]
      for l,u,v in zip(f.loops,[0,1,1,0],[k,k,k+1,k+1]):
       l[uv].uv=coords(((i-1)%12+u)/12,t[v])
   if side:
    sleeve(-.041,.041,.0108,.0056)
    block(.413,.448,.121,.133,-.036,.036)
    block(.436,.448,.130,.141,-.036,.036)
   else:
    sleeve(-.075,.075,.005,.0004)
    for lo,hi in [(-.069,-.042),(.042,.069)]:
     sleeve(lo,hi,.011,.0048)
     block(.462,.483,.121,.141,lo+.002,hi-.002)
    block(.469,.509,.071,.124,-.068,.068)
    for dz in [-.029,.029]:
     cap=bmesh.ops.create_icosphere(b,subdivisions=1,radius=.008)['verts']
     for v in cap:
      for l in v.link_loops:l[uv].uv=coords(.5+v.co.x*52,.5+v.co.z*52)
      v.co.y*=.72
      v.co+=V((sign*.490,.124,z+dz))

 for f in set(b.faces)-old:f.material_index=1
