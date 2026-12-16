# D-084 · Right hand reference · [Codex] 14 Dec 2026

[Playback](Hand-Reference.mp4) · [Blender](Hand-Reference.blend) · [All studies](../cuarta/Motion.html)

Eugenio rejected V6. In the orbit review the first web pinches, the thumb base loses volume and the fingertip has a notch. A fresh mesh and altered joint frame still produced a poor silhouette and brief handle intersections. Hand-V7.blend is a failed intermediate experiment.

The alternative uses [Godot XR Tools hand assets](https://github.com/GodotVR/godot-xr-tools/tree/6c6189bdfcdf855052ef1aeb9f3e0ec4c7a7eb60/addons/godot-xr-tools/hands/blend). The [model licence](reference/License.md) is CC0, credited to Miodrag Sejic. The [repository licence](reference/LICENSE) is included separately. Local source files are [hand](reference/hand_r.blend) and [poses](reference/animations_hand_r.blend).

Blender loaded 26 bones. The right thumb chain runs from Wrist_R through Thumb_Metacarpal_R, Thumb_Proximal_R, Thumb_Distal_R and Thumb_Tip_R. The tip marks the endpoint. The original Default pose, Grip and Grip Shaft are single-frame actions. Codex interpolated them, lit the mesh and projected the evaluated bones over the second view. The camera orbits through 360 degrees during the hold. This is a separate reference. It has not been fitted to the human wrist or hammer, and the repository add-ons were not installed.
