# [Codex] Hald · 15 Dec 2026 · D-153

Historical comparison. Superseded by [D-155 player integration](../Contact155/Production/README.md). Both PRs merged on 15 Dec 2026. Details below describe the earlier preview.

[T-008](T008.mp4) · [T-009](T009.mp4) · [Before](Before.txt) · [After](After.txt) · [Means](metrics.txt)

The columns show original footage, old and new Unity front, then old and new profile. Unity Editor 6000.7.0f1 sampled Hald_Physics at 30 Hz, with two sleeve supports fitted after secondary motion. Views sampled every other frame. Source time precedes the loop blends. Props hidden to inspect posture. Source perspective differs from the orthographic views.

The same T005 master supplies the unchanged Humanoid skeleton. The sleeve helpers are generated at import and follow the pose, with no animation tracks. Rebuilt all 11 clips from the original six JSON captures using transfer.py. Checked 18 SHA-256 hashes including original videos and FlowHMR FBX files. Original import metadata matches. Per-take offsets remove estimated sagittal bias. Helmet turn is an artistic correction matched to the footage, not measured eye tracking. Arm motion remains visibly different from the reference.

Metrics columns in degrees except the last (metres), before and after, use pelvis to neck, pelvis to spine, spine to neck, head yaw, head elevation and mean shoulder height above pelvis. End is the largest difference in these recorded values at loop boundaries. Six loops close at displayed precision. Event at 4/30 s retained. Editor sampling does not validate live equipment, formation controller, terrain, hand contacts, foot clearance or transitions. Recheck those with PR 91 scripts and the actual player before release.
