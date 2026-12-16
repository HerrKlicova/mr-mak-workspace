# Right arm V5 · D-084 · [Codex] 14 Dec 2026

[All seven comparisons](../cuarta/Motion.html) · [Hammer](V4-V5-FullArm.mp4) · [Joins](V5-Joins-FullArm.mp4) · [Blender geometry](V4-V5.blend)

The right hand moves 40 mm towards the handle end and keeps a fixed orientation relative to the hammer. The new arc follows shoulder rotation and elbow flexion. Frame 5 of the 26-frame cycle preserves the sampled centre of the striking face, with an adjusted horizontal heading. The trial uses a geometric target and has no collision surface.

- Lateral wrist projection peaks at 55.34° in V4. The V5 test holds it at 13°. Elbow bend ranges from 93.69° to 133.25°. Rig settings apply to this clip only.
- Unity measured less than 0.001 mm of handle anchor drift over 27 samples including the loop endpoint. Finger contact remains approximate. The motion uses the existing Handle blend shape.
- All 13 module joins share positions and normals in the revised pass. Additional smoothing covers split vertices on body UV borders. A local MV/Toon variant blends sampled colour and brush intensity near the edges. This softens some skin detail. A faint line remains on the forearm. The Blender comparison checks the right shoulder, elbow and wrist with 39, 43 and 34 matching pairs. Maximum positional gap was zero for both versions.
- The second video keeps both panes on the V5 motion. The first tracks the wrist, followed by chest and shoulders, then a full-body view. Lower-body joints were checked in this hammer loop only.
- This is an isolated editor study with CPU sampling. No runtime integration, visual acceptance or performance claim. The Blender file contains sampled right arm and torso geometry. The hammer is in the Unity capture.

## Next phase

The current Humano_QA.json lists hand bones but no finger chains. The four images from Eugenio describe segment pivots, relaxed curl, tendon paths and the bones of the hand. Inspect the existing mesh before placing finger chains. Check individual flexion limits, coupled motion, thumb opposition, a relaxed pose and handle contact. Pending implementation.

## Reproduction

The initial V4 capture supplies the data files under frames. Run motion.py with solve.py to reconstruct the targets. Place ArmV5Trial.cs and both ArmV5Skin files in the isolated humano_base Editor folder. Set ARM_OUT to this frames folder and run ArmV5Trial.Run. Run compare.py in Blender and edit.py twice, once without arguments and once with the seam argument. The motion CSV reports rig projections. The legacy shift and delta columns refer to the earlier elbow adjustment. Use the CHECK rows of Trial.log for the new grip.
