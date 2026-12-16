# T-010 · [Codex] 15 Dec 2026

[Battle on main](Batalla.mp4) · [Grip details](Manos.jpg) · [Shared poses and test setup](https://github.com/HerrKlicova/mundo-vivo/blob/33ee343/docs/T010-Aunari.md)

D-154 and D-057. Windows standalone built from a443e33, Unity 6000.7.0f1. Final remote 33ee343 changes only the Claude handoff. Source/Battle contains raw counts, pose checks and the video overlay. Frame 1 starts the 30 fps sequence. The counter excludes fallen and routing units. The seed 17 infantry encounter resolved at 24.75 seconds. Aunari lost five dead, three wounded and eight routed. Hald lost one dead and six wounded. Both use P1 kit with a colour adjustment to the southern shield. The scenario and camera are specific to the bank. This does not select campaign cultures or replace the baked crowd. Earlier review notes below reflect earlier revisions.

[Compare the finish](index.html) · [Packed master](Aunari.blend) · [PR 93](https://github.com/HerrKlicova/mundo-vivo/pull/93)

Originals follow the 01–12 order in the brief. The pouch is the Blender FBX export of the same P2 model because its GLB export stalled. One variant returned per generation. No generation retries. Each original included a 4096 px color image. File numbers match the spec in Source/fit.py. Source files are the local Blender and Node working scripts. To reproduce locally, work in a scratch directory with the source files and originals together, run decode.cjs per GLB number, then convert.py for the pouch, paint.py with numbers 1 through 12, fit.py, and runtime.py and vial.py against the resulting master. Paths to the Hald checkout and vial are local dependencies. Keep private job records outside the repository.

Each surface uses an individually adjusted color and roughness pass with local contrast, grain and edge treatments. The finish is scripted in Blender and reviewed visually. The 4K master contains the fitted meshes, mirrored parts and Hald armature. It excludes hidden body geometry. The Unity version uses MV/Toon with 2K color maps. LOD1 and LOD2 use a single 2K atlas each, shared between both levels.

Unity 6000.7.0f1 validated 32 Hald Humanoid clips at three samples on each of three prefabs. Full skinned triangle count 45,068 including liquid, plus rigid vial parts. Crowd 15,250 and 5,795. Walk and run stills use baked evaluated geometry. Do not infer live secondary motion from them. Open gloves have no independent finger controls. Inspect the waist, skirt, cuffs and vial during transitions. Check dynamic surfaces, body coverage, equipment, crowd switching and cost in battle before acceptance. Claude owns integration and review.

[Codex] 15 Dec · D-154 · e99bd54. V1 preserves the previous fit. The helmet and wrap were uniformly reduced by 13.5%. Vial scale is 1.93 at the belt ring in Blender and Unity. The standalone vial retains its native units. All three prefabs passed the same 32-clip checks again. Live movement remains pending.

[Codex] 15 Dec · D-154 · 0dd4818. [Play Mode video](Aunari.mp4) · 12 s at 30 fps. Matched the cuff center and radius to each boot, retained the overlap and checked front and side views. Hald_Locomocion at 0.83 and 3.05 m/s with a smooth transition. AunariAmber and HaldSecondaryMotion active. Angular deviation from rest peaked at 2.95 and 8.57 degrees outside the transition. The capture uses expanded culling bounds for two cameras. Original bounds can hide gloves on the detail camera. Source/motion.csv records 360 samples. The older stills from Unity predate the cuff revision. An editor search indexing exception did not interrupt recording.

## [Codex] 15 Dec · D-154 · PR 93 · e7335f0

[Unity Play Mode video](Anilla.mp4) · [Short fitting](Stud.png) · [Long fitting](LongD.png). These supersede the prior motion test and stills. Retained the V3 fit for comparison. Brass D-ring projection changes from 52.35 to 39.26 mm. The pin is 10 mm closer to the torso. Leather loop and rivet references from [Pera Peris](https://www.peraperis.com/en/Belt-Accessories-15/Leather-straps/Ring-holder-2.html) and [Beaver Bushcraft](https://www.beaverbushcraft.co.uk/ourshop/cat_753886-LEATHER-Utility-Belt-Loops.html). The original 512 px texture includes stitching, rubbed edges, grain and tarnish. Source/hanger.py supplies the mount and belt fit.

The 14 s capture at 30 fps includes normal walking, running and stopping. The full model uses a damped pendulum in world space with approximate contact stops and liquid response. The transformed eye anchor stayed within 0.002 mm of the pivot in the recorded sequence. This does not measure mesh intersection. Source/motion.csv records 420 frames. Shoulder and pouch clearance, crowd transitions and extreme poses still need battle review. Latest skinned triangles 45,068, 15,251 and 5,794 plus rigid hardware on the close model only.

[Codex] 15 Dec · D-154 · f37d038. [Previous Play Mode review](Presilla.mp4) supersedes Anilla.mp4. The full belt includes the folded keeper and through-rivets as a second material on one skinned mesh. Across 420 frames the maximum displacement of any baked belt or keeper vertex relative to the anchor frame was 0.00123 mm. Full skinned triangle count 46,696. The earlier separate support is unused. V4 contains the previous comparison.

[Codex] 15 Dec · D-154 · e76a9d5. [Walk and run](Pasador.mp4). Capture after UpdateAllSkinnedMeshes to avoid mixing poses. Source/motion.csv measures the projected clearance of the lower bar inside the two 12-sided bore edges using the baked keeper and the imported eye vertices. Minimum 0.0739 mm in 420 frames at 30 fps. Peak tilt 47.24 degrees during braking. Presilla.csv is the earlier belt-only check. The thigh stop is approximate. Test extreme poses in battle. The Unity editor search index reported an unrelated exception during capture.
## [Codex] D-154 · Combat · PR 93 bee6578

[20 seconds in Play Mode](Combate.mp4). Isolated P1 player with simulated input and the original controller. No opponents. Seven attacks, two blocks, two dodges and turns. Captive eye minimum projected clearance 0.0658 mm, peak swing 61.65 degrees. The first run exposed thigh clipping and false teleport resets during dodges. The final run moves the vial toward the slit under deep flexion. Shield and hand occlude parts of the close view. The garment stops remain approximations. No obvious helmet, shoulder or boot separation in reviewed poses. Check other equipment and opponents during integration.

At 6.4 s the camera uses 4.5 m and 60 degrees. At 14 s a separate unarmed walking test switches three synchronized prefabs at 9 and 16 m in both directions. Small hardware disappears at distance. Keep equipment continuity in the live implementation.

Source/Combat contains the two temporary editor scripts (use one at a time as AunariFilm.cs, AunariFilm.Run, batch with graphics), motion, LOD and timing logs. Unity Editor search indexing emitted an unrelated exception. Capture reached 600 frames. RTX 5080, 1600 × 900, one synchronous readback per frame, 28 warmup and 80 timed frames per case. Median / p95 milliseconds in CSV scenario order 0 to 4.

|Actors|Model|Median|p95|
|---|---|---|---|
|1|Full|5.21|6.02|
|16|Full|8.39|9.52|
|16|LOD1|5.59|7.47|
|16|LOD2|5.59|6.63|
|64|LOD2|5.99|6.86|

These figures include editor overhead. No settlement, AI or live battle. A separate generic pendulum worked without the character and reset on disable. See HangingAccessory in the PR.