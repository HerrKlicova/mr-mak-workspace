from pathlib import Path
p=Path.cwd()
m=p.parents[4]
def replace(f,a,b):
 s=f.read_text(encoding='utf-8')
 assert s.count(a)==1,(f,a)
 f.write_text(s.replace(a,b),encoding='utf-8')
for name in ['Grip-46-35.mp4','Full-Arm.mp4','Arm.png','Compare.png','Arm-35.blend','Hand-V8-35.blend','Right-Hand-35.json']:assert (p/name).stat().st_size>10000
replace(p.parent/'cuarta/Motion.html','<h2>V8 · Right hand on the human arm</h2>','''<h2>V8 · Grip diameter and full arm</h2>
<p>Same hand and camera, two fitted grips. Pause at 4.2 seconds to compare the thumb against the end of the index finger. The last part turns around the grip.</p>
<video controls playsinline preload="metadata" style="width:100%" poster="../nueve/Compare.png" src="../nueve/Grip-46-35.mp4"></video>
<p>The right hand closes, opens and takes the 35.5 mm handle. Two practice strokes show the shoulder, elbow and wrist together. The mirrored left fingers stay relaxed.</p>
<video controls playsinline preload="metadata" style="width:100%" poster="../nueve/Arm.png" src="../nueve/Full-Arm.mp4"></video>
<p><a href="../nueve/Arm-35.blend" download>Arm scene</a> · <a href="../nueve/Hand-V8-35.blend" download>Hand scene</a> · <a href="../nueve/Right-Hand-35.json" download>Pose samples</a> · <a href="../nueve/Review.md">Checks and limitations</a></p>
<h2>V8 · Right hand on the human arm</h2>''')
replace(m/'DECISIONES.md','Both diameters remain experimental.', 'Codex delivered the two Blender studies for review. Both diameters remain experimental.')
replace(m/'CHANGELOG.md','## 2026-12-14 · [Codex] D-084 · XR hand fitted','''## 2026-12-14 · [Codex] D-084 · V8 handle comparison and arm motion

- Eugenio requested a 35.5 mm variant of V8. [Grip comparison](assets/personajes/humano_base/codo/nueve/Grip-46-35.mp4) and [full arm](assets/personajes/humano_base/codo/nueve/Full-Arm.mp4) are ready for review. [Measurements and limitations](assets/personajes/humano_base/codo/nueve/Review.md). No runtime change.

## 2026-12-14 · [Codex] D-084 · XR hand fitted''')
replace(m/'TAREAS-CODEX.md','with the original hammer. Pending visual review.', 'with the original hammer. [35.5 mm comparison and full arm](assets/personajes/humano_base/codo/nueve/Review.md) pending visual review.')
replace(m/'COSTES-3D.md','and V8 human arm adaptation, 0 credits.', 'and V8 human arm adaptation including both handle diameters and the combined arm study, 0 credits.')
