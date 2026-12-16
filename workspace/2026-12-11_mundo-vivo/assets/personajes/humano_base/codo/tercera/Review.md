# D-084 · Right arm V3

[Codex] 14 Dec 2026 · [Synchronized Unity comparison](V2-V3-FullArm.mp4) · [Blender geometry](V2-V3.blend) · [Motion data](frames/motion.csv)

The left side uses V2. All 350 previously captured mesh samples matched V2 byte for byte. The right side adds localized surface and normal smoothing across the front deltoid and pectoral insertion, a pose-driven inner fold at deep flexion, and a one-sided soft extension stop for the controlled trials. The selected minimum bend of 5 degrees is a visual experiment. It eases in below 10 degrees. Work poses already exceed that minimum.

The video begins with a reach. At 4 s the camera isolates the shoulder, at 8 s the hammering loop shows it under load, and at 10.6 s a side view shows the stop. At 15.6 s the camera isolates flexion up to 145 degrees. A slow replay and a two-handed work sample follow.

Unity 6000.7.0f1 completed the isolated editor test. Maximum wrist shift was 0.531 mm on free extension and under 0.001 mm in work loops. Blender checked 592 paired samples and found zero gaps across 39 shoulder, 43 elbow and 34 wrist vertex pairs. The axilla remains angular at some elevations. No changes to production prefabs, other characters or live animation controllers.

Run ArmV3Trial.Run with ARM_OUT set to the absolute frames directory, then compare.py in Blender and edit.py with FFmpeg. The editable Blender file contains paired untextured samples for reach, flexion and extension. Visual acceptance pending.
