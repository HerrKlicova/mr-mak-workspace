# Right elbow trial · D-084

[Codex] 14 Dec 2026 · [Video](RightArm.mp4) · [120°](Compare.png) · [Blender geometry](RightArm.blend) · [Samples](frames/motion.csv)

The left pane uses the original male Unity prefab and the right pane uses an experimental deformation after skinning. The camera, pose sampling time, shader and lighting match within each pair. The controlled motion uses the same bone transforms. 0–4 s shows a 0–145° sweep and 15.47–23.47 s replays it at half speed. The field work and hammering sections also rotate the elbow around the shoulder–wrist line to bring it closer to the body while preserving wrist orientation and position.

The trial changes the inside fold, outer elbow profile and muscle volume with the bend angle. It retains the original topology, weights and skeleton. Coincident boundary vertices use shared corrected positions. Blender measured 43 matching pairs with zero gap over 121 controlled samples. The maximum measured wrist displacement across work poses was 0.000267 mm. The elbow moved up to 87.6 mm. The field loop begins with its equivalent endpoint sample to avoid a missing body during Unity capture initialization.

This is an isolated editor study using CPU mesh snapshots. The high-flexion crease is still sharp. No runtime optimization, crowd bake, clothing, shoulder or wrist redesign. Before rollout, transfer approved shapes to a reusable rig and check all work clips.

Reproduce with ArmTrial.cs under the Codex Unity worktree's humano_base/Editor folder and ARM_OUT set to the absolute frames directory. Run ArmTrial.Run in Unity 6000.7.0f1. Run compare.py in Blender 5.2 for the untextured paired arm shapes, then edit.py with FFmpeg for the side-by-side video. The Blender file contains sampled shapes for inspection, not a replacement rig.
