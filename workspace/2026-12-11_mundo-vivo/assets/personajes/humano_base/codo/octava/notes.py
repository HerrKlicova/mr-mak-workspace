from pathlib import Path
p=Path.cwd()
m=p.parents[4]
def replace(f,a,b):
 s=f.read_text(encoding='utf-8')
 assert s.count(a)==1,(f,a)
 f.write_text(s.replace(a,b),encoding='utf-8')
replace(p.parent/'cuarta/Motion.html','Right arm and hand · V6','Right arm and hand · V8')
replace(p.parent/'cuarta/Motion.html','<h2>Reference study','''<h2>V8 · Right hand on the human arm</h2>
<p>Compare the rejected V6 grip on a 35.5 mm shaft with the XR hand on the original 46 mm hammer. The final four seconds turn around the grip. Local Blender trial pending visual review.</p>
<video controls playsinline preload="metadata" style="width:100%" poster="../octava/preview.png" src="../octava/V6-V8.mp4"></video>
<p><a href="../octava/Hand-V8.mp4">V8 only</a> · <a href="../octava/Hand-V8.blend" download>Editable rig</a> · <a href="../octava/Right-Hand.json" download>Pose samples</a> · <a href="../octava/Review.md">Checks and limitations</a></p>
<h2>Reference study''')
replace(m/'DECISIONES.md','The XR Tools hand and example poses are a reference candidate only.', 'The XR Tools hand and example poses were assessed separately.')
replace(m/'DECISIONES.md','The shaft dimension remains provisional.', 'V8 uses the original 46 mm tool. Blender trial delivered for review. The previous reduced shaft remains experimental.')
replace(m/'CHANGELOG.md','## 2026-12-14 · [Codex] D-084 · Thumb review','''## 2026-12-14 · [Codex] D-084 · XR hand fitted to the human

- Eugenio approved a local adaptation. [V8 study](assets/personajes/humano_base/codo/octava/Review.md) and [moving comparison](assets/personajes/humano_base/codo/octava/V6-V8.mp4) cover the fist and original 46 mm hammer. Blender checks passed for the sampled motion. Visual review, Unity and other bodies remain open.

## 2026-12-14 · [Codex] D-084 · Thumb review''')
replace(m/'TAREAS-CODEX.md','[XR Tools reference](assets/personajes/humano_base/codo/septima/Review.md) assessed separately.', '[XR Tools reference](assets/personajes/humano_base/codo/septima/Review.md) adapted in [V8](assets/personajes/humano_base/codo/octava/Review.md) with the original hammer. Pending visual review.')
replace(m/'COSTES-3D.md','Local thumb review and XR Tools reference, 0 credits.', 'Local thumb review, XR Tools reference and V8 human arm adaptation, 0 credits.')
