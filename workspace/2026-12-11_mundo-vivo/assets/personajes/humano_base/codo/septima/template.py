import bpy,math,sys
from pathlib import Path
from mathutils import Vector as V,Matrix,Quaternion as Q
p=Path(__file__).parent
sc=bpy.context.scene
rig=bpy.data.objects['Armature']
hand=bpy.data.objects['mesh_Hand_Nails_R']
for o in bpy.data.objects:
 o.hide_render=o not in [rig,hand];o.hide_set(o.hide_render)
for col in bpy.data.collections:col.hide_render=False;col.hide_viewport=False
hand.hide_set(False);hand.hide_viewport=False;rig.hide_viewport=False
rig.animation_data_clear()
with bpy.data.libraries.load(str(p/'reference/animations_hand_r.blend')) as (src,dst):dst.actions=['Default pose','Grip','Grip Shaft']
clip=rig.animation_data_create()
poses=[]
for act in dst.actions:
 act.use_fake_user=True
 clip.action=act;clip.action_slot=act.slots[0];sc.frame_set(1);bpy.context.view_layer.update()
 poses.append({b.name:b.matrix_basis.copy() for b in rig.pose.bones})
 print('POSE',act.name,[(b.name,tuple(round(x*1000) for x in rig.matrix_world@b.head)) for b in rig.pose.bones if b.name in ['Wrist_R','Thumb_Tip_R','Index_Tip_R','Index_Proximal_R','Little_Tip_R']])
 print('MESH',len(hand.data.vertices),len(hand.data.materials),[m.type for m in hand.modifiers])
clip.action=None
for f,k in [(1,0),(12,0),(38,1),(70,1),(92,0),(103,0),(134,2),(238,2)]:
 for b in rig.pose.bones:
  b.rotation_mode='QUATERNION'
  t,q,s=poses[k][b.name].decompose()
  if b.rotation_quaternion.dot(q)<0:q.negate()
  b.location=t;b.rotation_quaternion=q;b.scale=s
  for prop in ['location','rotation_quaternion','scale']:b.keyframe_insert(prop,frame=f,group=b.name)
clip.action.name='Right hand | Default - Grip - Grip Shaft'
sc.frame_start=1;sc.frame_end=238;sc.render.fps=30
for f,title in [(1,'Default'),(38,'Grip'),(92,'Release'),(134,'Grip Shaft')]:sc.timeline_markers.new(title,frame=f)
for f in hand.data.polygons:f.use_smooth=True
def material(name,color,emit=0):
 m=bpy.data.materials.new(name);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*color,1);b.inputs['Roughness'].default_value=.57
 b.inputs['Emission Color'].default_value=(*color,1);b.inputs['Emission Strength'].default_value=emit
 return m
hand.data.materials.append(material('Warm clay',(.50,.29,.18)))
for f in hand.data.polygons:f.material_index=0
rig.show_in_front=True;rig.data.display_type='OCTAHEDRAL'
sc.world=bpy.data.worlds.new('Studio');sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.029,.044,.068,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.63
def lamp(x,pow,rgb):
 bpy.ops.object.light_add(type='AREA',location=x);b=bpy.context.object;b.data.energy=pow;b.data.shape='DISK';b.data.size=.43;b.data.color=rgb
 b.rotation_euler=(V((0,.06,0))-b.location).to_track_quat('-Z','Y').to_euler()
lamp((-.42,.43,.22),6,(1,.89,.76));lamp((.4,.29,-.23),7,(.78,.86,1));lamp((-.12,-.14,-.38),3,(.92,.95,1));lamp((.18,-.21,.35),3,(1,.81,.65))
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.clip_start=.01;cam.data.clip_end=8
def camera(f):
 t=(f-1)/237
 a=math.radians(22+95*min(t,133/237)+360*max(0,(f-134)/104))
 z=V((-math.cos(a),.31,math.sin(a))).normalized()
 x=V((0,1,0)).cross(z).normalized();y=z.cross(x)
 center=V((-.022,.061,.006))
 cam.rotation_mode='QUATERNION'
 q=Matrix((x,y,z)).transposed().to_quaternion()
 if cam.rotation_quaternion.dot(q)<0:q.negate()
 cam.rotation_quaternion=q;cam.location=center+.62*z;cam.data.ortho_scale=.265
 return x,y,z
sc.render.engine='CYCLES';sc.cycles.samples=5;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPTIX';sc.cycles.max_bounces=2
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU';sc.render.use_persistent_data=True
sc.render.resolution_percentage=100;sc.render.resolution_x=640;sc.render.resolution_y=640;sc.render.image_settings.file_format='PNG'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
for f in range(1,239):
 camera(f)
 for prop in ['location','rotation_quaternion']:cam.keyframe_insert(prop,frame=f)
sc.frame_set(134)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
sc.render.filepath='//frames/skin_'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(p/'Hand-Reference.blend'))
# Draw evaluated bone positions offset toward the orthographic camera for an X-ray view.
gold=material('Thumb',(.99,.44,.07),.45);blue=material('Finger',(.19,.62,.86),.22);ivory=material('Pivot',(1,.90,.63),.4)
joints=[]
for b in rig.pose.bones:
 if 'Tip' in b.name or 'Palm' in b.name or 'Wrist' in b.name:continue
 main='Thumb' in b.name
 bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=.0027 if main else .0013,depth=1)
 rod=bpy.context.object;rod.data.materials.append(gold if main else blue);rod.visible_shadow=False
 bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.0043 if main else .002)
 dot=bpy.context.object;dot.data.materials.append(ivory if main else blue);dot.visible_shadow=False
 joints.append((b,rod,dot,main))
for b,rod,dot,main in joints:
 rod.hide_render=True;dot.hide_render=True
sc.render.resolution_percentage=50 if '--preview' in sys.argv else 100
for f in ([1,46,134,176,213] if '--preview' in sys.argv else range(1,239)):
 sc.frame_set(f);x,y,z=camera(f)
 for b,rod,dot,main in joints:rod.hide_render=dot.hide_render=True
 sc.render.filepath=str(p/f'frames/skin_{f:04d}.png');bpy.ops.render.render(write_still=True)
 for b,rod,dot,main in joints:
  a=rig.matrix_world@b.head;c=rig.matrix_world@b.tail;offset=z*(.34 if main else .17)
  rod.location=(a+c)*.5+offset;rod.rotation_euler=(c-a).to_track_quat('Z','Y').to_euler();rod.scale.z=(c-a).length
  dot.location=a+offset
  rod.hide_render=dot.hide_render=False
 sc.render.filepath=str(p/f'frames/bones_{f:04d}.png');bpy.ops.render.render(write_still=True)

