from pathlib import Path
exec(Path('../body/video.py').read_text().split('if __name__')[0])
p=writer('Cuello')
for i in range(180):
 draw(p,f'../../body/frames/anat00_{i:03d}',f'neck_0_{i:03d}','Antes    /    Cuello','Corregido    /    Cuello',2,'Neck' if i==70 else None)
close(p)
