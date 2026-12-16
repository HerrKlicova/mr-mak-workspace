# [Codex] D-155 · Hald · 15 Dec 2026

Historical comparison. Superseded by [D-155 player integration](../Contact155/Production/README.md). Both PRs merged on 15 Dec 2026. Details below describe the earlier preview.

[T-008 comparison](T008.mp4) · [T-009 comparison](T009.mp4) · [Measurements](metrics.txt) · [Approved posture](../Revision153/README.md)

Each clip shows the original at its source time, approved baseline with equipment, revised front and revised three-quarter view. Source perspective and cropping differ. The run is a short excerpt with a different viewing axis. Source frames precede loop blending. Unity 6000.7.0f1 Editor sampled at 30 Hz on D-153 with PR 91 scripts and PF_Escudo_Hald. T-008 uses temporary visual props only. Open fingers and separation from props remain visible. No final grip, equipment animation, gameplay or transition acceptance.

The six original captures remain intact. All 18 original hashes matched. transfer.py uses the same master and source JSON as Revision153, blending reference directions into captured arm motion and filtering selected rotations. The approved torso, head and shoulder height metrics agree at recorded precision for 860 samples. Six repeating clips show at most 0.9 mm endpoint difference across recorded elbow and wrist positions. The three direct joins match at logged precision. The existing event remains at 4/30 s. Use only the eleven matching FBX files from Animaciones after approval. Keep the existing PR metadata. The other metadata template belongs to the exporter.

The lab at C:/Dev/MV-Axilas contains PR 91 scripts and the new local animations. Use ArmsReview.cs.txt with PASS set to EquippedBase or EquippedNew, then check.py and compare.py. Use Revision153 FBXs for the former. No changes were pushed.
