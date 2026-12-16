exec((__import__('pathlib').Path(__file__).parent.parent/'octava/movie.py').read_text().split("ver=")[0])
sc.cycles.samples=8
for f in (range(1,391) if '--all' in sys.argv else [24,75,120,146,190,245,273,334,370]):
 sc.frame_set(f)
 if '--all' not in sys.argv:sc.render.resolution_percentage=36
 sc.render.filepath=str(p/f'frames/full_{f:04d}.png');bpy.ops.render.render(write_still=True)
