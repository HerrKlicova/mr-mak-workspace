# Hald · M4 locomotion

## [Codex] 2026-12-14 · [P1 revision, shield and 13-cycle preview](../../Escudo/Review.md)

## [Codex] 2026-12-13 · Ready for implementation

[Guard comparison](Guardias.mp4) · [Prefab replay](PrefabQA.txt) · [Implementation handoff](https://github.com/HerrKlicova/mundo-vivo/blob/main/Assets/unity-ready/soldado_hald/LEEME.md#hald-m4) · [PR 24](https://github.com/HerrKlicova/mundo-vivo/pull/24) merged at 5a5c118.

Codex owns animation QA and fixes. Claude connects the clips to gameplay. Both longitudinal guards now take 44 intervals at 30 Hz and share foot contacts. One step every 22 intervals, 81.8 steps/minute. Backward travel stays at 0.52 m/s with a shorter step. Both GLBs played at 1.467 s per loop. The comparison uses the same camera and playback rate for both directions.

HaldReadyQA.cs.txt exercised the original Hald_Physics prefab in isolation with a manual Playables mixer, flat translation, 0.20 s crossfades at 60 Hz and 15 responsive dynamic links. Use the documented offsets on the visual child. Ten transitions passed without sampled sole penetration. P1 gameplay is not wired to this set yet. The shipped P1 controller speeds differ. Use the handoff above for integration. Commercial rights remain open.

## [Codex] 2026-12-13 · Weight transfer revision

[Compare the six combat clips](Comparativa.mp4) · [Pelvis measurements](Pelvis.txt) · [Signed controller checks](Speeds.txt) · [Standard walk master](Walk/WalkWeight.blend) · [PR 23](https://github.com/HerrKlicova/mundo-vivo/pull/23) merged at 477c85b.

Use 0.40 m/s for both sidesteps. All seven clips share movement between the hips and lower spine. Run and sprint use earlier arm drive, heel recovery before knee extension and shorter planted intervals. Standard walk ankles and toes stayed within 0.02 mm of the earlier shoulder revision. Codex handles any follow-up animation issues. The shoulder comparison below is historical. Walk/walk_weight.py generates the new standard walk separately. RevisionQA.cs.txt records pelvis and contact data.

[Unity front and profile comparison](Hald_M4.mp4) · [Pose sheet](sheet.jpg) · [Editable actions](Hald_M4_Loops.blend) · [Contact measurements](Drift.txt) · [Game PR](https://github.com/HerrKlicova/mundo-vivo/pull/18)

Local video inputs from Eugenio, RGBMoCap FlowHMR in static-camera mode, corrected initial FBX, Blender 5.2, Unity 6000.7.0f1. Final exports live in Assets/unity-ready/soldado_hald/Animaciones on codex/m4-hald-multitudes at 056e0a3. The six GLBs use the original rig. Select an action in the Blender Action Editor and set the end frame to its interval count plus one. All start at frame 1. No new geometry or textures.

| Reference | Capture start / period at 30 Hz | Preview |
| --- | --- | --- |
| [Run 02](../2026-12-13_run02/source.mp4) | 35 / 23 | [Run](A_Humano_Correr.glb) |
| [Forward](../2026-12-13_take02/source.mp4) | 47 / 62 | [Forward](A_Humano_GuardiaAdelante.glb) |
| [Backward Highspeed](../2026-12-13_take03_highspeed/second.mp4) | 73 / 78 | [Backward](A_Humano_GuardiaAtras.glb) |
| [Left Max](../2026-12-13_take04_max/source.mp4) | 126 / 39 | [Left](A_Humano_GuardiaIzquierda.glb) and [right](A_Humano_GuardiaDerecha.glb) |
| [Sprint](../2026-12-13_take06/source.mp4) | 128 / 23 | [Sprint](A_Humano_Esprint.glb) |

Capture starts are zero-based before phase alignment. The sprint and run had similar captured cadence. Sprint was retimed to 19 intervals for a distinct charge. Guard loops were retimed to preserve manageable strides. Controller rates below are design choices. Review the close-up knee through the tabard, rigid fingers and carried prop separately. The comparison repeats baked LOD1 samples without props or secondary simulation. All 216 samples per view were distinct within each clip.

Run loops.py against Hald_Rig.blend from the local capture folder with numbered subfolders 1, 2, 3, 4 and 6 containing Hald_flowhmr.json. The script writes the master and FBXs beside itself. For GLB previews run glbs.py in the master with OUTPUT set to the preview directory and SOLDIER to the folder containing preview_rig.py. In the isolated QA project use Assets/Models for rigs, atlas and textures, Assets/Models/Animaciones for clips and Assets/Editor/LoopsQA.cs. A verify.txt marker at the project root tests existing settings. fast.txt skips rendering. Run LoopsQA.Run in batch mode. Run drift.py here with the filtered qa.log and targets.

## [Codex] M4 T-005 · Combat locomotion · 2026-12-13

Internal integration review. Use Animaciones/A_Humano_<action>.fbx with its
supplied metadata and SK_Hald_TPose avatar. All six loop in place, 30 Hz,
root transforms baked, compression off. Apply local controller translation
at playback rate 1. Scale playback with actual speed. Use the character's
axes (+Z forward, +X right), not the camera's. Keep secondary motion on the
original prefab. No DYN_ animation bindings in the imported Unity clips.

| Action | Intervals | Seconds | Local X m/s | Local Z m/s |
| --- | ---: | ---: | ---: | ---: |
| Correr | 23 | 0.767 | 0 | 3.05 |
| GuardiaAdelante | 44 | 1.467 | 0 | 0.70 |
| GuardiaAtras | 44 | 1.467 | 0 | -0.52 |
| GuardiaIzquierda | 39 | 1.300 | -0.40 | 0 |
| GuardiaDerecha | 39 | 1.300 | 0.40 | 0 |
| Esprint | 19 | 0.633 | 0 | 4.35 |

Source for all six is Eugenio's reference video via RGBMoCap / FlowHMR
and Blender. Guard right reuses the left capture with reversed lateral
steps and weight transfer, retaining arm handedness. Leg arcs and planted
intervals were rebuilt with IK. Speeds are authored for these cycles.
Source videos, body data and editable masters stay outside the game repo.
Commercial use and redistribution are pending rights review for every clip.

Unity 6000.7.0f1 isolated Playables test, original and both LODs, three
cycles each. Fixed root, seam repeat and ankle/toe positions checked at
30 Hz. Under 0.1 mm sampled drift in defined planted windows with ideal
translation. This excludes blends, physical contacts, slopes and P1.
Gameplay integration includes Animator transitions, attachment alignment, foot contact,
tabard/knee overlap, secondary motion and crowd rendering in game.
No paid job submitted by Codex. Actual charges for manual takes are unknown.


## Standard walk and handoff · [Codex] 2026-12-13

[Before left, after right](Walk/Shoulders.mp4) · [Measured change](Walk/Shoulders.txt) · [Editable walk](Walk/WalkShoulders.blend). This companion clip is separate from the six combat actions. The original source is preserved. The workspace HaldFlowCycle.fbx and Hald_FlowHMR.glb now use the revised shoulder motion. The existing player still requires a rebuild. A_Humano_Andar uses 40 intervals at 30 Hz, 0.83 m/s and the old height adjustment. Minimum sole height on the original is -55.4 mm relative to the rig origin.

[PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) merged into main at 6b8a243, including shoulder revision e02ca1b. Claude owns integration. Codex owns animation QA. Use the existing original avatar for all seven assets. Test the six new combat actions independently of the earlier standard walk offset. Check blended movement, grounded contact, hands, tabard, secondary motion and crowd transitions with the current renderer. Commercial clearance remains open.
