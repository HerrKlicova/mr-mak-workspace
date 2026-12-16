import bmesh
base=loc(*cfg['digits']['Thumb']['base'])
spread=Q((0,0,1),rad(41))@Q((0,1,0),rad(-20))
thumb_ids=[o.vertex_groups[n].index for n in chains[4]]
palm_id=o.vertex_groups['Hand_R'].index
bm=bmesh.new();bm.from_mesh(o.data);layer=bm.verts.layers.deform.active
tag=bm.verts.layers.float.new('rings');bm.verts.ensure_lookup_table()
prior=[bm.verts[i] for i in [131,132,133,156,134,141,142,149,140,139,138,155]]
bmesh.ops.delete(bm,geom=[bm.verts[v] for v in groups[4]],context='VERTS')
bm.verts.index_update();initial=list(bm.verts)
assert all(any(v in ed.verts and ed.is_boundary for ed in prior[j-1].link_edges) for j,v in enumerate(prior))
rings=[];edge0=prior
def blend(v,t,baseweight):
 v[layer].clear()
 w1=S((t-31)/24);w2=S((t-64)/20)
 for idx,w in zip([palm_id]+thumb_ids,[1-baseweight,baseweight*(1-w1),baseweight*w1*(1-w2),baseweight*w2]):
  if w>1e-6:v[layer][idx]=w
def section(t,depth,width,ofs,j):
 a=math.pi*(j-.65)/6;side=cos(a);h=sin(a)
 flat=side**.79 if side>0 else side
 return base+spread@V((-t,-depth*flat+ofs,-width*h))*.001
for j,v in enumerate(prior):
 v.co=v.co.lerp(section(16,16,16,1,j),.16)
 blend(v,15,.12)
# Cross-sections in millimetres. Broad thenar transition, knuckle, crease, pad and nail bed.
for t,depth,width,ofs in [(22,17,17,3),(29,15.4,15,2.4),(36,13.3,13.5,1.3),(41,12.8,13,.4),(44,12.45,12.65,.3),(47,11.6,12,.5),(52,10.8,11.8,.9),(58,10.3,11.2,1.1),(64,9.95,10.9,.85),(69,10.4,11.2,.35),(72,10.75,11.4,.15),(74,10.5,11.2,.2),(76,9.85,10.9,.4),(79,9.5,10.45,.65),(82,9.75,10.35,1.25),(87,9.95,10.3,1.9),(91,9.2,9.7,2.1),(94,7.8,8.4,2.1),(96,5.75,6.6,1.85),(97.6,3,3.8,1.5)]:
 ring=[]
 for j in range(12):
  v=bm.verts.new(section(t,depth,width,ofs,j))
  blend(v,t,S((t-4)/32));ring.append(v)
 for j in range(12):
  bm.faces.new([prior[j-1],prior[j],ring[j],ring[j-1]])
 rings.append(ring);prior=ring
bm.faces.new(prior)
for _ in range(6):
 bmesh.ops.smooth_vert(bm,verts=edge0+rings[0]+rings[1],factor=.57,use_axis_x=True,use_axis_y=True,use_axis_z=True)
for j in range(12):
 u=math.pi*(j-.65)/6
 web=max(0,-math.cos(u)*.72-math.sin(u)*.69)**2
 for k,ring in enumerate([edge0,rings[0],rings[1],rings[2]]):
  v=ring[j];v.co+=V((-.009,.004,-.001))*web*[.2,.65,.8,.42][k]
  blend(v,[15,22,29,36][k],[.11,.34,.69,.97][k]*(1-.55*web))
bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
for j in range(12):
 u=math.pi*(j-.65)/6
 web=max(0,-math.cos(u)*.6-math.sin(u)*.8)**2
 for k,ring in enumerate(rings[:6]):
  v=ring[j]
  influence=web*[.48,.76,.53,.27,.11,.025][k]
  v.co=v.co.lerp(loc(877,-30,-7),influence)
  blend(v,[22,29,36,41,44,47][k],[.35,.67,.91,.98,1,1][k]*(1-.90*influence))
for _ in range(3):
 bmesh.ops.smooth_vert(bm,verts=edge0+rings[0]+rings[1]+rings[2]+rings[3],factor=.45,use_axis_x=True,use_axis_y=True,use_axis_z=True)
# Move the palm side of the web together with the thumb root.
bm.verts.index_update();bm.verts.ensure_lookup_table()
for id,x,y,z in [(95,868,-39,-9),(86,853,-42,2),(88,854,-34,-16),(97,856,-35,-6),(96,865,-33,-3),(91,874,-33,-2),(92,866,-32,7),(93,867,-24,-10),(99,855,-25,-14),(89,845,-30,-16),(76,879,-32,-1),(79,878,-24,-7),(75,885,-32,-1)]:
 v=initial[id]
 v.co=loc(x,y,z);blend(v,16,0)
for k in range(4):
 for j in [7,8,9]:
  v=rings[k][j]
  v.co=v.co.lerp(loc(869-2*k,-39-1.6*k,-11-4*k),(.54 if j==8 else .22)*(1-.18*k))
for _ in range(4):
 bmesh.ops.smooth_vert(bm,verts=[r[j] for r in rings[:4] for j in range(6,11)]+[initial[xx] for xx in (95,86,88,97)],factor=.57,use_axis_x=True,use_axis_y=True,use_axis_z=True)
for ii,arr in enumerate(rings):
 for jj,v in enumerate(arr):v[tag]=ii*12+jj+1
bm.to_mesh(o.data);bm.free();o.data.update()

