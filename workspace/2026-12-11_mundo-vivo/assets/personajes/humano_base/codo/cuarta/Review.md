# Right arm V4 · D-084 · [Codex] 14 Dec 2026

[Watch both clips and see reference timestamps](Motion.html) · [V3 versus V4](V3-V4-FullArm.mp4) · [Blender samples](V3-V4.blend) · [Measurements](frames/motion.csv)

Eugenio approved a local trial. The original character and production clips remain unchanged. Review in play is pending.

The supplied OrthoCarolina demonstration separates bending at 00:09, lateral movement at 00:25, palm rotation at 00:42 and circles at 00:55. These exercises inform the motion tests. They do not specify game limits.

- Controlled bending peaks at 47° in V3 and 16° in V4. The lateral sweep peaks at 27° and 15°. Both versions use a 150° palm turn. The isolated roll study uses progressive rotation of mesh sections along the forearm to preserve volume. The maximum adjacent forearm vertex step in that V4 test fell from 90.37 mm in a rejected setup to 4.60 mm after neutral alignment and surface correction.
- Free reach shares excess angular change between shoulder and elbow while retaining hand orientation. The elbow keeps its 5° minimum bend. The free reach can move the hand position.
- During field work and hammering the solver instead preserves the handle anchor and prop origin within 0.001 mm. This does not establish finger contact. Peak rig side angles still reach 33° and 55° respectively. Tool-specific grip and elbow paths need further work. All angles are rig projections or test inputs.
- Unity sampled 1,076 paired poses including endpoints. Blender checked 39, 43 and 34 duplicate vertex pairs across shoulder, elbow and wrist. Maximum measured separation was zero. The Blender file contains six sampled studies as shape keys. The video also includes work clips. The CPU mesh experiment and the isolated roll correction require integration and performance checks before deployment.

Reproduce with ArmV4Trial.Run in the isolated editor project, ARM_OUT set to the frames directory and both subset flags unset. Run compare.py in Blender and edit.py with Python and FFmpeg. The final capture combines jobs 1–6 from initial.log, 7/8/10 from wrist.log and 9 from Trial.log.
