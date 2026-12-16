# D-084 · V8 diameter study · [Codex] 14 Dec 2026

[Grip comparison](Grip-46-35.mp4) · [Upper body](Full-Arm.mp4) · [Hand rig](Hand-V8-35.blend) · [Arm rig](Arm-35.blend) · [Hand poses](Right-Hand-35.json) · [Source and licence](../septima/Review.md)

Eugenio requested a smaller shaft trial after reviewing V8. The game prop stays unchanged. Both close-ups use the same camera and the same XR-based hand, with finger poses fitted separately to the two diameters. The 35.5 mm trial closes the four fingers before the thumb crosses the tip of the index. Pause around 4.2 seconds to compare with the horizontal reference. The orbit exposes the other side of the grip.

## Hand checks

The closest sampled thumb vertex is 0.305 mm from the index skin at the held pose. The two surfaces nearly meet. The thumb overlaps the end of the index in projection. The thumb sits over the finger with about 2.1 mm clearance to the wood. Nearest distances to the tool for index, middle, ring and little fingers are 0.73, 0.32, 0.20 and 0.45 mm.

The isolated Blender trial checks 274 integer frames for nonadjacent skin triangle crossings, excluding inset nail plates. The tool test includes nails from frame 100. A separate pass checks the sampled comparison frames for intersections between digits including nails and with the prop. No crossings detected in the reduced shaft trial. These checks do not model pressure or imply continuous collision detection.

## Arm checks

The 390-frame Blender study brings the shoulder, elbow, wrist and fingers into one movement. The left arm uses a mirrored relaxed hand with fixed finger pose. The right hand closes, releases, takes the presented tool and performs two practice strokes in the air. The approach is staged. No physical pickup, impact or runtime simulation. The elbow bends 12–104 degrees. The wrist angle between forearm and hand stays within 7 degrees. The handle anchor shifts less than 0.001 mm in hand space from frame 150 onward. No tool intersections with the evaluated body mesh were detected during presentation or hold. The head is a separate mesh. Trial materials and local Blender smoothing are used. Visual approval, Unity transfer and other races remain open.

## Reproduction

Use cross.py with NumPy and SciPy, then build.py in Blender 5.2 factory startup. The sibling octava, septima and sexta directories supply the XR rig data and scene sources. Run verify.py, subframes.py, library.py and arm.py on Hand-V8-35.blend. Pass -- --all to arm.py to save Arm-35.blend. Use fullcheck.py on that file. Render fullmovie.py with -- --all at 30 fps. Run grip.py on each V8 hand scene, then encode.py for the comparison.
