# Hald shuttered window · T-013 · D-075

[Codex] 14 Dec 2026. Eugenio approved the revised window and ironwork. M6b review pending. [Reference](../../estructuras/E01_hald_ventana_ref02.png) · [Unity video](Ventana-Hald.mp4) · [Animated GLB](ARQ_Hald_Ventana_Madera.glb) · [Blender master](Ventana.blend)

[Before](Unity-1.png) · [Closed](Unity0.png) · [Moving](Unity90.png) · [Open](Unity180.png)

Smart Mesh P2 returned one static mesh, 9,316 triangles. Blender separated the frame, boards, rings and straps into a frame and two movable leaves. Added edge relief, stops and backing. The assembly uses 11,572 triangles, a shared 2K color texture and a 256 × 512 forged iron texture. The modified wall adds 832 triangles and uses the existing atlas. Retain as a close view asset pending a distance LOD and settlement profiling.

Unity 6000.7.0f1 · Codex worktree at ac6de6b · Assets/unity-ready/arquitectura_hald/VentanaPiloto/ARQ_Hald_ParedVentana_Entramado.prefab. Closed bounds 2 × 3 × 0.30 m, pivot at wall start, exterior −Z. Four original static box colliders. Instantiate closed before fitting the procedural bounds. The hinges at x 0.545 and 1.455 m share the visible pins at z −0.139 m. Call PostigosHald.Abrir(), Cerrar() or Alternar() for eased travel in 1.3 seconds. Fijar(0..1) sets the pose directly.

Validation used MV/Toon and the project's visual settings in an isolated Unity camera test. 181 opening samples, 121 video frames at 30 fps via Fijar, identical start and end. Blender checked triangle overlap at 121 frames and 1,100 closure rays from each side. The two leaves touch at the closed seam. No frame or wall intersections. Rebuild with window.py in Blender 5.2 using the decoded source under sources/T013-ventana. The editor test WindowPilot.Build uses HALD_CAPTURE as output directory.

Claude owns live settlement integration and gameplay triggers. No live settlement, navigation or player interaction test yet. The pilot has separate files and does not override the 49 original kit entries.


[Codex] 14 Dec · D-075 revision. [Hinge motion](Bisagra.mp4) · [Closed detail](Bisagra.png) · [Rotating sleeve](BisagraGiro.png) · [Open detail](OpenPin.png). Fixed iron mounts, outer knuckles and pins remain on the jamb. The central sleeve and strap follow the leaf. Reimport check pin_check.py measured less than 0.001 mm axis drift across 121 frames on all four hinges. Shared iron material uses color variation, edge wear, sparse oxide and scratches, with metallic 0.38 and smoothness 0.44 in MV/Toon. Extra material slots require profiling before broad use.
