# D-084 · Neutral grip and wrist review · [Codex] 14 Dec 2026

[Neutral motion](Neutral.mp4) · [Elbow and left wrist](Details.mp4) · [Previous vs revised](Comparison.mp4) · [Neck](Neck.mp4) · [Gait](Stride.mp4)

The previous hammer pose turned the palm upward. Its local palm normal reached 82.4 degrees above horizontal near the low point. Eugenio requested a neutral grip and reported a hollow below the right biceps and a protruding left wrist. Both forearms now transition into the XR hand with a continuous taper in the local forearm frame. The right inner elbow and proximal forearm have additional volume. The 35.5 mm grip and the source head orientation are used. The left hand remains relaxed.

ArmIntegratedTrial.cs uses the V5 deformation sequence with a new shoulder, elbow and wrist trajectory. The flexion plane guides the forearm and hand together. This neutral pose test uses a single forearm bone with support and mesh corrections. There are no independent radius and ulna bones. It does not validate free pronation and supination or the old tool impact point. The prop is presented to the hand in a held pose. The work cycle starts at 6.9 seconds. The high-flexion crease and a shading change near the palm remain visible.

qa.py measures the final mesh after the hand adapter. The local palm normal remained horizontal within 0.001 degrees across 27 samples. The forearm profile was measured at 10 mm intervals. bothcheck.py checks the wrist joins, right upper arm against forearm, right distal forearm folds and grip against the hammer. The reported distances apply to this editor study, without a contact or pressure simulation.

The rejected anatomy captures left the source right upper arm, forearm, hand and torso active alongside the corrected renderers. AnatomyTrial.cs disables source skins and aborts if a source skin becomes active again. The neck and gait studies were recaptured with the bilateral contour correction. [References and limitations for the gait and neck studies](../integrado/Review.md). No runtime rig, gameplay prefab, or production animation was changed.

The Unity editor scripts use the existing V5 shader. Source frames and stride.csv are staged under frames. Run ArmIntegratedTrial.Run and AnatomyTrial.Run separately with ARM_OUT set to that directory. The checked-in-place editor scripts are mirrored here. edit.py and studies.py encode the review videos. Comparison.mp4 also uses the previous integrated captures.
