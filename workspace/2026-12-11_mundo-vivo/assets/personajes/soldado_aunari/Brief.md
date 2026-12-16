# [Codex] T-010 · Aunari soldier

15 Dec 2026 · D-154 approves the culture and ChatGPT for [Aunari-01](Aunari-01.png). [Exact prompt](Aunari-01.txt). Eugenio liked the base and requested a more intimidating presence. [Aunari-02](Aunari-02.png) and [edit prompt](Aunari-02.txt) are approved as the visual direction.

[Updated four-view T-pose](Aunari-02-Profiles-v2.zip) · 1254 × 1254 per PNG. Codex visual check passed for pose and framing. Left and Right refer to the wearer. The pouch is on the left. Profile gloves are foreshortened. Check gloves separately and reconcile small differences in folds and rivets during modeling. No geometry validated yet.

Use the [style 5 character](../../estilo/estilo5_personaje_comandante.png) for proportions and painted surfaces and the [Aunari architecture](../../estructuras/E08_aunari.jpg) for local motifs. Palette from Datos/pueblos/culturas.csv — ivory #F0E0B0, blue #3A6A8A and amber #C89030.

## First concept prompt

Full-length three-quarter view of one adult Aunari infantry soldier on a neutral background. A desert city guard from a culture of cisterns and living amber. Ivory linen sun wrap around a low copper helmet, visible face, blue split tunic over trousers, short segmented bronze vest, worn leather belt with one small sealed amber clasp. Simple gloves and boots. Relaxed upright stance, shoulders down, unobstructed elbows, hands empty, both feet in frame. Painted stylized materials consistent with the style 5 reference. Keep the three main colour blocks readable at strategy camera distance. No glow, long cape, oversized shoulders, text or scenery.

## Review and handoff

Approve silhouette and colours before the T-pose and individual part sheets. Codex handles T-010 generation under D-154. Keep equipment separate. Fit the clothing in Blender to the reviewed Hald base and preserve Humanoid bindings and DYN_ motion. D-096 / D-098 apply. Check standing posture, gaze, elbows, garment seams, all T-005 through T-009 clips and the T-004 crowd representation in Unity before Claude reviews. No additional video is planned.

## 15 Dec · D-154 · Modular reference handoff

[12 sets of four PNG inputs](Aunari-12-P2.zip). Use one folder at a time in P2. Match by named view. Front, Back, Left and Right are independent 627 px squares. Use Smart UV and color texture with PBR off. Codex preserves original textured GLBs by folder and compares manual Blender refinements. The sheets in Sheets are for comparison only. The skirt slit is front-only. The revised profiles have a continuous hem. Short cropped hair under the helmet is proposed. Small variations in folds and scale require fitting in Blender.

Provisional quad targets per input before Unity measurement

| Module | Quads |
| --- | ---: |
| 01_Cabeza | 4000 |
| 02_Casco | 2200 |
| 03_Nuca | 700 |
| 04_Coraza | 2800 |
| 05_Hombreras | 900 |
| 06_Camisa | 2100 |
| 07_Faldon | 1000 |
| 08_Pantalon | 1400 |
| 09_Botas | 1500 |
| 10_Guantes | 2000 |
| 11_Cinturon | 550 |
| 12_Bolsa | 650 |

Mirror the single boot and shoulder cap during assembly. Check the paired gloves for fused fingers. Keep the nape fabric, tunic skirt and pouch independent. The shared body and skeleton come from Hald. [Amber vial](Ambar/README.md) is a separate manual asset and must never enter the P2 batch. [Blender package](Aunari-Ambar-Blender.zip).

## [Codex] 15 Dec · D-154 · [Production review](Review/README.md)

[Before and after](Review/index.html) · [Draft PR 93](https://github.com/HerrKlicova/mundo-vivo/pull/93). All twelve original generations delivered. Estimated total 1440 Max credits. Actual debits unavailable. The 4K finish is pending Eugenio’s visual review.
