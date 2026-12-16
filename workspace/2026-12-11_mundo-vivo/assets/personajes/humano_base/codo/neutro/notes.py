from pathlib import Path
p=Path.cwd()
m=p.parents[4]
def sub(file,a,b):
 s=file.read_text(encoding="utf-8")
 assert s.count(a)==1,a
 file.write_text(s.replace(a,b),encoding="utf-8")
file=p.parent/'cuarta/Motion.html'
s=file.read_text(encoding='utf-8')
a=s.index('<h2>Both arms');b=s.index('<h2>V8 · Grip diameter',a)
items=[("Neutral","Neutral hammer grip","The palm faces inward. The wrist follows the elbow through the swing. The full motion starts at 6.9 seconds."),("Details","Right elbow and left wrist","The left fingers stay relaxed. Watch the fold beneath the right biceps as the elbow bends."),("Comparison","Previous and revised swing","The rejected palm-up motion is on the left. The new arc changes the hammer path."),("Neck","Neck and head","Front and side views with the duplicate source meshes disabled."),("Stride","Hip, knee, ankle and foot","In-place gait study after removing the duplicate source meshes.")]
new=''
for name,title,description in items:
 assert (p/(name+'.mp4')).stat().st_size>10000
 new+=f'<h2>{title}</h2>\n<p>{description}</p>\n<video controls playsinline preload="metadata" style="width:100%" poster="../neutro/{name}.png" src="../neutro/{name}.mp4"></video>\n'
new+='<p><a href="../neutro/Review.md">Review and checks</a> · <a href="../neutro/ArmIntegratedTrial.cs">Arm evaluator</a> · <a href="../neutro/AnatomyTrial.cs">Movement tests</a></p>\n'
sub(file,s[a:b],new)
sub(m/'DECISIONES.md','Visual acceptance, runtime transfer and gameplay review pending.','Codex recaptured the neutral swing, bilateral wrist taper, right elbow volume and single-surface anatomy trials in Unity. Visual acceptance, runtime transfer and gameplay review pending.')
sub(m/'CHANGELOG.md','# Mundo Vivo changelog','# Mundo Vivo changelog\n\n## 2026-12-14 · [Codex] D-084 · Neutral grip and wrist review\n\n- Eugenio flagged palm-up hammer use, wrist bulges, loss of right elbow volume and duplicate surfaces. [Revised Unity studies](assets/personajes/humano_base/codo/neutro/Review.md) replace the first combined preview. The previous impact target is unverified with the new motion.\n')
sub(m/'TAREAS-CODEX.md','[Both arms, neck and gait](assets/personajes/humano_base/codo/integrado/Review.md) ready for review in the local Unity editor.', '[Neutral grip, both wrists, elbow, neck and gait](assets/personajes/humano_base/codo/neutro/Review.md) recaptured in the local Unity editor and pending visual review.')
sub(m/'COSTES-3D.md','bilateral Unity review, neck and gait tests, 0 credits.', 'bilateral Unity review, neutral swing, wrist and elbow revision and repeated neck and gait tests, 0 credits.')
