from pathlib import Path
src=Path(__file__).parent.parent/'sexta'/'build.py'
exec(src.read_text().split('# Support rings')[0])
import bmesh
bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table()
bmesh.ops.delete(bm,geom=[bm.verts[v] for v in groups[4]],context='VERTS')
for edge in bm.edges:
 if edge.is_boundary and edge.verts[0].co.x<-.825:print('EDGE',edge.verts[0].index,edge.verts[1].index)
