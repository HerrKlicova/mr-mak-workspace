from pathlib import Path
p=Path.cwd()
m=p.parents[4]
def replace(f,a,b):
 s=f.read_text(encoding='utf-8')
 assert s.count(a)==1,(f,a)
 f.write_text(s.replace(a,b),encoding='utf-8')
replace(p.parent/'cuarta/Motion.html','<h1>Right arm and hand</h1>','''<h1>Human motion studies</h1>
<h2>Both arms · Integrated Unity review</h2>
<p>The V5 shoulder, elbow and forearm corrections run on both sides. The V8 hand closes around the 35.5 mm handle. At 6.9 seconds the full work cycle starts.</p>
<video controls playsinline preload="metadata" style="width:100%" poster="../integrado/Integrated.png" src="../integrado/Integrated.mp4"></video>
<p><a href="../integrado/Review.md">Review, sources and limitations</a> · <a href="../integrado/ArmIntegratedTrial.cs">Arm evaluator</a> · <a href="../integrado/AnatomyTrial.cs">Movement tests</a></p>
<h2>Neck and head · Front and profile</h2>
<video controls playsinline preload="metadata" style="width:100%" poster="../integrado/Neck.png" src="../integrado/Neck.mp4"></video>
<h2>Gait · Hip, knee, ankle and foot</h2>
<p>In-place Unity study adapted from one overground cycle by Fukuchi, Fukuchi and Duarte. The toe movement is an approximation.</p>
<video controls playsinline preload="metadata" style="width:100%" poster="../integrado/Stride.png" src="../integrado/Stride.mp4"></video>''')
replace(p.parent/'cuarta/Motion.html','The right hand closes, opens and takes the 35.5 mm handle. Two practice strokes show the shoulder, elbow and wrist together. The mirrored left fingers stay relaxed.', 'Superseded general shot. This Blender version narrowed the forearm and omitted the earlier Unity corrections. Use the integrated review above.')
replace(m/'DECISIONES.md','Integrated result and gameplay review pending.', 'Codex delivered bilateral editor captures and separate neck and gait trials using motion references. The general Blender shot is superseded. Visual acceptance, runtime transfer and gameplay review pending.')
replace(m/'CHANGELOG.md','# Mundo Vivo changelog','# Mundo Vivo changelog\n\n## 2026-12-14 · [Codex] D-084 · Cumulative arm review and anatomical studies\n\n- Eugenio rejected the thin forearm preview and requested both sides. [Integrated Unity study](assets/personajes/humano_base/codo/integrado/Review.md) restores V5 corrections and attaches the XR hands. Separate neck and walking trials follow his requested order. Local editor validation only.')
replace(m/'TAREAS-CODEX.md','pending visual review. Unity retargeting and other races remain untested.', 'general shot superseded. [Both arms, neck and gait](assets/personajes/humano_base/codo/integrado/Review.md) ready for review in the local Unity editor. Runtime transfer and other races remain untested.')
replace(m/'COSTES-3D.md','and the combined arm study, 0 credits.', 'and the combined arm study, bilateral Unity review, neck and gait tests, 0 credits.')
