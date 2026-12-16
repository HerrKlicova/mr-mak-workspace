# Hald · Level 2 house

[Codex] 14 Dec 2026 · D-075 · [PR 75 · a99dfcc](https://github.com/HerrKlicova/mundo-vivo/pull/75)

Eugenio approved the appearance of this house in the Windows player on 14 Dec. Both crossed ornaments now sit on a central timber and transverse support with iron straps. [First gable](Roof/Ridge0.png) · [Opposite gable](Roof/Ridge2.png). Both images come from the Windows player.

![House in the Windows player](Roof/House.png)

[Ground view](Roof/Settlement.png) · [Entrance](Roof/Entrance.png) · [Facade](Roof/Facade.png) · [Blender source](Roof/Roof.blend)

The settlement requested Tablilla where the kit only supplied Pizarra. Added overlapping wooden shingles, a capped ridge, crossed gable ornaments, a log rack and an iron lantern. Revised the gable frame on both faces. All six use the Hald atlas. The style references 50 entries. Unity checked 54 prefabs and 181 shutter positions. The live test selected Hald and advanced one house to level 2. Its log confirmed all six prefab types in the scene. The manual brush, natural progression and large settlement performance remain open.

[Shingles](Roof/ARQ_Hald_Faldon_Tablilla.glb) · [Ridge](Roof/ARQ_Hald_Cumbrera_Tablilla.glb) · [Gable](Roof/ARQ_Hald_Hastial_Entramado.glb) · [Crest](Roof/ARQ_Hald_Cuernos_Madera.glb) · [Firewood](Roof/ARQ_Hald_Lena_Madera.glb) · [Lantern](Roof/ARQ_Hald_Farol_Hierro.glb)

## Previous wall review · Block 1

[Codex] 14 Dec 2026 · T-013 · D-075 · [Remote revision 42d7f39](https://github.com/HerrKlicova/mundo-vivo/tree/42d7f3987b9d6d920f3f36b7a8c3a22d6533ee36/Assets/unity-ready/arquitectura_hald)

[Windows player](Settlement.png) · [House](House.png) · [Window bays](Facade.png) · [Entrance](Entrance.png)

[Codex] 14 Dec · Continuous braces meet the sill, posts and head. Paired jambs carry each lintel and short studs line up above and below the window. A temporary player test selected Hald and advanced one house to level 2 in a live settlement. The camera and test setup were removed before the final build. Adjacent plain bays repeat the same slope. Corner trim and roof belong to later blocks.

[Closed](L2-0.png) · [Half open](L2-90.png) · [Fully open](L2-180.png) · [Settlement gallery](g01_galeria_niveles.png) · [Blender master](Hald_L2.blend)

| GLB | Size in metres (width × height × depth) | Triangles | Box colliders |
| --- | --- | ---: | ---: |
| [Plain](ARQ_Hald_Pared_Entramado.glb) | 2 × 3 × 0.30 | 2,780 | 1 |
| [Shuttered](ARQ_Hald_ParedVentana_Entramado.glb) | 2 × 3 × 0.30 | 15,720 | 4 |
| [Doorway](ARQ_Hald_ParedPuerta_Entramado.glb) | 2 × 3 × 0.30 | 3,556 | 3 |
| [Half wall](ARQ_Hald_MediaPared_Entramado.glb) | 2 × 1.5 × 0.30 | 2,772 | 1 |

All four reuse their original prefab references, start at ground level at x=0, face -Z in Unity and retain the original collider data. The doorway remains open for navigation. Amber limewash, staggered stones, diagonal timbers, pegs and iron fittings use the shared atlas. The window adds the approved two moving leaves and frame, 2K colour and forged iron. Use the closed state when fitting the generator bounds.

Unity 6000.7.0f1 checked all 49 prefabs, swept 181 shutter positions with fixed pins and inspected the closed seam. All four prefab GUIDs occur once in EstiloArquitectura_Hald. The scanner reports 45 mappings and skips Alero, TejadoExterior and TejadoInterior, outside this block. Claude should check the corner aliases before the next delivery and the player brush before acceptance. Review geometry cost and LODs in large settlements. New wall art remains subject to Eugenio's review.

The isolated review helper TimberReview.cs is kept here outside the game. Install temporarily in an Editor directory for a batch check. Set its local capture folder first and prepare the world materials before running the gallery. Use walls.py after the base kit, followed by merge_clip.py. The shared assembly remains in BuildHaldKit.cs.

Next proposed block — inside corner, outside corner and pillar. Local Blender work costs zero credits per piece. A separate textured P2 study for each would provisionally be 110 each, based only on the E01 estimate. Obtain a live quote and explicit approval before ordering.

[Draft PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) · [Windows settlement capture](Settlement.png). The manual brush and natural settlement progression remain unchecked.
