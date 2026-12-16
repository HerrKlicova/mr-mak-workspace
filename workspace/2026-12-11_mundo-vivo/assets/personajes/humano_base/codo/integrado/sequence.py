import bpy,bmesh,numpy as np
from pathlib import Path
from mathutils import Vector
p=Path(__file__).parent
sc=bpy.context.scene
def export(name,f,side):
 sc.frame_set(f);ob=bpy.data.objects[name];ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
 bm=bmesh.new();bm.from_mesh(ev.data)
 if side.startswith(('right','left')):
  bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=(-.845,0,0),plane_no=(1,0,0),clear_outer=True,dist=.00001)
  bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if v.co.x>-.846],dist=.0003)
 bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.verts.index_update()
 v=np.array([ev.matrix_world@x.co for x in bm.verts]);v=np.stack([-v[:,0]-.824,v[:,2]-1.407,-v[:,1]],axis=1)
 tri=np.array([[x.index for x in reversed(t.verts)] for t in bm.faces])
 mat=np.array([t.material_index for t in bm.faces])
 ring=[x.index for x in bm.verts if x.is_boundary and v[x.index,0]<.0211] if side.startswith(('right','left')) else []
 print('XR',side,len(v),len(ring),v.min(0),v.max(0),np.unique(mat))
 uv=np.zeros((len(v),2))
 if side.startswith('tool'):
  for loop in ev.data.loops:uv[loop.vertex_index]=ev.data.uv_layers.active.data[loop.index].uv
 with open(p/"frames"/(side+"xr.bin"),"wb") as file:
  for a in [v.astype("<f4"),tri.astype("<i4"),mat.astype("<i4"),np.array(ring,"<i4"),uv.astype("<f4")]:
   file.write(np.int32(len(a)).tobytes());file.write(a.tobytes())
export('Humano_XR_Right',190,'right')
export('Humano_XR_Right',1,'left')
for k in range(2,191,2):
 export('Humano_XR_Right',k,'right'+str(k))
 export('Martillo',k,'tool'+str(k))


