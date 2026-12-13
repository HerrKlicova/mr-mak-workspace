## [Codex] M4 T-004 · Hald crowds · 2026-12-13

From main 4a570aa, branch codex/m4-hald-multitudes. Keep Hald_Physics for
close views. Each SK_Hald_Multitud_LOD*.fbx stands alone. Use one at a time.
Keep the supplied .meta files. Assign the same material to both levels at
integration with T_Hald_Multitud_Albedo.png (2048 square, sRGB, 8 px tile
gutters). One skinned renderer, one submesh and one embedded material per
file. Opaque amber replaces the lamp internals. No PBR or emission pass.

| Model | Triangles | Blender vertices | Unity vertices |
| --- | ---: | ---: | ---: |
| LOD1 | 7,966 | 4,949 | 8,211 |
| LOD2 | 1,982 | 1,278 | 2,735 |

Metres, ground pivot between boots, Blender -Y/Z up, Unity +Z/Y up.
Helmet height about 1.855 m. Same 21 Humanoid slots including both toes,
plus Root and Socket_Arma_R. No DYN_ transforms or secondary solver.
The scarf follows Chest, accessories follow Hips and cloth blends into
the thighs. The lining uses reversed faces with matching UVs and weights.
Keep backface culling on. Do not apply the original tabard postprocessor.

Unity 6000.7.0f1 isolated batch, built-in renderer. Both valid Human avatars
replayed the local HaldFlowCycle clip using the original avatar as source
with Preserve Hierarchy enabled. Three 40-frame cycles at 30 Hz, fixed
root, left foot excursion 0.667 m and repeat error below 0.1 mm. Lowest
sole relative to root was -54.0 / -55.2 mm vs original -55.4 mm. Preserve
the same controller offset and verify terrain contact in P1. This test
does not measure stride slip. The QA clip is local only.

At approximately 96 / 48 pixels high the helmet, scarf and lamp read.
Close inspection shows knee/cloth overlap and simplified belt details.
Front, side, rear and low rear captures, GLBs, Hald_Multitud.blend and
crowd.py live under workspace/2026-12-11_mundo-vivo/assets/personajes/soldado_hald/.
Set HALD to this game folder, run py crowd.py there from the workspace
soldier directory, then run Blender 5.2 --factory-startup -b -P crowd.py
in that directory. Optional LOD1 and LOD2 environment values change the
triangle targets. The original source is required and remains unchanged.

Claude to verify MV/Toon in P1, T-005 retargeting, ground contact, actual
battle distances, transitions and M4a performance before acceptance.
No generation spend.

### Review evidence

[PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) · e90874a · [Original walk](Hald_FlowHMR.mp4) · [Editable master](Hald_Multitud.blend) · [Rebuild](crowd.py) · [Unity checks](CrowdQA.txt)

[LOD1 views](Hald_Multitud_LOD1.png) · [LOD2 views](Hald_Multitud_LOD2.png) · [LOD1 at battle scale](Hald_Multitud_Battle1.png) · [LOD2 at battle scale](Hald_Multitud_Battle2.png)

Each plate shows front, profile, rear and low rear at frames 0, 10, 20 and 30. Battle strips use the same timings and a fixed three-quarter camera. Screen sizes are provisional. The full viewer test loaded 28 entries and returned to FlowHMR playback.

For isolated QA, use a built-in pipeline project with animation and image conversion. Copy the original soldier model, its metadata, the two LODs, the atlas and their metadata plus local HaldFlowCycle.fbx to Assets/Models. Copy CrowdQA.cs.txt to Assets/Editor/CrowdQA.cs and run CrowdQA.Run in batch mode. This test configures imports in the sandbox. Repeat without the model configuration block to test supplied metadata directly.

## [Codex] 2026-12-13 · Run 02 revision

[Before and after](T005/2026-12-13_run02/Hald_Arms_AB.mp4) · [revised playback](T005/2026-12-13_run02/Hald_Run02_v2.mp4). Both LODs now blend through a wider elbow region. Each shoulder plate follows its clavicle and upper arm with uniform 78/22 weights. The local retarget changed too. Original rig untouched. Previous walk stills predate the change.

[Codex] 2026-12-13 · [PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) merged at 6b8a243. See [combat loops and revised standard walk](T005/Delivery/Review.md). The earlier capture plates remain historical.
