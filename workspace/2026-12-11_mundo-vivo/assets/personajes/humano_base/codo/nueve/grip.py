exec((__import__('pathlib').Path(__file__).parent.parent/'octava/movie.py').read_text().split("ver=")[0])
cam.animation_data_clear();cam.data.animation_data_clear()
ver='35' if '35.blend' in bpy.data.filepath else '46'
sc.render.resolution_x=800;sc.render.resolution_y=640;sc.cycles.samples=7
for j in range(300):
 f=min(190,100+j*.8)
 sc.frame_set(int(f),subframe=f-int(f))
 u=max(0,min(1,(j-137)/148));u=u*u*(3-2*u)
 t=1.05+math.tau*u
 z=V((-math.cos(t),-.39,-math.sin(t))).normalized();x=V((0,1,0));y=z.cross(x).normalized();x=y.cross(z).normalized()
 cam.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()
 k=max(0,1-j/112);k=k*k*(3-2*k)
 cam.location=V((-.93,-.016,1.365))+.73*z;cam.data.ortho_scale=.206+.124*k
 sc.render.filepath=str(p/f'frames/g{ver}_{j:04d}.png');bpy.ops.render.render(write_still=True)
