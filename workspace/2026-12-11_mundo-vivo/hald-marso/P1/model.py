import bpy,os
from pathlib import Path
src=Path(os.environ['LOOK'])/'Prueba'/'Acabado'
dst=Path(os.environ['REVIEW'])/'P1';dst.mkdir(exist_ok=True)
parts=[o for o in bpy.context.scene.objects if o.name.startswith('SK_Hald_')]
assert len(parts)==9
for ob in parts:
 k=ob.name.split('_')[2]
 m=bpy.data.materials.new('P1 2K | '+k);m.use_nodes=True
 ob.data.materials.clear();ob.data.materials.append(m)
 uv=ob.data.uv_layers
 if 'OriginalUV' in uv:
  uv.active=uv['OriginalUV'];uv.active.active_render=True
  uv.remove(uv['MarsoUV'])
 t=m.node_tree;p=t.nodes.get('Principled BSDF');p.location=(100,150)
 t.nodes.get('Material Output').location=(440,150)
 def link(a,i,b,j):t.links.new(a.outputs[i],b.inputs[j])
 def node(tag,x,y):
  n=t.nodes.new(tag);n.location=(x,y);return n
 def tex(role,y):
  n=node('ShaderNodeTexImage',-800,y)
  im=n.image=bpy.data.images.load(str(src/(k+role+'.png')))
  im.colorspace_settings.name='sRGB' if role=='Color' else 'Non-Color'
  if role=='Metal':im.alpha_mode='CHANNEL_PACKED'
  assert list(im.size)==[2048,2048]
  im.pack();im.filepath_raw='//Acabado/'+k+role+'.png'
  im.packed_files[0].filepath=im.filepath_raw
  return n
 link(tex('Color',420),0,p,'Base Color')
 ns=node('ShaderNodeNormalMap',-315,-420)
 link(tex('Normal',-380),0,ns,'Color');link(ns,0,p,'Normal')
 metal=tex('Metal',30);split=node('ShaderNodeSeparateColor',-335,125)
 link(metal,0,split,0);link(split,0,p,'Metallic')
 inv=node('ShaderNodeMath',-340,-95);inv.operation='SUBTRACT';inv.inputs[0].default_value=1
 link(metal,1,inv,1);link(inv,0,p,'Roughness')
bpy.data.orphans_purge(do_recursive=True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(dst/'Hald_P1_2K.blend'))
