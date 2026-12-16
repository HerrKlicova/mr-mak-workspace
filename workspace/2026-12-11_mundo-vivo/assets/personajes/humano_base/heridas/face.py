import bpy,pathlib,json
D=pathlib.Path(__file__).parent
for tag in ['Humano','Humana']:
 bpy.ops.wm.open_mainfile(filepath=str(D.parent/(tag+'_Modular.blend')))
 o=bpy.data.objects[tag+'_Head'];m=o.data
 print(tag,o.matrix_world,[i.filepath for i in bpy.data.images][:6])
 m.calc_loop_triangles()
 data=[[(list(m.vertices[m.loops[k].vertex_index].co),list(m.uv_layers.active.data[k].uv)) for k in t.loops] for t in m.loop_triangles if t.center.z>1.57 and t.center.y<0]
 (D/(tag+'.json')).write_text(json.dumps(data))
