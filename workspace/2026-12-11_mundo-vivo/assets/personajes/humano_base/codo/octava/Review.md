# D-084 · Human right hand V8 · [Codex] 14 Dec 2026

[Comparison](V6-V8.mp4) · [V8](Hand-V8.mp4) · [Editable rig](Hand-V8.blend) · [Pose data](Right-Hand.json) · [CC0 hand licence](../septima/reference/License.md)

Eugenio approved adapting the XR Tools trial to the male human. The right arm remains isolated in Blender. Production meshes, animation clips and Unity files were left untouched. The hand asset by Miodrag Sejic is CC0. The game character and tool remain separate project assets.

## What to inspect

Watch the thumb follow the fingers into the fist, then open around the shaft. Check the first web, nail angle and wrist during the final orbit. The V6 trial reduced the handle to 35.5 mm. V8 uses the full 46 mm Martillo FBX. Camera framing follows each model. V8 uses temporary skin and nail colours. This comparison varies both the anatomy and the prop diameter.

## Reuse

The XR wrist attaches under Hand_R. All 26 XR bones, including end markers, retain their source rest axes under a shared transform. The right arm and hand are bridged in one trial surface. The original modular hand is hidden. Keep the rig, wrist weights and animated Fist folds modifier together. Right-Hand.json stores rest frames, parents, bone lengths and local quaternion samples at 30 fps in bones insertion order. Hammer matrices are relative to Hand_R. The four pose markers are 1, 54, 113 and 190. The values describe this clip and do not enforce anatomical limits on new clips.

For another body, map the wrist, rescale lengths, rebuild the junction and refit the shaft against the posed mesh. Repeat the checks before reuse. No other race has been tested. Blender smoothing needs a baked equivalent for Unity. Rigify controls are absent on this custom rig. No add-on is required.

## Reproduction and checks

Use extract.py on ../septima/Hand-Reference.blend, then solve.py and tuned.py with NumPy and SciPy. Run build.py with Blender 5.2 in factory startup mode. It reuses the V6 scene setup and the project source model. Run verify.py and library.py on Hand-V8.blend. Render movie.py with --all on V6 and V8, then run encode.py with FFmpeg. The final 120 frames orbit the held pose after the 274-frame clip.

The evaluated skin had zero nonadjacent triangle intersections in 274 frames. This test excludes the five inset nail plates. The tool test includes nails and covers approach through hold, frames 100–274. Zero intersections. Closest sampled vertex distances at frame 190 were 0.49 mm thumb, 0.42 index, 0.39 middle, 0.55 ring and 0.91 little. The relative hammer transform and joint samples stay fixed from 190 to 274. These are geometric checks. Contact pressure, sub-frame collisions, dynamic grip, final textures and gameplay remain unverified.
