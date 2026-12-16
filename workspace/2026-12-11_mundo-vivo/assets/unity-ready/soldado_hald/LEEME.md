# Hald rig test • 2026-12-13

Import Hald_Physics.unitypackage from assets/personajes/soldado_hald into a clean Unity 6 project and instantiate Assets/Hald/Hald_Physics.prefab. It contains the same script and FBX as this folder. Use one route only. Keep Optimize Game Objects off so secondary transforms are accessible. The prefab includes the motion component. Move the root in Play mode to test inertia. No Animator Controller or gameplay clips included.

For loose files, import SK_Hald_TPose.fbx as Humanoid, Create From This Model, assign Toes_L and Toes_R manually to the toe slots if missing, then attach HaldSecondaryMotion to the Animator root. Keep the rig at unit scale. The solver runs after animation, in world space with damped, angle-limited tips and simple leg capsule separation. It expects unanimated DYN_ transforms. Bind from T-pose. Limits in degrees are 26 lantern, 22 cloth, 10 pouches and skirt plates, 7 scarf. No self collision, hand collision or cloth surface simulation. Recheck knee penetration and lantern clearance during real clips. P1, physics in gameplay and MV/Toon remain for Claude. Configure glass alpha and flame emission in the target shader.

Base authoring height 1.80 m. The fitted body spans 0.022 to 1.806 m. Helmet top 1.855 m. Pivot on ground between feet. Blender -Y forward and Z up, Unity +Z forward and Y up. Unity 6000.3.28f1 batch editor verified valid Humanoid, identity root, 16 skinned meshes and 15 responsive dynamic transforms. 300 solver steps at 60 Hz with lateral displacement for 90 steps followed by rest. See unity_check.txt. No Play Mode acceptance implied.

Blender Hald_Rig.blend contains QA_Hald_Flex_30fps, frames 1–61, two seconds at 30 fps, in place. Original diagnostic poses only. No library clips used. T-pose FBX excludes the QA action. Arms include rigid glove fingers. Toe bones mapped but boots flex at ankle only. The body mask is baked on export. No new spend.

## Skeleton

Map paired suffixes L/R to Left/Right. Root, Socket and DYN_ are outside Humanoid.

| Bone | Parent | Humanoid |
|---|---|---|
| Root | — | — |
| Hips | Root | Hips |
| Spine | Hips | Spine |
| Chest | Spine | Chest |
| Neck | Chest | Neck |
| Head | Neck | Head |
| Shoulder_L | Chest | LeftShoulder |
| UpperArm_L | Shoulder_L | LeftUpperArm |
| LowerArm_L | UpperArm_L | LeftLowerArm |
| Hand_L | LowerArm_L | LeftHand |
| Shoulder_R | Chest | RightShoulder |
| UpperArm_R | Shoulder_R | RightUpperArm |
| LowerArm_R | UpperArm_R | RightLowerArm |
| Hand_R | LowerArm_R | RightHand |
| Socket_Arma_R | Hand_R | — |
| DYN_Bufanda | Chest | — |
| UpperLeg_L | Hips | LeftUpperLeg |
| LowerLeg_L | UpperLeg_L | LeftLowerLeg |
| Foot_L | LowerLeg_L | LeftFoot |
| Toes_L | Foot_L | LeftToes |
| UpperLeg_R | Hips | RightUpperLeg |
| LowerLeg_R | UpperLeg_R | RightLowerLeg |
| Foot_R | LowerLeg_R | RightFoot |
| Toes_R | Foot_R | RightToes |
| DYN_Bolsa_L | Hips | — |
| DYN_Faldon_L | DYN_Bolsa_L | — |
| DYN_Bolsa_R | Hips | — |
| DYN_Faldon_R | DYN_Bolsa_R | — |
| DYN_Farol | Hips | — |
| DYN_Tabardo_F_01 | Hips | — |
| DYN_Tabardo_F_02 | DYN_Tabardo_F_01 | — |
| DYN_Tabardo_F_03 | DYN_Tabardo_F_02 | — |
| DYN_Tabardo_L_01 | Hips | — |
| DYN_Tabardo_L_02 | DYN_Tabardo_L_01 | — |
| DYN_Tabardo_L_03 | DYN_Tabardo_L_02 | — |
| DYN_Tabardo_R_01 | Hips | — |
| DYN_Tabardo_R_02 | DYN_Tabardo_R_01 | — |
| DYN_Tabardo_R_03 | DYN_Tabardo_R_02 | — |

## Geometry

46,177 exported triangles. Each mesh has one material. Clean Blender reimport retained all 38 bones, normalized weights with at most four influences, and world bounds to five decimal places. Boundary counts below are diagnostic after a 1 µm weld on a temporary copy. Open borders and edges shared by more than two faces remain. No automatic closure of intended holes.

