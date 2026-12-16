# M6 · Captured work and Hald house

[Codex] 14 Dec 2026 · [T-016 draft PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77) · ccf0fa9 · [T-013 house](../../../arquitectura_hald/Entramado/Review.md)

## T-016 · Windows player review

[Codex] 14 Dec. [Hammer grip](T016/Impact.jpg) · [Close-up](T016/Grip.mp4) · [Rig limits](../../../../COLLABORATION.md). Refit the 46 mm shaft inside the curved fingers. The earlier 109d90e arm motion is byte-identical. The upright handle extends 70 mm below the grip centre. Eugenio waived nail contact. The Golpe event remains at 0.167 s. The articulated bake checks the hand surface at three cross sections. At frame 5, near-contact coverage reached 6, 6 and 8 of 8 sectors. The minimum sampled radius was 23.18 mm. Both imports and the articulated bake measured peak flexion 0.038°, side deviation -9.003° to 11.994°, elbow bend 94.88° to 114.014° and roll 0.0001°. Talar unchanged. The earlier settlement checks predate the change.

[Talar · video](T016/Talar.mp4) · [Martillear · video](T016/Martillear.mp4). Normal speed followed by a half-speed close view. The camera, worker placement, log and bench are temporary review fixtures. Both clips run through the settlement Animator. The male colonist switches into the articulated surface when in range. The female rig passed the import checks and awaits gameplay integration.

| Capture | Original | Humanoid previews | Loop at 30 Hz | Golpe |
| --- | --- | --- | --- | --- |
| Talar | [MP4](T016/2026-12-14/talar.mp4) | [Male](T016/2026-12-14/Humano_Trabajo_Talar.glb) · [Female](T016/2026-12-14/Humana_Trabajo_Talar.glb) | 79 intervals | 1.467 s |
| Martillear | [MP4](T016/2026-12-14/martillear.mp4) | [Male](T016/2026-12-14/Humano_Trabajo_Martillear.glb) · [Female](T016/2026-12-14/Humana_Trabajo_Martillear.glb) | 26 intervals | 0.167 s |

The supplied 24 fps clips each contain 124 frames. In Talar the worker turns at 0.33 s, raises both hands at 0.83 s and meets the trunk around 1.13 s. Martillear shows the high position at 1.29 s and contact around 1.67 s. [Talar samples](T016/2026-12-14/talar/Samples/report.html) · [Martillear sample](T016/2026-12-14/martillear/Samples/report.html). The sparse sampler detected only one hammer scene. We also inspected consecutive source frames.

Local FlowHMR recovered two 155-frame tracks. [Retarget source](T016/2026-12-14/capture.py) · [Screen tracking](T016/2026-12-14/track.py). The captured motion is constrained to planted feet and a rigid grip. The screen pitch drives a smaller, arm-led stroke within the rig limits. No manual replacement cycle or paid generation. Check the right wrist, silhouette and timing in the player videos before accepting.

Unity checked both rigs, closed seams, zero root speed and 3 mm floor clearance. Rebuilt all seven joint samples. The settlement test passed 60 checks before the final cosmetic mesh consolidation. The final player capture used the revised model. Sampled contact can overlap the trunk by about 1 cm on the articulated worker. The preview geometry is separate from the gameplay scenery.

For integration, quarantine the local Generated cache together with its .meta while Unity is closed. Run BuildWork.Build, prepare the colonists again and verify the assigned PF_Humano_D084. Redirect test saves before creating a game. The older T-014 assets below are the original baseline.

## T-014 · Work loops

[Codex] 14 Dec · D-072–074 · Matched the male collar to the torso and restored brown hair on the female ponytail and strands. Head albedos only. Meshes, UVs, rig, animation keys and Unity texture GUIDs are unchanged. Both bodies passed BuildWork.Build. Check lighting in M6b before acceptance. All 14 clips played under Animaciones in the local viewer. [Neck](../NeckReview.png) · [Hair](../HairReview.png).

