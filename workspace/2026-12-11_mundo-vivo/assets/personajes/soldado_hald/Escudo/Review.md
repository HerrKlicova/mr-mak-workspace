# Hald in P1 · [Codex] 14 Dec 2026

[Watch all 13 cycles from two angles](Hald.mp4) · [Guard frame](Guardia.jpg) · [Shield](../../../equipo/Escudo_Hald.glb) · [Draft PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30)

## [New free idle and start-stop replay](Reposo/Review.md) · ee0e002

## Both hands · ea2e977 and 0624a78

[Guard](HaldGuardia.png) · [Right glove](Ascua.png) · [Left thumb](Esprint_reference0.png) · [Shield interior](Alerta_front0.png) · [Alternate angle](Esprint_rear0.png)

The initial right-hand test used a placeholder. A separate [paired equipment test](Ascua.txt) and the updated video now use the original Ascua prefab with its serialized P1 rotation and the revised shield. The first replay found a 90 degree axis mismatch in the right socket. The revision aligns the socket, fixes the mirrored thumb and adjusts the arm silhouette. The [left grip test](Grip.txt) uses the hand bind pose and checks the anchor in each sampled frame. The revised shield mesh leaves room for the glove and bracer.

534 frames across 13 cycles passed the right socket alignment check (0.3 mm and 0.1 degree tolerances). No sampled Ascua vertex entered the shield test volume. This is a conservative box around the board, excluding the extended strap. It does not check all triangle intersections or transitions. Full P1 and other actions remain untested.

Original game commit 0c87269 on codex/m4-hald-multitudes, based on main 8283f57. Supersedes the original player tuning. The seven source FBXs and crowd models are preserved. Claude already integrated the earlier seven clips in PR 27.

## Player

Walk, run and sprint remain 0.83, 3.05 and 4.35 m/s. Forward guard now moves at 1.05, backward at 0.85 and sideways at 0.65 m/s. The lateral pair shares one mirrored cycle with a half-cycle phase offset. Four authored diagonal curves use existing motion data, with 0.85 m/s forward diagonals and 0.75 backward. The 4.8 s free idle starts from the avatar bind pose. Guard keeps its 3.2 s loop. The controller and generator are included. Keep the existing P1 prefab instance and controller. Avoid duplicate height adjustments or shield attachments.

## Equipment

Eugenio supplied the original Tripo GLB. The local editable [Blender file](Escudo_Hald.blend) contains the packed texture. Run prepare.py from a directory containing a copy named original.glb. One material, 3,770 triangles and a 2048 px texture. P1 equips the shield at startup. Glove shapes close independently when equipped. [Lamp](Reposolamp.png) and [fit study](views.jpg) show the revised chain and scarf. The earlier fit study predates the new upright idle. The lamp uses one gravity-driven pendulum. Knee shapes and a wider hem reduce penetration. The split remains visible and the fabric is not simulated per triangle. Replacement pauldrons still require the new model.

## Evidence and limits

[Motion samples](Motion.txt) and [controller transitions](Controller.txt) come from Unity 6000.7.0f1 in an isolated project. The rig and all seven FBXs matched the game by hash. The movement stub provided local velocities to the P1 animation script. The character stayed in place for rendering. The 624-frame preview repeats short cycles at 30 fps. Flat collider with 4 cm root separation, lowest boot vertex within 1 mm of the surface to rounding during walk, idles and guard. Flight retained at speed. Chest roll ranges mirrored across lateral steps. Maximum sampled left ankle displacement from the first idle frame was 6.0 mm free and 6.3 mm guarded. Controller test used 11 segments of 120 updates with both glove weights checked. Standard preview materials. The transition-only test still uses a placeholder at the right socket. No certification of precise grip, cloth clearance in every pose, horizontal sliding, slopes, live scene performance or final toon materials. Codex retains animation QA. No new paid generation. Manual Tripo cost unknown.
