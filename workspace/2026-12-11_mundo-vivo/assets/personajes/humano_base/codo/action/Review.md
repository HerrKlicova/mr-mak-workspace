# D-096 · Male joint playback · [Codex] 14 Dec 2026

[Short reel](EnAccion.mp4) · [34 actions](Todas.mp4) · [Neck comparison](Cuello.mp4) · [Unity source package](D096-Unity.zip) · [Claude handoff](Claude.md) · [Checksums](SHA256.txt)

Eugenio approved the revised arm study and welcomed the body study. He requested a smoother collar, verification on existing clips and a tested branch for Claude to integrate. D-096 supersedes the local D-084 label for this work. D-084 in the game refers to walls. The older technical identifiers remain for reproducibility.

## What changed

The evaluator starts from the original male rig and existing Humanoid clips. It shares bending across the arm and elbow support, restores the inner elbow and forearm contour, distributes twist toward the wrist, and fits the revised thumb and hand. It groups bind-space duplicates across modular boundaries, bridges the actual open edges, blends normals and samples neighbouring skin. The neck uses chest, cervical and head transforms. Five local smoothing passes on the combined collar boundary softened the trapezius step. At the extreme turn the longest flat run in the inspected outline disappeared. The comparison is an isolated editor study at matched framing, resampled from 840 and 900 pixels.

The 34 actions retain the imported timing and movement. They do not inherit an unrelated procedural walk cycle or a replacement swing. The editor bakes corrected surfaces and part transforms. JointPlayback follows Animator phase in a single active state, restoring the original rig while blending. An imported forearm flip during chopping reached 178.03 degrees between adjacent samples relative to the forearm. Stabilization preserved palm position and reduced the maximum across the two wrists for this clip to 18.72 degrees. The playback pass found duplicated forward travel when carrying. The component now removes the animated travel from the cached local surface so the actual actor can move independently.

## Verification

Unity 6000.7.0f1 on 3e292d3 plus the source in dc882f4. The full bake produced 34 entries and approximately 300 MB on disk including texture and templates. Use the smaller seven-job variant when only work is needed. The short and complete reels are two-camera captures from Play Mode with the Animator stepped through 1,559 phases at approximately 30 samples per second. Short loops repeat. The complete reel shows seven work clips, six Hald states and 21 other humanoid actions. Equipment for work is present. Hald equipment, furniture and the environment are omitted. Earlier Preview.mp4 is superseded.

[Measurements](play-checks.txt) · [Source clips and event markers](frames/clips.txt). All 14 body surfaces rendered at each phase with the stock skins hidden. Disabling restored the original skins. Ground penetration in two falls was corrected using the full visible mesh. Sampled walk clearance stayed within 0.05 mm of the horizontal plane. The median steady-state cost of the surface update alone was 1.35 ms per actor in the editor, p95 1.91 ms. This excludes the Animator, image capture and GPU. An additional automatic 90-tick test at 60 Hz with Animator speed 1 counted two impact callbacks through Labrar to Martillear, five fallback frames during blending and 26 checked frames of resumed playback. Both final test logs had no exceptions. The earlier indexing exception in the Unity editor startup did not recur after deferring play mode entry.

## Assessment

Ready for Claude to integrate as an opt-in close-up pilot. The settlement scene, continuous navigation, actual prop collisions, equipment, slopes, crowd performance and player build remain unverified. A visual change is possible at fallback. Cached poses cannot include arbitrary runtime IK. The spoon and bundle still merit review in the furnished scene. The female rig and other species need their own tests. The trial does not authorize replacing all settlers. Resume the T-013 Hald architecture prototype after coordination with Claude.