Eugenio supplied the seven takes. The local copies match their originals by SHA-256. Each contains 124 frames at 24 Hz, 1344 × 768. Samples every three frames and denser contact checks guided the cleanup. Observations below refer to source time. Event time is the retimed Unity loop clock. The Unity work prefabs use four finger shapes plus release. The finger poses and tool contacts are authored adjustments to the RGBMoCap FlowHMR body reconstruction.

| Take and frame evidence | Observation | Loop and event | GLB previews |
| --- | --- | --- | --- |
| [Talar](2026-12-14/talar/report.html) | Wood contact around 1.46 s. Keep the scene log upright. | 2.633 s · Golpe 1.467 s | [Humano](Humano_Trabajo_Talar.glb) · [Humana](Humana_Trabajo_Talar.glb) |
| [Labrar](2026-12-14/labrar/report.html) | Ground contact near 0.42 s followed by a pull. | 2.667 s · Golpe 0.433 s | [Humano](Humano_Trabajo_Labrar.glb) · [Humana](Humana_Trabajo_Labrar.glb) |
| [Martillear](2026-12-14/martillear/report.html) | First contact near 0.17 s. The hand stays on the handle. | 0.867 s · Golpe 0.167 s | [Humano](Humano_Trabajo_Martillear.glb) · [Humana](Humana_Trabajo_Martillear.glb) |
| [Cargar](2026-12-14/cargar/report.html) | Alternating feet from 0.67 to 3.33 s. Retain the middle stride. | 1.267 s · +Z 0.96237 m/s | [Humano](Humano_Trabajo_Cargar.glb) · [Humana](Humana_Trabajo_Cargar.glb) |
| [Recoger](2026-12-14/recoger/report.html) | Fruit in hand at 1.00 s, release near 1.67 s. | 2.600 s | [Humano](Humano_Trabajo_Recoger.glb) · [Humana](Humana_Trabajo_Recoger.glb) |
| [Comer](2026-12-14/comer/report.html) | Spoon reaches mouth around 0.67 s. Bench height 0.45 m. | 2.433 s | [Humano](Humano_Trabajo_Comer.glb) · [Humana](Humana_Trabajo_Comer.glb) |
| [Dormir](2026-12-14/dormir/report.html) | Initial arm movement at 0.00–0.33 s excluded. Side rest with subtle breathing. | 4.200 s | [Humano](Humano_Trabajo_Dormir.glb) · [Humana](Humana_Trabajo_Dormir.glb) |

Unity 6000.7.0f1 verified 14 skinned parts and 13 seams per body. All 14 body/clip pairs measured 0.000 mm maximum opening at 13 sample times. The per-frame support and grip checks and two-loop carrying playback passed. The two prefabs have identical playback speed. Minor variations in sole and side support are below 1 cm. Final prop alignment with settlement stations needs M6b gameplay review. Check the body-model licenses before external distribution.

[First frames](Capturas.html) · [Motion source](Source/retarget.py) · [Blender work files](Source/) · [Editable bodies](../LEEME.md)

## T-013 · Hald prototype

[Codex] 14 Dec · D-075 · Prototype only. Eugenio accepts the 49 modules for assembly and gameplay tests. Final art remains open. Preserve the grid, pivots, passages and colliders. Proposed first Tripo study is the E01 shuttered window on the K1 timber wall. No order authorized.

[Modules](../../../arquitectura_hald/Review0.png) · [Defences](../../../arquitectura_hald/Review1.png) · [Editable kit](../../../arquitectura_hald/Hald.blend) · [Catalogue](../../../estructuras/LEEME.md)

49 modular prefabs with simple colliders and MV/Toon. 14 damaged variants. 147,048 triangles across all distinct modules. Shared 1024 px atlas, 2 m grid, 3 m storeys, 0.30 m walls, 55° roof. Doorways are open for navigation. First local pass, no external generation. Tests cover import, mesh dimensions, UV presence, triangles, collider counts and passage checks. Review the final assembled buildings in the settlement generator.

Cost to Codex for both lots was zero credits. The cost of the seven supplied videos is unconfirmed.
