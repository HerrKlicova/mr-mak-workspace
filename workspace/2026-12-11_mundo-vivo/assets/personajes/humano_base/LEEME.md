# T-012 · Head studies

[Codex] 14 Dec · D-072–074 · Matched the male collar to the torso and restored brown hair on the female ponytail and strands. Head albedos only. Meshes, UVs, rig, animation keys and Unity texture GUIDs are unchanged. Both bodies passed BuildWork.Build. Check lighting in M6b before acceptance. Original Tripo FBX files and earlier fit photos remain as source evidence. Review the corrected GLBs and packed Blender masters.

## Dedicated heads · D-052 · 14 Dec 2026 [Codex]

| Study | Original Tripo | Fitted master | Head only | Views | Matching neck edges | Triangles |
| --- | --- | --- | --- | --- | --- | --- |
| Female | [FBX](Humana_HeadP2.fbx) | [Blender](Humana_HeadP2.blend) | [GLB](Humana_HeadP2.glb) | [Front](Humana_HeadP2.png) · [Fit](Humana_FitP2.png) | 46 | 23,996 |
| Male | [FBX](Humano_HeadP2.fbx) | [Blender](Humano_HeadP2.blend) | [GLB](Humano_HeadP2.glb) | [Front](Humano_HeadP2.png) · [Fit](Humano_FitP2.png) | 33 | 23,632 |

Four orthographic views per head in views/ drove two Smart Mesh P2 runs. Each original FBX has a dedicated 2048 × 2048 color map. The female original has 11,193 quads and the male 10,575. Fitted masters retain the matching body hidden. Use Alt-H and enable the body camera icon for fit renders. The GLBs contain just the heads at the original floor pivot. Both include UVs and NeckTint vertex colors to soften the skin transition. Check the tint with MV/Toon before shipping.

The fitted versions replace the generated base with a bridge to the original neck. Both boundary edge sets and positions match exactly at rest. The female working copy omits a disconnected 70-vertex island behind the neck that contributed five extra cut points to the first study. The originals are preserved. Review the remaining color transition, hair edges, non-manifold geometry, deformation and budget before runtime use. Art acceptance and Unity checks pending.

## Initial studies · D-049 to D-051

14 Dec 2026 · [Codex] · The female T-pose was approved. These earlier heads supplied the multiview inputs.

| Study | Editable source | Head only | Views | Neck height | Matched vertices | Review triangles |
| --- | --- | --- | --- | --- | --- | --- |
| Female | [Blender](Humana_Head.blend) | [GLB](Humana_Head.glb) | [Front](Humana_Head.png) · [Angle](Humana_Angle.png) | 1.517 m | 51 | 15,471 |
| Male | [Blender](Humano_Head.blend) | [GLB](Humano_Head.glb) | [Front](Humano_Head.png) · [Angle](Humano_Angle.png) | 1.539 m | 33 | 8,488 |

Open the Blender master and unhide the Body object with Alt-H to check the fit. Enable its camera icon for full-body rendering. Each body remains continuous below its neck. Both heads retain the original floor pivot, at 1.80 m total height, facing Blender −Y with +Z up. Use the matching NeckJoin vertex groups for skinning. The rings differ between bodies. After reopening the files, maximum rest separation measured 0 m on each matching pair.

The original FBXs contain the full textured bodies. The male uses the existing Hald color asset. The female uses the approved front image and a single P2 run. The separate eye surfaces and eyelids use vertex colors with static irises. Both GLBs reimported with the eye colors and embedded 2K albedo. These are close-up review meshes. The original geometry includes open edges and non-manifold areas, particularly around hair and clothing. Check these before skinning. The head cut is deliberately open.

For gameplay use Humana_Modular.blend and Humano_Modular.blend with build_modular.py. The above head studies are archived intermediates. Each final body has 14 meshes and 21 Hald Humanoid slots. Unity checked all 13 joins including the neck across six clips. See Assets/unity-ready/humano_base/LEEME.md in PR 57 for the piece names and test command. Check skin tone across the neck under production lighting and assess crowd LOD before rollout. No T-011 parts included.