| Part | FBX triangles | Boundary edges | Shared by >2 | Source material |
|---|---:|---:|---:|---|
| SK_Hald_Botas_color | 3555 | 405 | 2 | tripo_mat_LOCAL-ID |
| SK_Hald_Brazos_color | 7097 | 670 | 9 | tripo_mat_LOCAL-ID |
| SK_Hald_Bufanda_color | 1697 | 105 | 0 | tripo_mat_LOCAL-ID |
| SK_Hald_Cabeza_color | 3469 | 261 | 0 | tripo_mat_LOCAL-ID |
| SK_Hald_Cinturon_color | 3166 | 245 | 31 | tripo_mat_LOCAL-ID |
| SK_Hald_Cuerpo_color | 11487 | 225 | 0 | tripo_mat_LOCAL-ID |
| SK_Hald_Piernas_color | 4911 | 193 | 6 | tripo_mat_LOCAL-ID |
| SK_Hald_Tabardo_color | 1693 | 930 | 3 | tripo_mat_LOCAL-ID |
| SK_Hald_Torso_color | 5460 | 928 | 18 | tripo_mat_LOCAL-ID |
| Flame | 188 | 0 | 0 | Fire |
| Glass | 96 | 96 | 0 | Glass |
| Hald_Frame | 1934 | 224 | 0 | tripo_7199f7e4_163f_4581_90d4_fc42054a8a6e |
| Socket | 444 | 0 | 0 | Burnished brass |
| Wax | 764 | 0 | 0 | Beeswax |
| Wick | 28 | 0 | 0 | Char |
| Waist lining | 188 | 0 | 0 | Umber leather |

## Motion capture • 2026-12-13 [Codex]

All character clips start from custom video, including idle, walk and run.
Use RGBMoCap for skeletal capture, Blender for retargeting and cleanup,
and Unity Humanoid for playback. Keep DYN_ motion procedural.

Tested RGBMoCap 856ac55 with GVHMR and CUDA on RTX 5080. Five public
dependencies verified. The historical MiniMax mage clips are technical
tests. Profile from 2.0 to 6.5 s gave one track with 120 observations.
The full frontal clip gave a shorter track with 61 observations.
Use profile first.
The 13 December setup check validated both SMPL-X and AMASS SMPL-H.
GVHMR reconstructed the 4.5-second side-view test with ground correction.
Blender reimport verified 65 source bones and animated hips and feet over
frames 1–135 at 30 fps. This is a local capture test, not a Hald clip.
FlowHMR weights and configuration are installed. Static-camera inference
was verified with the three SAM 3D Body files.
D-024 sets FlowHMR as the project default for video motion capture.
Use GVHMR as a fallback if a shot fails review.
Keep body data outside Git. Record rights before distributing clips.

## Walk QA • 2026-12-13 [Codex]

The local prototype A_Humano_Andar_GVHMR_QA.fbx is in the workspace under
assets/personajes/soldado_hald/. Keep the prototype out of release builds.
The 24 fps MiniMax profile mage test was captured with GVHMR. The far leg
was occluded. This is a reconstructed gait guided by the near ankle, hip
height, neck and hand samples around frames 89–130. The opposite step uses
a half-cycle offset and the legs use two-bone IK. No library clip used.

In Unity enable Preserve Hierarchy, Humanoid, Copy From Other with the Hald
avatar, Loop Time, root transforms baked into pose and no compression.
Play in place at 30 fps, 1.4 seconds, 0.63 m of controller travel per loop
at 0.45 m/s. Keep HaldSecondaryMotion enabled. The FBX contains no simulated
motion curves beyond rest transforms. Only the GLB and MP4 previews replay
sampled Unity dynamics. Blender source Hald_Walk_QA.blend, frames 1–43
including repeated endpoint. Run walk.py from Hald_Rig.blend to reproduce.

Verified three cycles with Playables in an isolated Unity batch editor.
All 15 secondary joints responded. Foot bone positions were stable to
0.1 mm sample resolution during planted intervals at the test speed.
Full sole contact, knee clearance through cloth, hand and lantern clearance,
P1 gameplay, commercial rights and visual approval remain open.
This is a technical comparison baseline for FlowHMR.

## Hald walk reference • 2026-12-13 [Codex]

Manual MiniMax H3 image-to-video test. Use the workspace file
assets/personajes/soldado_hald/Hald_H3_walk.png, rendered at 1536 × 1536
from Hald_Walk_QA.blend with reference_walk.py. The leading foot is the
soldier's left. The hands were separated for tracking. Target 6 seconds
at 1:1, fixed camera. Keep output resolution, duration, audio and number
of outputs identical across quotes. No generation submitted.

