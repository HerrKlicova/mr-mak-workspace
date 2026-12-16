# T-005 · Run 02
[Original](source.mp4) · [Overview](overview.jpg) · [Frames 44–79](stride.png) · [Prompt](../2026-12-13_run01/Run02.txt)

Candidate for FlowHMR. 768 square, 158 frames at 24 fps. Source copy verified by SHA-256. The 1.83–3.29 s sequence shows both boots above the ground around frames 47, 56, 66 and 75, with alternating arms and clear heel recovery. The far arm disappears briefly behind the torso. Image repetition over four 36-frame windows suggests 18–19 frames per full stride (roughly 152–160 steps/min). Start with frames 50–69 as matching contact candidates. Keep the whole take for reconstruction. Check wrist tracking, foot slip and loop seam after retargeting. Controller speed and Unity acceptance remain open.

## Capture pilot

FlowHMR static solve, 198 frames at 30 Hz. Full action and in-place loop in Hald_Run02.blend. Zero-based source samples 35–58, 23 intervals at 30 fps (0.767 s), six-frame seam blend. Local A_Humano_Correr.fbx only. Unity 6000.7.0f1 replayed three cycles on the original and both crowd levels, with the original avatar as source. [LOD1 preview](Hald_Run02_Unity.mp4) repeats one set of 23 distinct baked mesh captures six times. No handheld prop, secondary physics or gameplay controller in the test. Estimated source travel 3.04 m/s. Stance velocity varies, lowest sole about 2 cm below origin and highest minimum 8.7 cm above origin. Correct and validate slip and floor contact before delivery. No commercial clearance implied.

## [Codex] Arm revision

[Before left, after right](Hald_Arms_AB.mp4) · [LOD1 profile and three-quarter](Hald_Run02_v2.mp4) · [Unity checks](arms/UnityQA.txt). Use arms/retarget.py with the original rig and local parent Hald_flowhmr.json. The clavicles follow the chest and swing with the arms. The shoulder, elbow and wrist set the bend plane. Revised LOD skinning is included in this comparison. Three loops passed per model in isolation. Some elbow compression and foot drift remain. No clearance for distribution.
