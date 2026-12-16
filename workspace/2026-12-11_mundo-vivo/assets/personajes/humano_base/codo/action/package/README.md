# D-096 · Human joint playback · [Codex] · 14 Dec 2026

This opt-in package is for PF_Humano_Trabajos. D084 in the Unity menu, file names and QA entry point is the original local prototype label. The shared decision is D-096. The existing worker prefab and Animator controller remain unchanged.

## Generate the variant

Use Unity 6000.7.0f1 with Git LFS objects present. In the editor, choose **MV / Personajes / D084 / Bake work clips** for the seven work actions. **Bake full library** also samples the compatible Hald and Humano clips present in the checkout. The command creates Generated/PF_Humano_D084.prefab plus local binary caches, two materials and a skin texture. The output folder is ignored. Keep its .meta files with it when moving an existing bake aside. A second bake refuses to overwrite an existing folder. Use a fresh checkout for a clean comparison.

The batch entry points are MV.Personajes.EditorTools.BakeJointSamples.Work and MV.Personajes.EditorTools.BakeJointSamples.Full. Run with -batchmode -quit -projectPath and -executeMethod. The editor needs the male base rig, its exact modular meshes, the original work sockets and the skin albedo. Regenerate after edits to any of these, the skeleton, shader, clips or timing. References to the generated variant require the same generated GUIDs. Package the generated assets with a scene that references them, or generate and wire the scene in the same build process. Do not commit scene references into a checkout that lacks their targets.

## Playback contract

Keep the existing single-layer Animator, HumanWorkPose and WorkEquipment. JointPlayback runs after both. It recognizes the actual clip object and normalized phase and evaluates a local-space surface cache. It does not own actor translation, navigation, simulation, speed, damage or animation events. For work impacts the original Golpe markers are Talar 1.466667 s, Labrar 0.433333 s and Martillear 0.166667 s. Cargar has authored root travel. Choose one travel authority. Do not also advance its root if navigation owns movement.

Each frame stores actor or part-local positions at 0.1 mm resolution and packed normals. Head and hand interiors use rigid transforms where possible. Mesh boundaries, forearm and torso deformation, the thumb, and committed grip points are evaluated during generation. The trial regularizes the lower-arm orientation relative to the palm for two imported poses while preserving the wrist location. The walking clearance adjustment lifts rendered surfaces only. It does not plant a foot in world space.

Unsupported states, multilayer controllers, crossfades and blends restore the original skinned surfaces. Disabling restores the original renderers and held prop transform. Visual changes can be visible during fallback. Manual mode requires the caller to drive Sample and Restore. Do not combine with another surface replacement. The work equipment continues to own the objects. Hald actions demonstrate bare-body retargeting without Hald equipment.

## Verification and limits

For the isolated editor Play Mode check set ARM_OUT to an empty output directory and run Unity with -batchmode -projectPath and -executeMethod D084Run.Begin **without -quit**. A batch-only test controller is created under Generated. START_CLIP and END_CLIP optionally restrict the inclusive index range. The probe steps the real Animator at known phases, records two views and timings, checks the visible surfaces, tests fallback and exits Unity. The frame-timed probe deliberately does not assert event dispatch, navigation or autonomous playback. Its camera and test controller do not modify an authored scene.

This is a close-up evaluation path. Full-library storage is substantial. Profile clip changes, material variants, steady-state CPU, loading, GC and memory before enabling on multiple actors. Check transitions and event delivery in the receiving controller, slope support, prop contact, footwear, held items and normal gameplay distance. The surface cache describes these authored poses and will not reflect extra IK or new skeletal layers. The female rig, other races and crowd LODs are outside the bake.

The hand samples in Editor/Data are adapted from Godot XR Tools, hand model by Miodrag Sejic, CC0. See Editor/Data/License.md and https://github.com/GodotVR/godot-xr-tools/tree/6c6189bdfcdf855052ef1aeb9f3e0ec4c7a7eb60/addons/godot-xr-tools/hands/blend . The base body and animation sources retain their own rights and distribution checks.
