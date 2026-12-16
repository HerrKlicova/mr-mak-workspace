# [Codex] T-011 · Carpal cut and injury placeholders

15 Dec 2026 · D-043 / D-096 / D-098 · [PR 84](https://github.com/HerrKlicova/mundo-vivo/pull/84) · codex/t011-heridas 9c36f4a. Eugenio confirmed provisional art and a wrist cut at the carpus. Future Tripo assets are outside this delivery.

| T-012 | Blender | GLB preview | Unity wrist | Face | Brass grip |
| --- | --- | --- | --- | --- | --- |
| Humano | [Master](Humano.blend) | [Recovery](HumanoRecovery.glb) · [Hands](HumanoHands.glb) | [Carpus](UnityHumanoCarpus.png) | [Face](UnityHumanoFace.png) | [Pose](UnityHumanoPose.png) |
| Humana | [Master](Humana.blend) | [Recovery](HumanaRecovery.glb) · [Hands](HumanaHands.glb) | [Carpus](UnityHumanaCarpus.png) | [Face](UnityHumanaFace.png) | [Pose](UnityHumanaPose.png) |

[Blender source](build.py) · [UV masks](masks.py) · [Checks](verification.txt). Run Blender 5.2 in background with build.py and pass the Unity humano_base folder after --. Then run masks.py with the same folder using Python, numpy and Pillow. Use BuildWork.Build and CheckWounds.Check in an isolated editor. View11.cs is the optional local capture helper. Pose images show BakeMesh output at the sampled Animator state. Static GLBs show design variants. Runtime visibility is controlled by CuerpoVisible.

The stock Hand pivot is 74 mm beyond the narrow wrist. A separate weighted forearm ends at absolute bind X 0.750 m with an 11.11 mm closure. The original remains intact. Both sides cover ten parts per body. Grip shapes, event timing and sockets stay unchanged. Read the triangle table and naming contract in the game humano_base/LEEME.md.

Unity checked hand loss, parent loss, dressings, the four requested prostheses, scars and restoration with in-memory character data. Nine phases of seven controller states for each body, maximum measured seam separation 0.00012 mm. Hammer and work checks passed. Inspect overlays and elbow deformation during integration. The live settlement must call Aplicar with its character. No separate T-012 crowd prefab. Rebuild joint surfaces after merging because the eyes are separate. The cached healthy surface is excluded for marked characters. Claude owns integration and acceptance.
