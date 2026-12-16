# Right hand and thumb · V6

[Codex] 14 Dec 2026 · D-084 · Local Blender study pending review

[Full motion](Right-Hand-V6.mp4) · [Horizontal grip](Thumb-Grip.mp4) · [Initial and revised thumb](Thumb-Comparison.mp4) · [Blender source](Hand-V6.blend) · [Gallery](../cuarta/Motion.html)

## What to look for

The relaxed hand progressively curls from index to little finger. The four fingers close first, followed by the thumb. The fist then reopens to receive the handle. The thumb turns at the base, bends at the knuckle and closes over the index. The close view follows the horizontal orientation in Eugenio's last reference. The loose hammer moves into the hand for this isolated pose study.

The trial uses a 35.5 mm wooden handle, down from 46 mm. The V5 clip and the original Unity prop are unchanged. The V6 film uses a studio lighting setup in Blender. It does not show a runtime Unity rig or a finished hammering cycle.

## Rig and checks

The copy joins the right upper arm, forearm and hand at the seams. The fingers use 19 additional bones, with four metacarpals and three phalanges per long finger, plus three bones for the thumb. The thumb base defines the opposition plane. The next two joints hinge within it. Added support rings shape the folds. Surface smoothing and rest-space colour accents soften skin transitions and define the nails.

Angles below are measured between model bone directions. The original demonstration and supplied photos were visual guides. These settings are provisional.

| Pose | Thumb knuckle | Thumb tip |
| --- | ---: | ---: |
| Relaxed | 14.6° | 17.4° |
| Fist | 35.7° | 57.6° |
| Grip | 32.4° | 61.1° |

The mesh test checks hand self-intersections and intersections with the actual hammer triangles at 30 fps. It also measures the shortest sampled thumb-tip distance to the index surface. In the closed fist that distance is about 0.66 mm. During the handle hold it is about 0.40 mm. This is a visual approximation of contact without a physical pressure simulation. Inter-frame collisions are not tested.

## Reuse

Open the packed Blender file and scrub frames 1–274. The hold starts at frame 190. The editable pose and proportion data are in [hand.json](hand.json). The measured joint angles are in [angles.csv](angles.csv). The source mesh, joint positions, skin weights and prop dimensions are specific to this human. Retargeting, runtime performance, left-hand symmetry and other races are unverified.

The build script reads the existing Humano_Modular.blend and the local hammer copy. It replaces the grip shape on the isolated right hand only. Run Blender with build.py and pass --qa after the argument separator for the geometry checks. The QA script reports intersections with COLLIDE and WOOD. HIT is a sample of the radial clearance to a cylinder. Use the actual triangle result to check the moving prop.
