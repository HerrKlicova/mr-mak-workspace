# D-084 · Body motion review · [Codex] 14 Dec 2026

[Complete reel](Body.mp4) · [Head and neck](Neck.mp4) · [Trunk](Torso.mp4) · [Gait](Walk.mp4) · [Foot contact](Feet.mp4)

Eugenio visually approved the [arms](../wrist/Review.md) and requested the remaining body studies. This local male human preview uses both arm corrections with the hands relaxed. No production changes or paid generations.

## Upper body

The head leads turns. The neck, chest and spine share the remaining motion. Separate nods and lateral tilt show the collar transition. The trunk rotates, bends forward and then leans sideways. A shared skin blend softens the head and torso boundary. A small contour step remains near the trapezius in the extreme turn. No eye tracking. Timing and angles are rig-specific artistic choices informed by [head and trunk coordination](https://pubmed.ncbi.nlm.nih.gov/17342475/).

## Lower body

The gait reuses the [Fukuchi et al. dataset](https://pubmed.ncbi.nlm.nih.gov/29707431/) via ../integrado/stride.py and the saved WBDS01 overground cycle. The pelvis tilt and foot pitch use selected measured curves. The mirrored half-cycle, trunk counterrotation, stride length, knee targets, toe bend and timing are adapted to the character. See [thorax and pelvis coordination](https://pubmed.ncbi.nlm.nih.gov/17669652/) and [ankle and foot rockers](https://pmc.ncbi.nlm.nih.gov/articles/PMC4994968/).

A two-bone leg solve follows the rotating sole. The first contact pass left up to 1.35 mm of clearance near toe-off. A sampled correction specific to this mesh and cycle offsets that residual. Each stance spans samples 0 to 62 of 100. At each interval stats.py follows the preceding lowest vertex and adds 11.8 mm forward travel. Summed absolute longitudinal motion was 0.170 mm right and 0.142 mm left. Lateral totals were below 0.014 mm and maximum vertical error below 0.001 mm. These are fitted results with simulated travel, not independent runtime measurements. The ruler advances 1.18 m per cycle. The walk plays at 1.2 seconds per cycle then half speed. The final detail shows all 100 samples at 30 fps. Bare feet only. No slopes, footwear, transitions or navigation controller tested.

## Reproduction

Use build.py with ../wrist/ArmWristTrial.cs and ../neutro/AnatomyTrial.cs to assemble BodyTrial.cs from motion.txt and capture.txt. Run BodyTrial.Run in the isolated Unity editor with the wrist shaders, ARM_OUT set to this frames directory and MV_PREVIEW unset. Inputs are stride.csv, right2shape.bin and leftshape.bin. Run python stats.py then python edit.py head torso walk all. The 436 poses produced 972 native views and 872 zero-gap wrist readings. [Measurements](stats.txt). Eugenio welcomed this study and requested the collar fix. See [D-096 playback](../action/Review.md) for the correction and clips. Settlement validation remains pending.
