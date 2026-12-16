# D-084 · Full right arm · V2

[Codex] 14 Dec 2026 · [V1 vs V2](V1-FullArm.mp4) · [Original vs V2](Original-FullArm.mp4) · [Editable geometry study](FullArm.blend) · [Measurements](frames/motion.csv)

The V1 comparison holds bone motion constant. The original comparison also includes the previous adjustment to the elbow direction in work clips. V2 reshapes the deltoid cap, softens the inner fold, spreads wrist rotation along the forearm and restores wrist volume under flexion. The original skeleton and source assets are unchanged.

At 0 s the character reaches and turns his wrist. At 4 s the elbow bends to 145 degrees. Field work starts at 8 s and hammering at 16 s. The last 8 s repeat the reach at half speed. Both videos are 1280 × 768 at 30 fps. Reach and flexion are controlled tests. The two work loops use the existing prefab in an isolated Unity editor scene.

Blender inspected 350 paired poses and found no separation across 39 shoulder, 43 elbow and 34 wrist vertex pairs. Unity measured less than 0.001 mm displacement of the wrist anchor against the original. The sharp shoulder contour and deep flexion crease remain visible at some angles. No performance or crowd evaluation. No rollout.

Use ArmFullTrial.cs in the Codex Unity editor directory, ARM_OUT set to the absolute frames directory, and ArmFullTrial.Run. Run compare.py in Blender 5.2 for the paired reach and flexion shape samples. Run edit.py with and without the original argument to export the videos. FullArm.blend is an untextured inspection study of the torso and right arm rather than a runtime rig.
