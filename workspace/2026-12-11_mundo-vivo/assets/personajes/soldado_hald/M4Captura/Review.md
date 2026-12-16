# Hald · T-006 and T-007 · 14 Dec 2026 · [Codex]

[Combat](Combate.mp4) · [Falls](Caidas.mp4) · [Editable master](Hald_M4_Captura.blend) · [Viewer](A_Humano_M4.glb) · [Unity](Unity.txt) · [Contact and seam measurements](summary.txt)

Seven owner-supplied videos, each 124 frames at 24 Hz, reconstructed locally at 30 Hz using RGBMoCap FlowHMR with fixed camera. The provider and owner spend are unconfirmed. Zero new paid jobs by Codex. Original sources and extracts in 2026-12-14. Internal use pending body-model licensing checks.

| Take | Source observation | Result |
|---|---|---|
| combo | Three accents around 0.75, 1.25 and 2.4 s, settled by 3.4 s | Golpe1–3. Separate returns reuse the captured release blended to T-005. No extra take requested. |
| bloqueo | Held from about 0.8 to 3.5 s | Entry, loop and exit |
| reaccion | First recoil near 0.4 s and second near 3 s | Front and back reactions |
| herido | Low seated rest from 1.3 to 3.3 s, standing again near 5 s | Right knee first, right knee down, left boot forward, sustained half-kneel and rise |
| finala | Forward fall around 2.5 s | Prone finish |
| finalb | Backward fall around 2.3 s | Supine finish |
| finalc | Curled collapse around 2.7 s | Occluded lower body reconstructed too high. Added a side roll and relaxed the limbs in Blender. Artistic review pending. |

## Half-kneel · a60fc45

[Three-angle replay](Herido.mp4) · [Pose](Herido.png) · [Shield and wound comparison](Revision.png) · [Boot readings](sole.txt). The two images from Eugenio supersede the double-knee pose in Archive-53200f9. [Right knee before and after](Rodilla.png). In Archive-614182b only the pointed end touched. In the revised hold, the two ends of the plate are 142 mm apart and 0.46 and 0.61 mm above the plane at mid-loop. The knee minimum remained 0.46 mm over 201 hold samples and the front boot stayed within 1.6 mm over 469 samples. Two loop cycles are shown. Keep looping until recovery is requested. Check tabard clearance on slopes. Previous edits and original sources retained.

The old block exposed up to 54.2 mm of forearm. The new block keeps the sampled arm behind the outer face by at least 32.2 mm in 318 samples. The test projects skinned arm vertices within 234 mm of the elbow onto shield triangles on a 4 mm grid. Only the outer value tests visible breakthrough. The inner envelope includes the handle. This does not certify every internal contact. Enable Read/Write on the shield in the throwaway test copy only. ReposoGuardia is a separate T-005 comparison outside the 14 clips. Its sole dipped 4.5 mm without gameplay correction. No changes to T-005.

## For Claude

14 Dec · Eugenio acknowledged the right-knee correction. Validate in P1 and the crowd before final acceptance.

[Game handoff at a60fc45](https://github.com/HerrKlicova/mundo-vivo/blob/a60fc45/Assets/unity-ready/soldado_hald/LEEME.md) · codex/m4-hald-combate · draft PR 44. No scene, generator, controller or P1 settings changed. Reimport SK_Hald_TPose with HaldFitImport v15. HaldKneelR must be present on the leg mesh. Keep HaldSecondaryMotion with the three FBXs. The editable master uses the KneelFit driver. Inspect the separate crowd bake for omitted shape weights. Use the same state and clip names, layer 0, HaldGuardia and HaldSuelo tags. Keep DYN_ simulated. Ground states assume held equipment hidden. Blend Levantarse to the real T-005 ReposoGuardia over 0.20 s. The direct switch changes left hand position by 26.65 cm. Crossfade peak left hand displacement was 9.51, 5.04 and 2.56 cm per update at 30, 60 and 120 Hz. Check the visibility change in gameplay. Do not apply a second prone rotation or cycle terminal clips through the start frame.

All 14 FBXs imported as Humanoid in Unity 6000.7.0f1. One model, no new geometry. The GLB contains 46,177 triangles including accessories from the source master, Z-up in Blender and Y-up in the exports, metre scale, root at the floor. The preview GLB contains body motion without the runtime fittings. Unity clips are in place, sampled at 100 Hz. The controller supplies travel. 1,527 samples on the isolated flat rig, lowest skinned vertex 0.46–1.59 mm above the plane. The minimum may belong to clothing or the belt. The eight standing clips had stationary ankle positions. During the revised wounded hold, ankle drift rounded to 0 mm. Both combo joins match the next clip at 0.23 s. The review movies sequence sampled Unity poses, including the three-hit cut and separate returns. These are not gameplay recordings. Ground and hand checks do not certify every finger or garment contact. Test live buffered inputs, slopes, gear visibility and distance LODs in P1 before acceptance.

Editable scripts and tracks in Source. Run build.py with Blender 5.2 on the original T005/Delivery/Hald_M4_Loops.blend. Keep fixes.json, the per-sample floor calibration derived from this rig. Recalibrate if the rig changes. CombatReview.cs.txt is a temporary editor harness for an isolated project only. Raw measurements remain in D:/MundoVivo/M4Captura/Tomas/qa. Skills used include .agents/skills/blender-game-animation, motion-reference-workflow and video-watch.
