# D-084 · Cumulative Unity review · [Codex] 14 Dec 2026

[Arms and grip](Integrated.mp4) · [Neck and head](Neck.mp4) · [Walking](Stride.mp4)

## Arms

Eugenio rejected the previous general Blender shot. The isolated hand study had started with Humano_Modular.blend and scaled one transverse forearm axis down by up to 47%. The V5 corrections ran inside the Unity editor. The first combined preview did not include them.

ArmIntegratedTrial.cs runs the V5 deformation sequence, including the pectoral insertion, shoulder cap, elbow support, inner crease, distributed forearm roll, wrist balance and seam shading. The correction functions use side-specific bind directions and run on both arms. The left hand is a mirrored relaxed XR pose. The right uses evaluated samples from the [35.5 mm V8](../nueve/Review.md). See the [XR hand licence](../septima/reference/License.md). Both palms use temporary colours. The visible tool head was rotated around the shaft to follow the work motion. Impact and force are untested.

The first 6.9 seconds hold the arm at a single work pose to show the finger sequence. The following views replay the V5 hammer motion at normal and half speed. The prop enters as a presentation aid. The test does not simulate picking it up from a surface.

check.py compared all 27 samples before replacing the hand. The right upper arm and forearm vertices match V5 exactly, as does motion.csv. The torso now includes a left-side correction. The wrist adapter changes the distal 62 mm of the original forearm module, where the model already includes part of the palm. After fitting, all 31 wrist boundary groups per side matched at 121 samples per side. These checks cover geometric continuity. A shading line and an angular transition remain on the palm side. Refine the base of the thumb and wrist normals, check clavicle shape when relaxed and test the left fingers independently before production.

## Neck and head

AnatomyTrial.cs separates turns, nodding and side tilt. Head movement leads, then cervical motion and a small chest turn. Opposing small tilt contributions approximate coupled motion. [Head and trunk during gaze reorientation](https://pubmed.ncbi.nlm.nih.gov/17342475/) and [three-dimensional cervical rotation](https://pubmed.ncbi.nlm.nih.gov/23375147/) informed the motion. Angle allocation and timing are artistic trial settings. The two-bone neck and head cannot reproduce every vertebral segment. There is no eye tracking. The collarbone and lower neck need further silhouette work.

## Gait

Claudiane Fukuchi, Reginaldo Fukuchi and Marcos Duarte, [walking dataset v6](https://doi.org/10.6084/m9.figshare.5722711.v6), [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5922232/). gait.py retrieves selected files from WBDSascii.zip using byte ranges with CRC checks. stride.py extracts columns from WBDS01walkOCang.txt. The study uses one normalized overground gait cycle, 101 samples. The right sagittal hip, knee and ankle curves drive the trial. The left uses a half-cycle phase shift. Hip offset, pelvic sway, minimum knee flexion, arm swing and cadence were adapted to this rig. Toe extension during push-off was authored separately, informed by [multi-segment foot motion](https://pubmed.ncbi.nlm.nih.gov/42927087/). The toe channel represents all toes together. The foot mesh sets vertical root height. Foot planting, forward travel, footwear and transitions still need testing. This is an in-place study, not a population-wide motion limit.

## Reproduction

Use the isolated Unity 6000.7 editor project with the V5 shader and prefab. Run sequence.py in Blender on Hand-V8-35.blend. Copy the V5 target files into frames and use ARM_OUT pointing at that directory. Run ArmIntegratedTrial.Run and AnatomyTrial.Run separately with the supplied editor scripts. video.py and studies.py encode the views. These are local editor captures with sampled mesh data. A runtime implementation would need a rig or corrective shapes, performance checks and play-mode validation. No game prefab, main branch or production animation was replaced.
