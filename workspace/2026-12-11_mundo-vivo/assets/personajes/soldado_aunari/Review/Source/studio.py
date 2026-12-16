import bpy as b, os, sys, math, mathutils as m
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=3
s.cycles.use_denoising=True
s.render.resolution_x=s.render.resolution_y=480
s.render.resolution_percentage=100
s.world=b.data.worlds.new('Studio')
s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.69,.75,.9,1)
s.view_settings.view_transform='Khronos PBR Neutral'
def aim(o,dir):o.rotation_euler=m.Vector(dir).to_track_quat('-Z','Y').to_euler()
for dr,p in [((.55,.75,-.8),2.1),((-.4,-.8,-.4),1.6)]:
 b.ops.object.light_add(type='SUN')
 l=b.context.object;l.data.energy=p;l.data.angle=.3;aim(l,dr)
b.ops.object.camera_add()
cam=s.camera=b.context.object;cam.data.type='ORTHO'
def shot(name,cen,scale,ang):
 d=m.Vector((math.sin(ang),-math.cos(ang),.075))
 cam.location=m.Vector(cen)+d*5;aim(cam,-d);cam.data.ortho_scale=scale
 s.render.filepath=os.path.abspath(name+'.png')
 b.ops.render.render(write_still=True)
def load(i):
 b.ops.import_scene.gltf(filepath=os.path.abspath('D'+str(i)+'.glb'))
 o=next(x for x in b.context.selected_objects if x.type=='MESH')
 b.context.view_layer.objects.active=o
 b.ops.object.transform_apply(location=True,rotation=True,scale=True)
 return o
if __name__=='__main__':
 for i in sys.argv[sys.argv.index('--')+1:]:
  o=load(i);print('SIZE',i,tuple(o.dimensions))
  for j,ang in enumerate([0,1.57]):shot('view'+i+'_'+str(j),(0,0,o.dimensions.z*.5),max(o.dimensions)*1.12,ang)
  o.hide_render=True

