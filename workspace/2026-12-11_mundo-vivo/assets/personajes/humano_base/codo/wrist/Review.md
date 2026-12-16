# D-084 · Wrist continuity · [Codex] 14 Dec 2026

[Comparison](Compare.mp4) · [Revised cycle](Wrist.mp4) · [Palm](Palm.png) · [Left wrist](Leftwrist.png) · [Previous profile](../perfil/Review.md)

Eugenio liked the profile and flagged the wrist cut and skin colour. The old bridge skipped one original vertex on the right and two on the left. Each omission left a triangular opening even when the forearm vertex gap read zero. ArmWristTrial follows the full cut boundary, blends shading normals across each wrist and uses the median nearby forearm skin colour for each hand. The trial shader removes residual atlas sampling from fully blended skin. The hands still have less painted variation than the arms.

Run ArmWristTrial.Run in the isolated Unity editor with the two ArmWristSkin files beside it and ARM_OUT pointing at frames. Inputs come from ../perfil/frames. Run check.py then edit.py here. The old and new captures use matched cameras and lighting. Across 27 samples all saved positions, joint tracks and tool vertices match. No open palm cut edges remain. All 242 joins including the grip sequence logged zero separation at output precision.

Eugenio visually approved the arms on 14 Dec. See [body studies](../body/Review.md). Neutral grip only. Free rotation, impact, production transfer and gameplay remain unverified. Next anatomical reviews are [neck and head](../neutro/Neck.mp4), then [hips, knees, ankles and feet](../neutro/Stride.mp4). Those earlier studies predate the wrist change.