Use the supplied image as the first frame. The same armored soldier walks steadily in place as if on a treadmill, facing the same three-quarter direction throughout. His left foot starts forward. He transfers his weight onto it and brings the right leg through. Continue for five complete, even walking cycles in six seconds. Give him a grounded patrol gait with clear heel strikes, weight transfer, toe push-off, natural knee bends and opposite arm swing. Keep his hands clear of the belt and his head level. The red cloth and lantern sway subtly. Preserve his armor, proportions and gear. Locked camera, constant scale, neutral gray studio, one continuous shot. Keep the entire helmet, both hands and both boots in frame. No turns, pauses, cuts or camera movement.

The treadmill reference is for an in-place clip. Check the stance phase
again at controller speed after retargeting. The final stride is undecided.

## [Codex] 2026-12-13 · Hald walk comparison

Tripo reference, 768 × 768, 158 frames at 24 fps. Both RGBMoCap solves
used a fixed camera and produced 198 samples at 30 fps. On the RTX 5080,
GVHMR took 54 s and FlowHMR took 213 s including preparation, excluding
FBX export. Background rendering overlapped part of the FlowHMR run.

| Source FBX | Hip travel | Left foot median / P90 | Right foot median / P90 |
| --- | ---: | ---: | ---: |
| GVHMR | 5.05 m | 0.82 / 5.12 mm | 0.99 / 4.38 mm |
| FlowHMR | 5.48 m | 1.11 / 11.23 mm | 1.04 / 3.88 mm |

Foot values measure horizontal joint movement between adjacent samples
within 15 mm of each foot's fifth-percentile height. This proxy includes
heel rolls. The source has no measured ground truth. Forward foot peaks
agree within one sample. Eugenio selected FlowHMR for this walk. Check contacts
at controller speed before choosing the loop. At frame 49, the left ankle-to-toe axis is about 10 degrees higher in GVHMR. The rendered toe stays raised through mid-stance despite low horizontal drift.

Workspace preview at assets/personajes/soldado_hald/Hald_Tripo_compare.mp4
uses the same in-place retarget on both sides, with arm clearance and
no secondary simulation. These trials have not been tested in Unity.
The earlier Unity prototype remains unchanged. The workspace viewer now opens Hald_FlowHMR.glb by default (198 frames at 30 fps). It replays the full take without loop blending. GVHMR remains selectable for comparison.

## [Codex] 2026-12-13 · Local P1 walk review

Run Builds/HaldReview/Hald.exe on Windows. Use WASD to walk, S to face
the camera, mouse to orbit, wheel for zoom, Esc to release the pointer
and Alt+F4 to close. The original P1 scene is unchanged.

To reproduce locally with Unity 6000.7.0f1, copy HaldFlowCycle.fbx from
the workspace soldier folder into Assets/HaldLocalReview/ and select
Mundo Vivo > Hald > Build P1 walk review. Reserve that folder for generated
files. The editor script replaces its local materials and scene on rebuild.
The local clip, scene and player build are excluded from delivery.
The workspace script flow_cycle.py samples Hald_flowhmr.blend at 30 fps,
frames 43 through 83 with an eight-frame blend across the seam.

P1 controls translation. The local settings use 0.83 m/s and 1.15 m/s
with sprint, a closer camera and brighter lighting. The walk loops every
1.333 s. At rest the legs blend to bind pose. The arms hold the last pose.
The preview hides the placeholder equipment and glass mesh. No authored
idle, run, jump, dodge or combat clips are included. Secondary motion
uses the existing 15 spring bones with simple leg contacts.

Run Hald.exe -batchmode -haldQA -logFile review.log for a start/walk/stop
check and four captures. Local run measured 2.44 m travel, stopped playback
and movement on all 15 links. Inspect feet on slopes and intersections
around the hands and lantern before gameplay integration.

## [Codex] 2026-12-13 · P1 feedback for Claude

Eugenio played the ff391a6 review and liked the walk. Open request for Claude
to remove the extra forward tilt while walking. In Assets/_MV/Juego/MovimientoJugador.cs
lines 198–202, AnimarCuerpo rotates the visual parent by up to 10 degrees
based on local speed. At 0.83 / 1.15 m/s this adds about 7.2 degrees.
Check other walkers independently. Preserve the natural FlowHMR pose,
side lean, controller, rig and secondary motion. Compare side views at
start, steady walk and stop. Check turns and all 15 links after rebuilding.
No controller changes were made in this handoff.

## [Codex] 2026-12-13 · Tabard lining in Unity

Keep Editor/HaldTabardImport.cs with this package. On import it adds
inward-facing triangles only to SK_Hald_Tabardo_color in SK_Hald_TPose.fbx.
Both sides use the same UVs and weights, with reversed inside normals.
The original center-back opening remains. The FBX itself is unchanged.
Reimport the FBX after moving the package if the asset path changes and
update the path filter first. Remove this step if the source gets a lining.
The -haldQA run now includes low rear and side captures (walk2 and walk5).
