exec((__import__('pathlib').Path(__file__).parent.parent/'octava/movie.py').read_text().split("ver=")[0])
cam.animation_data_clear();cam.data.animation_data_clear();sc.frame_set(190)
for j in range(8):
 t=j*math.tau/8
 z=V((-math.cos(t),-.31,-math.sin(t))).normalized();x=V((0,1,0));y=z.cross(x).normalized();x=y.cross(z).normalized()
 cam.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()
 cam.location=V((-.93,-.016,1.365))+.73*z;cam.data.ortho_scale=.20
 sc.render.resolution_x=310;sc.render.resolution_y=250;sc.render.filepath=str(p/f'angle{j}.png');bpy.ops.render.render(write_still=True)
