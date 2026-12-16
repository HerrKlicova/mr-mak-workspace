# D-084 · Forearm and thumb profile · [Codex] 14 Dec 2026

[Comparison](Compare.mp4) · [Full sequence](Profile.mp4) · [Previous neutral rig](../neutro/Review.md)

Eugenio liked the existing motion and requested a curved forearm and more thumb relief. [Radial muscle group](https://www.kenhub.com/en/library/anatomy/radial-muscles-of-the-forearm) and [brachioradialis](https://www.kenhub.com/en/library/anatomy/brachioradialis-muscle) guided a broader proximal mass and a diminishing ridge toward the wrist. The [thenar muscles](https://www.kenhub.com/en/library/anatomy/the-thenar-muscles) informed the palm pad. A separate relief follows the thumb MCP and its proximal phalanx. All dimensions below describe this mesh.

In right arm sample 5 the radial outline 100, 130, 160, 190 and 220 mm from the elbow measures 58, 51, 45, 40 and 37 mm from the forearm axis. Previously it measured 51, 40, 37, 38 and 37 mm. Peak thumb surface change at grip is 7.9 mm. A stronger trial added one self-intersection during closure and was discarded.

Use the saved neutral XR samples and targets. Run landmark.py in Blender with ../nueve/Hand-V8-35.blend. It verifies sample order and writes the two hand variants using evaluated joint positions and skin weights. Run sculpt.py to derive ArmProfileTrial.cs from the corrected neutral evaluator. Run ArmProfileTrial.Run in the isolated Unity editor with ARM_OUT pointing at frames. Run edit.py to encode the matched clips.

contact.py compared 95 poses including entry of the visible prop with the neutral hand. No additional self-crossings or tool crossings were detected. compare.py checked 27 matching joint samples, the upper arm, tool mesh and preserved forearm ends. qa.py and contour.py sampled sections. Unity reported zero wrist separation at its logged precision. The palm shading line is still visible in close-up. The tool is presented to the hand. Free forearm rotation, impact, runtime and other races remain untested. Local editor review only.
