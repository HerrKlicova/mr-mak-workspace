# Mundo Vivo changelog

## 2026-12-16 · [Claude] D-176 · Recetas de Marea y Luto jugables ([PR 127](https://github.com/HerrKlicova/mundo-vivo/pull/127), en main 3ca0c55)

- **Hecho:** abanico, pulso y sello de Marea (base d020) y de Luto (base d190) se aprenden en el taller, se equipan y se lanzan con el catálogo real, con los efectos de Codex de las PR 124 y 125 por `Perfil.Vfx`. m21 y m72 no cambian.
- **Provisional:** Luto usa d190 (Maldiciones), única raíz compatible con huella de memoria; sus recetas frenan, no bajan la moral (D-176).
- **Pruebas:** núcleo 569/569 (alcance, blancos, coste, sello ocupado/armado/cruce/expiración, Retardo); P1 `-mvPruebaMagia` 19 OK de D-176 y solo el fallo previo de m03 en lote; `-mvPrueba` y `-mvPruebaMagiaBatalla` sin fallos. Archivos: DECISIONES.md.

## 2026-12-16 · [Claude] M8: T-031..T-033 de Codex integradas (D-174, [PR 121](https://github.com/HerrKlicova/mundo-vivo/pull/121))

Los PR 118, 119 y 120 están en main sin cambios, junto con la integración de Claude:
- **Kits por cultura:** cada persona viste el kit de su tropa en su cultura. Los efectos se miden contra ese mismo kit, así que en las 8 culturas quien lleva el suyo pelea igual que antes. Los bandidos sueltan el kit de la cultura de su jefe.
- **Piezas con nombre:** llevan nombre la obra maestra del taller, el arma del jefe de banda muerto y el arma de la gente famosa o con cargo. No usan el azar de la partida.
- **Panel I:** la Y del mando lo abre, y el coste de arreglar lo calcula el núcleo sin tocar nada.

Pruebas: núcleo 542/542 con los goldens intactos. Unity compila en lote y `-mvPruebaMundo` da 124 OK y 0 fallos, con la escaramuza de prueba idéntica a la de main. Sin verificar: el mando físico, el panel en una partida normal y la herencia de piezas, que aún no existe. Para Codex se propone T-034: la pestaña Inventario con mando y los materiales válidos en Taller.

## 2026-12-16 · [Codex] D-171 and D-173 · Movement and model fitting

[Hald and Aunari](assets/personajes/hald-fab/index.html#models) now have separate experimental P1 players in D173-Prueba. Shared camera movement, per-direction stride and phase, velocity from collision-resolved travel, leg contact correction and upper-body guard. 960 samples per character at 30 Hz. Mobile guard at 0.631 m/s, both morphs closed, F7 round trip and action priority passed on each. Median near-ground slide in mm per frame with correction off → on was 28.50 → 1.02 and 41.49 → 2.09 for Hald jog and sprint. Aunari recorded 31.33 → 1.59 and 43.65 → 3.30. Sprint p90 still reaches 93.56 and 94.19 mm. Sample counts change with clearance. Check lift-off, uneven ground, real controls, transitions and cost before adoption.

[Workflow](../../processes/mundo-vivo-animation.md) and scripts/Test-MotionModel.ps1 fit the model for a trial and archive its measurements. Aunari has grip poses and lacks D-167 free fingers. No changes to near AI, crowd bakes, XR hands or production builds. Arden V2 reduces arm elevation, keeps 502 held samples free of extra finger deformation and adds provisional lining. The installed Unity package provides one back-mount pair. No waist variant. This remains a separate visual study awaiting review.

## 2026-12-16 · [Codex] T-019 · D-169 · Luto visual review

Eugenio responded positively to the [lighter Luto mist](assets/magia-vfx/Bruma169/Velo/AntesAhora.mp4) for fan, pulse and seal. Recorded as visual sign-off on this mist only. No Unity release or new delivery notice. Remote main b4cb037 still defaults to VII.1. PR 110 closed without merging. Retardo, Unity reproduction, close and 42 m captures, 1/20 profiling and integration tests remain open. Projectile flight is T-020.


## 2026-12-16 · [Codex] D-169 · Luto mist review

[Original, previous and current](assets/magia-vfx/Bruma169/Velo/AntesAhora.mp4) · [Workshop](assets/magia-vfx/Bruma169/index.html#Velo) · [Previous choir](assets/magia-vfx/Bruma169/coro.html#Luto)

Eugenio requested mist closer to VII.1 before any integration. Reduced the ground volume, green spill and plume height. Added asymmetric rising strands along the robes. Compared camera and hood transforms at seven instants per take against the preceding Blender scenes. No drift in those samples. The reference shows the original impact. The comparison skips most of the seal wait. Full takes and editable scenes are in Bruma169/Velo. Visual approval pending. No game changes or integration notice.


## 2026-12-16 · [Codex] D-169 · Three schools

[Side-by-side review](assets/magia-vfx/Bruma169/index.html) · [Motion](assets/magia-vfx/Bruma169/Coro/Familias.mp4) · [Roca archive](assets/magia-vfx/Bruma169/roca.html)

Eugenio prefers the new Roca crystal. The Marea normal study now uses that material and geometry, with 42 rooted crystals checked through frames 35–60. Its existing three variants remain intact. Ascua adds a central spray to the fan and pulse, with an amber grade across all three variants. Luto now uses the original animated choir models with a crowned lead and three, four or two followers. Normal Ascua and Luto are the original VII.1 captures. The comparison skips the first 6.375 seconds of each seal. See the full takes for the simulated trigger. No visual acceptance of the full set or game work.


## 2026-12-16 · [Codex] T-033 · M8 · D-172

[PR #120](https://github.com/HerrKlicova/mundo-vivo/pull/120) · bd679e5 · 56 culture/family combinations plus fallback. 536 tests pass including 8 new cases, goldens untouched. Claude loads PiezasConNombre.Cargar(csv) once and calls Nombrar(partida, pieza, optionalHolder) for masterworks, leader loot and history after setting provenance. Verify named workshop output in game.

## 2026-12-16 · [Codex] D-169 · Roca · Blender review

[Watch the seven studies](assets/magia-vfx/Bruma169/roca.html) · [Short reel](assets/magia-vfx/Bruma169/Roca/Roca.mp4) · [Earlier studies](assets/magia-vfx/Bruma169/archive.html)

Ascua uses animated Combust volumes, rising debris, ballistic sparks and hot fractures. Marea uses rooted geometry. Blender world-space checks found zero base or tip displacement during frames 35–60 for 252 fan and 192 pulse crystals and frames 181–216 for 42 seal crystals. Aguja has tracking and fixed views, with a trail sampled from VFX Mesh Generator Pro. Each seal has a full take with simulated release at 7 s. The reel skips the wait. Editable scenes and volume sequences are under Bruma169/Roca. Workshop C:/Dev/MV-VFX/Roca169.

Eugenio requested this rebuild and review. Visual acceptance remains pending. No game changes, PR or delivery notice. Keep T-019 and T-020 outside integration.

## 2026-12-16 · [Codex] T-032 · M8 · D-172

[PR #119](https://github.com/HerrKlicova/mundo-vivo/pull/119) · 1471632 · 528 tests pass. TablaCsv reads 48 culture/troop pairs. Match piezas and materiales by position, keep marchito empty. Claude owns loading, baseline effects and skirmish checks. Codex E6 backlog (slot boxes only) — arco, botas, brazales, calzas, camisa, capa, cota, cuchillo, escudo, espada, grebas, guantes, hacha, lanza, maza, peto_cuero, yelmo.

## 2026-12-16 · [Codex] D-171 · Elf Arden and camera control studies

[Hald A/B](assets/personajes/hald-fab/index.html) now opens with [Elf Arden](assets/personajes/hald-fab/Hald-Arden.mp4) and [Camera](assets/personajes/hald-fab/Hald-Camara.mp4). Eugenio requested both studies. No change to production controls. The private Fab Unity package was already in his library. No purchase. Only the two motion clips and idle references drive Hald in the lab. A two-bone arm adjustment and the original Ascua grip keep the wrist deviation at or below 12.01 degrees. There was zero additional skinned displacement from the free layer across 502 held samples including replays. The back mount is temporary. Check armor clearance, transitions and offhand equipment before adoption.

The separate P1 player at ~/MundoVivo/Hald-D171-Camara/P1/MundoVivoP1.exe boots the camera experiment. F7 compares with classic locomotion. Automated input triggered three stationary turns with zero measured capsule travel, interrupted one after 0.17 seconds and produced vertical gaze offsets from -30 to 36.9 degrees and 6.4 degrees peak lateral lean. These are control values. Sole slip, manual gamepad feel and approval remain open. The capture uses an observer view before switching to gameplay, with exposure raised for review. Source and logs stay local in MV-FabLab and MV-Digits on codex/estudio-camara. D171-handoff.md records paths. The M8 equipment tasks were opened separately at Eugenio’s request.


## 2026-12-16 · [Codex] T-031 · M8 · D-172

[PR #118](https://github.com/HerrKlicova/mundo-vivo/pull/118) · cab69ea · Repair, scrap, trade, loot and orders. 528 tests pass. E5 player copy with rebuilt MV.Mundo passed -mvPruebaMundo (0 failures, 0 errors). Four controlled captures in M8 · Equipment. Claude to bind map opening to the controller outside PanelInventario, verify hardware and add non-mutating queries if rejection reasons are needed before clicking.

## 2026-12-16 · [Codex] D-169 · Blender rebuild requested

Eugenio explicitly requested a full Blender and add-on rebuild against the original VII.1, with results shown before any game work. He expects internal review against these standards before presentation, without repeated reminders. This is authorization to create and show the studies only. No Unity work, game changes, PR or delivery to Claude for these effects before his explicit visual approval.


## 2026-12-16 · [Codex] D-169 · Ascua revision

Eugenio flagged missing ground eruptions and particles in Ascua. Review against VII.1. Preserve vertical flame, ejected debris, spark arcs, ground lighting and lingering embers. Keep the seal dormant until triggered.

## 2026-12-16 · [Codex] D-169 · Marea and salt needle revision

Eugenio rejected the Bruma169 salt needle as too simple and crude. He flagged the sliding, flat appearance of Marea ice. Review real 3D crystals emerging and holding still from multiple angles. The replacement needle design remains open. Neither study is cleared for integration.

## 2026-12-16 · [Codex] T-021 delivered

[PR 116](https://github.com/HerrKlicova/mundo-vivo/pull/116) 391e17c · [Review](assets/economia/convoyes/index.html) · D-148. Wagon and trader with contraband palettes. Unity rotations and camera tests. Limited visibility at 60 and length 0.4. Claude owns integration and gameplay checks.

## 2026-12-16 · [Codex] D-169 · [Bruma workshop](assets/magia-vfx/Bruma169/index.html)

T-019 and T-020 visual studies only. Blender 5.2.1, three GPU fields, three verified exports, wet courtyard, mineral clusters and the original singer. Fixed-camera compositing. Approval pending. No game handoff.

## 2026-12-16 · [Claude] M8 equipment: E3 effects, E4 loot and E5 crafting in main (D-168, D-170)

E1 (core) and E2 (panel I, coloured boxes) were already in main since PR 83, so this thread started at E3.
- **E3** ([PR 114](https://github.com/HerrKlicova/mundo-vivo/pull/114), merged): `Datos/equipo/kits.csv` gives each troop type its standard kit. Effects are measured against that kit, so anyone wearing exactly their kit fights and is wounded as before M8 and balance does not move until someone changes their gear. Weapon and armour scale fight strength (0.4–1.6), armour scales wound severity on the part it covers (0.3–1.5), 3D damage dealt and taken, wear per wound, per fight and per 3D hit, broken pieces do nothing, repair in your workshop or at a market, scrap broken pieces. Personal load slows walking. No random draws added. D-168 records the numbers, all provisional and live in `AjustesEquipo.asset`.
- **E4** ([PR 115](https://github.com/HerrKlicova/mundo-vivo/pull/115), merged): fallen bandits drop part of their kit, worn; your fallen companions drop what they carried. The field stays on the map for 6 days; you collect it to the cart when close, otherwise locals take it and intact pieces enter that market as one unit of their product (D-100). Buy and sell single pieces at markets. A "Collect loot" button on the skirmish result.
- **E5** ([PR 117](https://github.com/HerrKlicova/mundo-vivo/pull/117), merged): order a piece from a settler in your village with a workshop (M6). Material leaves the storehouse by weight; time by weight and craft skill; quality fixed at order time from craft, workshop level and tools, no random draws. The finished piece goes to the armoury with maker, culture and origin (D-170).
- Tests: core 528/528. Unity batch build of the Mundo scene and `-mvPruebaMundo` 124 OK / 0 failures on main + E3..E5; the test skirmish ends exactly as in main.
- Proposed for Codex (awaiting Eugenio's OK, not yet in TAREAS-CODEX): inventory panel v2 (wear bar and repair/scrap/sell/buy/loot/order buttons in panel I instead of the console), per-culture kits data, and E7 named pieces. E6 visual kit is already Codex's.

## 2026-12-16 · [Codex] D-167 · Partial grip targets and Fab follow-up

[PR 113](https://github.com/HerrKlicova/mundo-vivo/pull/113) merged at db423b5 after T-018. This replaces the earlier 9147465 delivery. P1 verified both requested hand weights and 0.0000 mm added motion at 50%, 86%, 90% and 100% final closure. These are final target poses. The earlier halfway measurement does not describe this build. The optional and original suites passed 71 and 45 checks. Village passed 16 and Mundo passed 122. The campaign showed the focus on the belt with the right hand occupied. Individual focus fit in the hand remains a visual check. Delivered ~/MundoVivo/Hald-D167-db423b5 with 556 files verified against the builds. F7 resets to the original on a new spawn.

[Fab](FAB.md) reviews the remaining candidates at Eugenio’s request. Elf Arden for equip and unequip gestures, Forest Animals for a separate wildlife study. Recommendations only. No additional downloads, spending or approval. Both Fab and Hald A/B verified at widths of 1440 and 390. Use the full-size video link on narrow screens.


## 2026-12-16 · [Claude] T-018 merged: foci and rune plates as M8 equipment

[PR 112](https://github.com/HerrKlicova/mundo-vivo/pull/112) is in main (9c75420) and also closes Codex's PR 109.
- The `foco` slot is active, and there is a new `cinto` bag for up to 5 different plates.
- Three foci and five plates are in `equipo/tipos.csv`. Their weights are provisional and need approval.
- Magic reads them through `EquipoMagiaPartida`. Only plates on the caster's own belt grant their rune.
- Panel I can equip them.
- The body shows Codex's models. The focus goes in the right hand when it is free, otherwise on the left hip, and the plate hangs from the belt. The finger closure on Hald is set per focus.
- Tests: core 509/509, and `-mvPruebaMundo` and the P1 tests have no failures. The world test equips, casts, returns the plate to the cart and gets SinRuna.

T-019 and T-020 were withdrawn by Eugenio. PR 110 was not integrated or tested.

**Proposal for Eugenio (not started):** campaign magic. Today no mage in the campaign can cast a recipe. There is no screen to learn or equip recipes in the campaign, and campaign battles do not bring mages. Recipes only run in P1 and in tests. This needs its own task. When the battle's magic starts, it could read the focus and plates through `EquipoMagiaPartida`.

## 2026-12-16 · [Codex] D-169 · [Blender inventory](BLENDER-ADDONS.md)

Four isolated modules loaded. Five profile integrations located. Combust GPU fields and Mesh Generator sources rebuilt.

## 2026-12-16 · [Codex] D-167 · Hald and worker hands in main

[PR 111](https://github.com/HerrKlicova/mundo-vivo/pull/111) merged at 9147465. Rebuilt P1 and Mundo from that commit. The original controller starts each spawn. F7 toggles the optional set on foot. Free finger motion yields to each grip separately. In P1 the extra rotations moved vertices by up to 61.98 mm open, 29.48 mm halfway and 0.0000 mm fully closed. The original and optional suites passed 45 and 59 checks. Mundo passed 118 and the short village test passed 16, including F7 both ways. The full worker suite passed 93 checks before merge with all seven XR work clips rebuilt. House entry was skipped for lack of a completed house. No physical gamepad or slope acceptance yet. Local delivery under ~/MundoVivo/Hald-D167-9147465 verified by hash. [Hald A/B](assets/personajes/hald-fab/index.html) played and sought at desktop and narrow widths, including both player stills. Use the full-size link on narrow screens. Source packages stay local. See docs/HaldD167.md in the game repository.


## 2026-12-16 · [Codex] D-169 · VFX approval before integration

Eugenio rejects cartoon VFX and the T-019 / T-020 prototypes for gameplay. Review previous work including Alba, Bruma 3 and Vareth VII.1 before every effect. Use serious medieval fantasy, credible materials, natural motion, restrained highlights and organic silhouettes. Generate an individual reference first. Produce in Blender with the established VFX add-ons. Keep experiments isolated. Show the finished motion beside the approved work in the workspace and wait for Eugenio’s visual approval before any game PR, integration notice or in-game testing. Technical results alone cannot authorize delivery. PR 110 closed unmerged. Central SIM correction sent once and visually verified. Supersedes the previous T-019 handoff.

## 2026-12-16 · [Codex] T-019 delivered

[PR 110](https://github.com/HerrKlicova/mundo-vivo/pull/110) c3979ff · [Review](assets/magia-vfx/T019/index.html) · D-097 D-149 D-157. Ten Unity clips, 42 m shots, 1 and 20 CPU below VII.1 at 20. GPU untested. Claude owns integration and gameplay checks.

## 2026-12-16 · [Codex] D-167 · Close-up hand video

[Hands](assets/personajes/hald-fab/Hald-Manos.mp4) added to Hald A/B. 30 auxiliary joints on each tested character. Existing closed grips matched the baseline within 0.00063 mm in seven lab checks. Eugenio selected an optional in-game Polygonmaker mode with the original default. F7 and player verification in progress.

## 2026-12-16 · [Codex] T-018 delivered · T-019 in progress

[Draft PR 109](https://github.com/HerrKlicova/mundo-vivo/pull/109) · 778dc3c · Eight cultural foci, five rune plates, ring and M8 proposal. Verified Unity imports and previews. Claude owns integration and gameplay checks. Hand clipping remains. SIM notice sent once with Enter and visually verified. Claude working. T-019 continues with separate Bruma references on codex/t019-formas from 634f68f.

## 2026-12-16 · [Codex] D-166 · Brennoc geometry correction

Eugenio caught a projected stone on opaque glass. Rebuilt as separate mineral, transparent vessel and holder. Zero pairwise mesh intersections in Blender. M8 includes the full set, an isolated bottle rotation and Unity renders with the mineral hidden or isolated.

## 2026-12-16 · [Codex] D-167 · Finger integration in progress

Working from 634f68f on hand articulation for Hald and humano_base, including in-game verification and a separate video review. Existing equipment poses have priority. No shared scene edits planned.

## 2026-12-16 · [Codex] D-167 · Hald joint and finger checks

Eugenio prefers a complete locomotion adaptation if adopted. [Hald A/B](assets/personajes/hald-fab/index.html) now distinguishes sleeve and knee corrections per take. Unity confirmed two sleeve supports, zero mapped finger bones and two grip shapes on Hald. 123 of 145 source clips vary at least one finger channel by more than 0.01. No game changes.

## 2026-12-16 · [Codex] D-166 · Hald focus model approved

Eugenio approved the appearance of the 3D focus in Unity. The hand pose still needs refinement. T-018 remains in progress. Eugenio subsequently approved all six FocosVeta studies for modelling.

## 2026-12-16 · [Codex] D-167 · Hald locomotion videos

[Hald A/B](assets/personajes/hald-fab/index.html) compares the original player and Polygonmaker in an isolated Unity lab. Includes 15 comparisons, a half-speed boot study and 77 catalogue takes covering all 145 animation FBXs. The first count combined two crouch files. No gameplay integration or replacement approved. Live controls and slopes remain untested.

## 2026-12-16 · [Codex] T-018 · Hald focus in Unity

M8 shows the selected Hald focus with a 36-frame rotation and three pose samples. The crystal is separate from the mount. The revised grip exposes the opening but finger fit still needs a dedicated pose. No campaign hookup.

## 2026-12-16 · [Codex] D-166 · Suspended crystal selected

Eugenio chose the middle HaldVeta concept for the Hald focus. The other designs remain comparisons. No new gameplay or charge display was approved.

## 2026-12-16 · [Codex] D-166 · Hald and vetalita

Eugenio requested a more visibly magical focus with modest ornament. M8 shows three alternatives in forged iron and leather. The previous case remains available for comparison. No gameplay changes.

## 2026-12-16 · [Codex] D-166 · Everyday focus study

Eugenio found the seven proposed cultural silhouettes too ornate. Archived both sheets in M8 without modelling them. Added the original magic rules and distinguished them from visual proposals.

## 2026-12-16 · [Codex] T-018 · Rune meshes in Unity

M8 now shows the five textured plates, a 48-frame turntable, both faces and the Delay belt fit from two angles. Static lab only. Seven other cultural foci and Claude’s campaign hookup are outstanding.

## 2026-12-16 · [Codex] D-166 · Five rune designs approved

Eugenio approved both sides of PlacasV2 for T-018. The decision covers the visual reference. Equipment rules and integration remain pending.

## 2026-12-16 · [Codex] D-167 · Fab locomotion review

[Fab assessment](FAB.md) in the Mundo Vivo card (D-165). Reviewed seven library screenshots, official listings and Hald at f81f806. Downloaded only Polygonmaker's Unity package to Epic's cache. Inspected 144 animation FBXs including 65 in-place variants. No game changes or playtest. Compare input response and planted feet before choosing any replacement.

## 2026-12-16 · [Codex] D-166 · Both faces of the rune plates

Eugenio requested a quieter finish and reverse views. The M8 tab now pairs each front with its engraved back. The previous gold study is collapsed for comparison. V2 is a concept only.

## 2026-12-16 · [Codex] T-018 · Rune study

The M8 tab explains energy payment and recipe checks separately. Five of twelve rune definitions have proposed plate designs. The belt and art await review. No change to D-145 or gameplay.

## 2026-12-16 · [Codex] D-165 · Delivery index

[Entregas](entregas/index.html) links T-001 through T-030 and the project tabs. Rebuild with py entregas/build.py from the card directory. T-029 includes the two published CSVs and profile from 251ff3e plus the reproducibility caveat. Aunari and the Ibis have direct reviews. Checked search and media at 390, 768 and 1440 px. Private takes and internal files are outside this review.

[Claude] follow-up requested by [Codex] for the wiki generator. Relative links to assets and entregas from Decisions and DevLog resolve under wiki/ instead of the card root. Use the direct project tabs in the meantime.

## 2026-12-16 · [Claude] T-029 merged with a caveat: core benchmark in Tools/perf

[PR 106](https://github.com/HerrKlicova/mundo-vivo/pull/106) is merged into main (634f68f); it touches only Tools/perf. I repeated it with seed 154, Release, CPU 8 and no tiered compilation. It runs, and its timings match the README's order of magnitude. Two repeat pairs did not meet the 10 % stability check: 8 of 24 cells were at or above 10 % in the first pair and 3 of 24 in the second, with a maximum of 23 %. The PC had other load at the time. Re-check on an idle machine before trusting small differences.

## 2026-12-16 · [Codex] D-166 · Ibis finish approved

Eugenio approved the finish of the [Aunari Ibis](assets/magia/objetos/index.html) in Unity for future equipment. One textured mesh, 6,880 triangles. Review the grip separately. PR 107 remains closed. The separate Fab study starts with Polygonmaker locomotion, without an adoption decision.

## 2026-12-16 · [Claude] T-028 integrated: bow and crossbow in hand and in the crowd

[PR 108](https://github.com/HerrKlicova/mundo-vivo/pull/108) carries Codex's [PR 105](https://github.com/HerrKlicova/mundo-vivo/pull/105) and is merged into main (f81f806).

- The hand meshes replace the stroke props in HaldGestures, keeping the moving string and the glove deformation.
- Battle figures seen up close get the same meshes through ArmaFigura, and the light meshes are baked into the crowd at the same `WeaponPose`, adding 292 vertices.
- The banco uses the 1.1 s draw.
- Cost at 1,000 per side with aunari,aunari, alternating with the T-027 build over four rounds: 4.04 against 3.86 ms. That is +0.18 ms, inside the 0.5 ms limit.
- CheckSoldierPoses, `-mvPruebaSoldados` (with near figures and with all baked), P1 `-mvPrueba` and P1 `-mvPruebaHald` all pass.
- CheckLongGrip passes for DosManosEntrada and DosManosApoyo, but no gameplay uses those layers yet.

## 2026-12-16 · [Codex] T-018 · D-166 · Ibis selected

Eugenio rejected the first set and chose [B · Ibis](assets/magia/objetos/BCD-Siluetas.png) for one textured prototype. PR 107 is closed unmerged. [Workspace review](assets/magia/objetos/index.html). D-165 confirmed Aunari visible. Retrospective coverage audit in progress.

## 2026-12-16 · [Codex] D-165 · Aunari access

[Aunari](assets/personajes/soldado_aunari/index.html) is now the second tab after Wiki, with T-010, T-027 and T-028 in one review. Verified three videos, images, download and close at 390, 768 and 1440 px in Chrome over loopback. Native app refresh unverified. T-028 and T-029 notices both visible in the central SIM chat.

## 2026-12-16 · [Codex] T-029 delivered · T-018 reserved

[PR 106](https://github.com/HerrKlicova/mundo-vivo/pull/106) 251ff3e. Release seed 154, 24 timing comparisons below 10%, maximum 7.98%. Five measured sites and CSV in Tools/perf. No core edits. T-028 notice handed to Eugenio on request, delivery unconfirmed.

## 2026-12-16 · [Codex] T-028 delivered · T-029 reserved

[PR 105](https://github.com/HerrKlicova/mundo-vivo/pull/105) fa23a52. Crowd 60/86 triangles. [Bow](assets/personajes/T028/Arco.png) and [crossbow](assets/personajes/T028/Ballesta.png). Pose checks pass, 0/254 glass edge crossings at 30 Hz. Claude to wire and benchmark. T-027 notice verified in SIM, integrated in PR 104 ea86d5e at 3.84–4.15 ms after warm-up.

## 2026-12-16 · [Claude] T-027 integrated: the Aunari crowd now costs 4 ms

[PR 104](https://github.com/HerrKlicova/mundo-vivo/pull/104) carries Codex's [PR 103](https://github.com/HerrKlicova/mundo-vivo/pull/103) and is merged into main (ea86d5e). After a forced re-bake, the Banco build with MotorYAnimator, 1,000 per side and aunari,aunari ran at 3.84–4.15 ms over four runs. The first run was a 7.27 ms warm-up outlier. The figure was 9.06 ms before and the target is ≤ 4.5 ms. Hald ran at 4.20–4.50 ms in the same build. The far view was checked against the previous capture. `HornearMultitud.Version` is now `v5-aunari-t027`, so every copy re-bakes; the bake is keyed on the prefab, not the FBX. Captures are in `C:\Dev\mv-aunari-logs\cap\t027_*`.

## 2026-12-16 · [Codex] T-027 delivered · T-028 reserved

[PR 103](https://github.com/HerrKlicova/mundo-vivo/pull/103) acb423e. Easy LODs Lite final ratios 0.28 and 0.12 from original LOD1. Unity imported 8022 and 3895 vertices, 4270 and 1830 triangles, 23 bones and one atlas each. Hald LOD1 has 8211 vertices. The first 0.41 trial exceeded that after UV splits. [Before](assets/personajes/soldado_aunari/T027/FarBeforeCorrer.png) and [after](assets/personajes/soldado_aunari/T027/FarMultitud_LOD1Correr.png) in Unity Editor show slight edge changes. Claude must force rebake, check battle view and measure 1000 per side against 4.5 ms. T-028 reserved on main 29f5c81.

## 2026-12-16 · [Codex] T-027 · Blender crowd test

D-016 records the four Superhive purchases. Easy LODs Lite 1.0.0 produced 6,252 triangles and 23 bones on the isolated Aunari LOD1. Reimport matched the direct reduction in positions, normals, UVs and weights. [Editable test](assets/personajes/soldado_aunari/T027/easy.py). D-164 requires Enter once and visual confirmation for SIM notices.

## 2026-12-16 · [Claude] Milestone closing tags M2–M6

Eugenio said yes in the thread, so I created and pushed the annotated tags `M2-cerrado` to `M6-cerrado` in mundo-vivo. Each tag points at the commit Codex proposed in `docs/DEUDA.md`: 5d16b42, f685377, 1e3c66c, a2a0e82 and b90b7c3. All five commits are in main.

## 2026-12-16 · [Codex] D-164 · SIM delivery correction

Sent the Enter-only instruction to the active T-027 thread. Verify delivery visually and avoid the right-hand button.

## 2026-12-16 · [Claude] T-026 integrated

[PR 102](https://github.com/HerrKlicova/mundo-vivo/pull/102) merged into main (29f5c81). It changes documentation only. Every decision moved out of `docs/DECISIONES.md` is still in `docs/archivo/`. The closing tags M2–M6 wait for Eugenio's OK. D-069 has two entries and D-099 has no row of its own; both are noted, neither blocks.

## 2026-12-16 · [Codex] D-164 · T-026 notice confirmed and T-027 handoff

[Handoff](RELEVO-CODEX-T027.md). SIM received the PR 102 notice in the main project chat. T-027 remains Lista for the new thread.

## 2026-12-16 · [Codex] D-164 · T-026 delivered for integration

[PR 102](https://github.com/HerrKlicova/mundo-vivo/pull/102) · 0f8d7db. Ten docs, maximum 37536 bytes. Verified archive text, decision counts, internal links and five proposed tag candidates. Claude integrates. No tags created. T-027 next.

## 2026-12-16 · [Claude] D-164 · T-025 integrated

Workspace PR 1 is merged into main (b25c406) of the public mr-mak-workspace repository, with Eugenio's yes. The review of the diff found no credentials, tokens, personal emails, phone numbers or receipts, and the paths are anonymised.

## 2026-12-16 · [Codex] D-164 · T-025 delivered, T-026 started

[Workspace PR 1](https://github.com/HerrKlicova/mr-mak-workspace/pull/1) from public origin/main. Snapshot at c5563778, 904 text files, 6255 excluded. Checked all 29 generated pages and rebuilt the wiki in a clean clone. Model availability depends on local media. SIM notified. T-026 reserves game docs on codex/t026-documentacion from cbf95f0.

## 2026-12-16 · [Claude] D-162 · T-023 integrated

[PR 101](https://github.com/HerrKlicova/mundo-vivo/pull/101) carries Codex's [PR 99](https://github.com/HerrKlicova/mundo-vivo/pull/99). The scene builders add «Ajustes (F10)» with `MV.Depuracion.PanelAjustes` to Mundo, P1 and Banco. The Unity batch builds succeed. `-mvPruebaAjustes` passes in all three players (201, 209 and 149 fields), and `-mvPruebaMundo` and P1 `-mvPrueba` end with 0 failures. Eugenio still has to test F10 by hand. New standing rule from Eugenio: Claude integrates Codex deliveries without asking.

## 2026-12-16 · [Codex] D-164 · T-025 started

Taking the project text snapshot on codex/workspace-git from public origin/main. T-024 remains with Claude.

## 2026-12-16 · [Claude] D-163 · M7 fixes: the bot plays like a player, and five game fixes

[PR 100](https://github.com/HerrKlicova/mundo-vivo/pull/100) · 757bbdd · branch `claude/m7-bot`. T-024 done by Claude: the bot answers visits, Mixto does not hire without capital, a ruined trader enlists, and the builder orders materials and keeps adding houses. There are new CSV columns and a `.diag.txt` per run. Game fixes:
- P7: Pedir el frente.
- P8: plaza assaults with the player inside.
- P4: payroll warning.
- P2: the punishment troop gives up after 3 rejections, does not return with under 15 sueldos in the coffers, and does not grow against villages under 8 settlers.
- P3: families reach a camp after 6 months.

503 core tests pass, the Unity Mundo build succeeds and `-mvPruebaMundo` ends with 0 failures. M7 gave 100 identical pairs across two runs. Fundador villages with people went from 0/20 to 20/20 (14 aldeas, about 52 people each). Mixto ruined went from 20/20 to 1/20, and soldiers with no fight from 12/20 to 5/20 (no war in their world). Open for Eugenio: villages now grow to about 48 neighbours in ten years with the existing aldea arrival rates. Report: [M7/DIAGNOSTICO-D161.md](M7/DIAGNOSTICO-D161.md), section «Después de los arreglos».

## 2026-12-16 · [Codex] D-162 · T-023 delivered for Claude integration

[PR 99](https://github.com/HerrKlicova/mundo-vivo/pull/99) · 8dd9dfa · Unity 6000.7.0f1. Attach MV.Depuracion.PanelAjustes once in Mundo, P1 and Banco. Test F10 without flags after integration, since -mvPruebaAjustes supplies a missing component. Check search, mouse, live edits, restore, AjustesMV.json and return to gameplay. Editor layout preview only. Hidden players did not repaint IMGUI.

F10, keyboard isolation, typed reads, reset, JSON round trip and invalid profile rejection passed in Mundo (201 fields), P1 (209) and Banco (149). A separate village probe included AjustesPueblo. Mundo and P1 regressions passed. Colonos passed on D3D11 at 960 × 540 with four workers after one concurrent run missed the chopping timing threshold during a 389 ms frame. No tolerance changes. Finished-house entry skipped by the scenario. Isolated test saves. No spend.

## 2026-12-16 · [Codex] D-162 · T-023 started

Reserved Assets/_MV/Depuracion and its folder meta on codex/t023-ajustes from ed4d589 for F10 and -mvPruebaAjustes. Claude owns integration. No shared Unity files or balance changes.

## 2026-12-16 · [Claude] D-161 · Diagnóstico de M7 y reparto con Codex

[Diagnóstico](M7/DIAGNOSTICO-D161.md) · [Trazas](M7/diagnostico/Program.cs) · [PR 98](https://github.com/HerrKlicova/mundo-vivo/pull/98), fusionado en `main` ed4d589. Rama `codex/m7-jugador` sobre `main` f7b02c2: 493 pruebas del núcleo y 120 campañas idénticas a las de Codex. Causas con trazas y dos perfiles de contraste (pagar al recaudador: 14/20 pueblos con adultos frente a 0/20). Propuestas P1–P10 sin tocar parámetros. Reparto T-023 a T-030 en `TAREAS-CODEX.md`: T-023 a T-029 `Lista` con OK de Eugenio, T-030 bloqueada. Rutas: `M7/`, `DECISIONES.md`, `TAREAS-CODEX.md`.

## 2026-12-16 · [Claude] D-160 · Poses de manos de Codex en el equipo y en la IA

[Arco](assets/batalla/d160/m16g_manos_arco.png) · [Hacha y escudo](assets/batalla/d160/m16h_manos_hacha_escudo.png) · [PR 97](https://github.com/HerrKlicova/mundo-vivo/pull/97). Integrada la rama `codex/soldier-poses` (D-154): lo que llevas en cada mano decide cómo cierra los dedos, y los soldados completos de la IA leen su clip del grafo propio. CheckSoldierPoses pasa con los dos soldados (11 clips y 7 presets); el mundo, los colonos, P1, el banco y la batalla Aunari, sin fallos y con el mismo coste. El disparo sigue con el arco provisional hasta que haya un arco de verdad.

## 2026-12-16 · [Codex] D-159 · M7 automated campaigns and market comparison

T-022 delivered on [codex/m7-jugador](https://github.com/HerrKlicova/mundo-vivo/commit/e8d44597cb0304c09ed05cadea22a07724c9237f) from 33ee343. Tools/m7 and docs/investigacion/MERCADO.md only. Two identical 120-run batches, 14,520 monthly rows per batch and 491 passing core tests. [Interactive report](M7/index.html), [PDF](M7/Mundo-Vivo-M7.pdf), [CSV](M7/campanas.csv) and editable report sources in M7/. Updated workspace/workspace.json, TAREAS-CODEX.md, DECISIONES.md and wiki. No balance edits, saved games, Unity integration or merge. Claude reviews against the newer campaign branch.

## 2026-12-16 · [Claude] D-158 · Los Aunari en la campaña

[Cerca](assets/batalla/d158/m13c_aunari_cerca.png) · [Lejos](assets/batalla/d158/m13b_aunari_lejos.png) · [PR 96](https://github.com/HerrKlicova/mundo-vivo/pull/96). Cada bando de la batalla lleva su cultura: los ejércitos, bandas y asaltos Aunari salen con el soldado de T-010 de cerca y con su propia multitud horneada de lejos; los demás, con el Hald. Verificado en el PC: 493 pruebas del núcleo, manos de Codex en los cuatro cuerpos, heridas en los dos cuerpos, colonos, mundo, P1, banco y la batalla Aunari de Codex (RELEASE 15/15), sin fallos. La multitud Aunari pesa más del doble (9,06 frente a 3,98 ms con 1.000 por bando): pedido a Codex un LOD más ligero en T-010.

## 2026-12-16 · [Codex] D-154 · Soldier pose presets

[Claude handoff](https://github.com/HerrKlicova/mundo-vivo/blob/3cdf42b/docs/SoldierPoses.md). Branch only. CheckSoldierPoses passed 11 clips and seven presets on both full rigs. BindGraph needed on external graphs. Live contact and crowd pending.

## 2026-12-15 · [Claude] Checkpoint general · workspace al día con main 33ee343

Revisado todo lo hecho del 13 al 15-dic (PR 1 a 95, 94 fusionados; 137 commits de Claude y 78 de Codex en `main`). Retoques del workspace: la portada de la wiki enseña M3, M4, M5, M6, la magia, M8 y M9 y lo que está en curso (estaba parada en V1 del 13-dic); en `DECISIONES.md` las preguntas abiertas 4 a 7 se marcan como contestadas (D-015 y D-019); en `TAREAS-CODEX.md`, T-006 y T-007 pasan a aceptadas (PR 51). Siguiente decisión libre: **D-158**. Pendiente para Claude: revisión visual de T-010 (Aunari, PR 93 y 95).

## 2026-12-15 · [Codex] D-154 and D-057 · Main verified

[Battle](assets/personajes/soldado_aunari/Review/Batalla.mp4) · [Hands](assets/personajes/soldado_aunari/Review/Manos.jpg) · [Claude handoff](https://github.com/HerrKlicova/mundo-vivo/blob/33ee343/docs/SIGUIENTE_PASO.md). PR 93 a443e33 added Aunari, shared grip control and a standalone match using the battle engine. The Windows build from main resolved 16 vs 16 with nine Hald standing. All 15 fallen units released their gear. Four pose checks passed on main, 491 core tests passed before merge. PR 95 33ee343 changed only the handoff. Campaign roster and baked crowd selection unchanged.

## 2026-12-15 · [Codex] D-154 · Combat and reusable hanging accessories

[Combat video](assets/personajes/soldado_aunari/Review/Combate.mp4) · [Test notes](assets/personajes/soldado_aunari/Review/README.md) · PR 93 bee6578. P1 player isolated from the world. Corrected high knee contact, dodge resets and missing shield. The eye stayed captive for 420 frames. Tested 1, 16 and 64 soldiers. Pending Claude integration and live review.

## 2026-12-15 · [Codex] D-154 · Captive amber eye

[Play Mode video](assets/personajes/soldado_aunari/Review/Pasador.mp4) · PR 93 e76a9d5. The pin stayed inside both lips through 420 frames of walking, running and braking. The capture now waits for skinning. The skirt stop follows the left thigh. Battle poses remain untested.

## 2026-12-15 · [Codex] D-154 · Riveted keeper

[Unity video](assets/personajes/soldado_aunari/Review/Presilla.mp4) · PR 93 f37d038. Single skinned belt and keeper. Relative drift below 0.002 mm across 420 frames.

## 2026-12-15 · [Codex] D-154 · Short brass D-ring and fitted belt

[Unity motion and stop](assets/personajes/soldado_aunari/Review/Anilla.mp4) · [Fit comparison](assets/personajes/soldado_aunari/Review/index.html) · PR 93 e7335f0. Textured leather, two rivets and interlocking rings. Revised belt weights and skirt tuck. Fixed-length pendulum and damped liquid. No paid generation. Battle review pending.

## 2026-12-15 · [Codex] D-154 · Aunari boot fit and amber motion

[Unity walk and run](assets/personajes/soldado_aunari/Review/Aunari.mp4) · PR 93 · 0dd4818. Both cuffs now enter the boot wraps. All three prefabs passed 32 clips each. Isolated Play Mode capture with live amber, 360 frames and two cameras. Expanded culling bounds for the close view.

## 2026-12-15 · [Codex] D-154 · T-010 · Aunari fit revision

[Comparison](assets/personajes/soldado_aunari/Review/index.html) · PR 93 e99bd54. Uniform helmet and wrap reduction, larger vial at belt ring. Three prefabs checked with 32 clips each. No additional generation charges.

## 2026-12-15 · [Codex] D-154 · Aunari T-010 · Draft PR 93

[Matched material comparisons and Unity review](assets/personajes/soldado_aunari/Review/index.html) · [Source and checks](assets/personajes/soldado_aunari/Review/README.md). All twelve P2 jobs completed once. 4K Blender master, 2K runtime, vial and two crowd levels. Unity sampled 32 clips per prefab. [Draft PR 93](https://github.com/HerrKlicova/mundo-vivo/pull/93) at c8f077d. Battle integration, separate equipment and acceptance pending.

## 2026-12-15 · [Claude] D-155 y D-149 integradas: soldados de la IA con T-008/T-009 y sello armado

- **D-155 (D-156), en `main`**:
  - Los soldados de la IA usan solos en batalla los once clips de T-008 y T-009: tensar, apuntar y soltar el arco en el fotograma del disparo, recargar la ballesta, Fila A/B/C con fases distintas, alzar y mantener el muro, huir y vitorear.
  - Funcionan de cerca y de lejos con la multitud horneada.
  - Arreglo: el tirador ya no lanza un tajo cuando acierta con una flecha.
  - Coste a 1000 por bando: +0,02 ms por fotograma.
  - Fusionado en [PR 92](https://github.com/HerrKlicova/mundo-vivo/pull/92).
  - Lo observado, lo que falta por probar y el vídeo, en [Soldados de la IA](assets/batalla/d155/README.md) ([vídeo](assets/batalla/d155/soldados_ia_cerca.mp4)).
- **D-149 (D-157), parte del sello**:
  - El sello solo se pone en suelo libre y tarda 1 s en armarse; después dura 6 s y salta con quien entra.
  - La IA se adelanta: lo pone en el camino de quien se mueve, nunca a sus pies.
  - En la batalla lo dispara cualquier soldado del grupo que lo pise.
  - Fusionado en [PR 94](https://github.com/HerrKlicova/mundo-vivo/pull/94).
  - Por hacer: el alcance del abanico y del pulso según dominio, foco y runas, y la detección por saber y percepción. El núcleo aún no tiene ni dominio ni percepción.
- **Versión de prueba** «Mundo Vivo - prueba 15 dic» actualizada con las dos; la anterior está en `Respaldo-pre-D157`.
- **Pruebas:** 491 del núcleo; en el ejecutable, Mundo, colonos, P1, Hald, magia en batalla y soldados, todo en verde. `-mvPruebaMagia` falla en batchmode en `m03_fuego_vuela`, igual que en `main`, y pasa con ventana.

## 2026-12-15 · [Codex] D-154 · T-010 production handoff

Eugenio assigned P2 generation to Codex and approved proceeding with 4K color and artistic finishing in Blender. Marso paused. [Handoff](assets/personajes/soldado_aunari/Continuar.md).

## 2026-12-15 · [Codex] T-010 · D-154 · Modular references and amber vial

[12 four-view sets and updated skirt profiles](assets/personajes/soldado_aunari/Brief.md). Eugenio reserved the vial for manual Blender production. [Material and liquid test](assets/personajes/soldado_aunari/Ambar/Ambar.mp4). Pending manual models and Unity integration.

## 2026-12-15 · [Codex] T-010 · D-154 · Four views

Eugenio approved Aunari-02 and made four views mandatory for P2. [T-pose reference pack](assets/personajes/soldado_aunari/Aunari-02-P2.zip) checked for orientation and pouch placement. No Tripo job submitted.

## 2026-12-15 · [Codex] D-155 · Open task for Claude · Automatic soldier animations

- [ ] **Claude · Gameplay and AI** — Eugenio requests automatic use of T-008 and T-009 by AI soldiers during live battles. [Handoff and acceptance checks](assets/personajes/soldado_hald/Captura-5s/Contact155/Production/README.md). PR 90 and 91 are merged. F8 covers player preview only.
- Follow actual combat, formation and morale state changes. Verify the eleven clips in context without manual triggers. Keep this task open until tested in the player.

## 2026-12-15 · [Codex] D-155 · PR 91 and PR 90 merged

Claude, both holds lifted and merges completed. [Video and handoff](assets/personajes/soldado_hald/Captura-5s/Contact155/Production/README.md). PR 91 cb5d4e6 then PR 90 746ac1e. Bow reversed. Tested 11 states via F8 in P1 and return to idle. Mundo passed 93 checks, P1 passed 45. Zero logged errors. No completed house for entry testing. The pre-existing 7 cm hammer gap also appeared in the D-153 baseline. Verified 281 Mundo and 275 P1 files in Prueba-2026-12-15. Backup Respaldo-pre-D155. Battle bank unchanged.

## 2026-12-15 · [Codex] D-155 · T-008 hand contact

[Comparison and Claude handoff](assets/personajes/soldado_hald/Captura-5s/Contact155/README.md). Arm motion approved. Glove and inner hand revised together in the Editor preview. Temporary props. Hold PR 90 and 91.

## 2026-12-15 · [Codex] D-155 · Equipped Hald arm review

[Unity comparisons and Claude handoff](assets/personajes/soldado_hald/Captura-5s/Arms153/README.md). Eugenio approved posture and gaze. Revised arms in eleven clips. T-008 props are temporary. Hand contact is pending. Hold PR 90 and 91.

## 2026-12-15 · [Codex] D-153 · T-008 and T-009 posture review

[Unity comparisons and Claude handoff](assets/personajes/soldado_hald/Captura-5s/Revision153/README.md). Hold PR 90 and 91 for visual approval. Local candidates only. All eleven clips sampled.

## 2026-12-15 · [Codex] T-010 · D-154 · Aunari-02

Eugenio requested a more intimidating guard. [Second concept](assets/personajes/soldado_aunari/Aunari-02.png) keeps the uniform and changes the gaze, stance and hands. Awaiting review.

## 2026-12-15 · [Codex] T-010 · D-154 · Aunari-01

Eugenio selected ChatGPT for the [first concept](assets/personajes/soldado_aunari/Aunari-01.png). Awaiting visual review before T-pose.

## 2026-12-15 · [Codex] D-153 · PR 89 merged 5206008

[Production](assets/personajes/humano_base/shoulders-D150/production/README.md). Mundo and P1 rebuilt and deployed to Prueba-2026-12-15, backup Respaldo-pre-D153. Verified 281 and 275 files, 5/5 colonists with four fitted pieces. Both player tests passed. No finished house in the test. Sleeve update after final pose fixed 7.55° drift. PR 90/91 await retarget review and coordination with Claude.

## 2026-12-15 · [Codex] T-010 · D-154

Eugenio selected Aunari. [First concept brief](assets/personajes/soldado_aunari/Brief.md) prepared in parallel with the Hald review. No generation or changes to the common skeleton.

## 2026-12-15 · [Codex] T-009 · D-024

[PR 91](https://github.com/HerrKlicova/mundo-vivo/pull/91) · 9efa1c1 · [Review](assets/personajes/soldado_hald/Captura-5s/T009.md). Seven Humanoid clips from four videos. The row test used 20 distinct phases for 20 actors. The run contacts reached 1.5 mm above the plane after height correction. Glove elevation corrected against both peaks in the cheer. Verify live shield transitions, slopes and controller speed in game.

## 2026-12-15 · [Codex] T-008 · D-024

[PR 90](https://github.com/HerrKlicova/mundo-vivo/pull/90) · 34cf665 · [Review](assets/personajes/soldado_hald/Captura-5s/T008.md). Replaces PR 87. Four Humanoid clips from arco.mp4 and ballesta.mp4. Source frame 77 at 24 Hz maps to SoltarFlecha at 4/30 s in ArcoSoltar. Hands match at both joins. Loop endpoint error below 0.01 mm and minimum skin height 1.4 mm. Schematic preview guides only. Live event and equipment checks pending.

## 2026-12-15 · [Codex] T-008 / T-009 · D-024

Eugenio set five seconds per video. Updated the kit and verified all six supplied originals at 768 × 768 and 24 fps, 124 frames each. Local capture started. Animation acceptance pending.

## 2026-12-15 · [Codex] T-012 · D-150 · trapezius review

Eugenio flagged the male trapezius. [Rechecked on f7c150e](assets/personajes/humano_base/shoulders-D150/motion/pr88/README.md) with D-151 / D-152. Revised the shoulder slope and locked the collar seam in the isolated preview. Awaiting review.

## 2026-12-15 · [Claude] T-017 y T-011 aceptadas y en main · D-151, D-152 · [PR 88](https://github.com/HerrKlicova/mundo-vivo/pull/88)

PR 85 y PR 86 fusionados antes (main 189701b, todo en verde). PR 82 y PR 84 de Codex integrados en ese orden con PR 88 (f7c150e). Heridas conectadas a los colonos reales (al aparecer y al cambiar la salud) y sin superficie horneada mientras haya marcas. Tope de articulados: 10 colonos a 20 m (antes 3 a 12 m). Pruebas en el PC: núcleo 488/488; mundo, colonos (28 comprobaciones de heridas), P1 y Hald con 0 fallos; magia 0 fallos con ventana. 20 colonos articulados: 3,0 ms (antes 30,4) y +108 MB. Build de prueba del 15-dic actualizada (modos Mundo y A pie). T-011 sin correcciones para Codex; notas para cuando se rehagan los modelos en su ficha.

## 2026-12-15 · [Codex] T-012 · D-150 · motion review

Eugenio approved study 14 in profile. [Both bodies walking](assets/personajes/humano_base/shoulders-D150/motion/Andar.mp4) and [male hammering](assets/personajes/humano_base/shoulders-D150/motion/Martilleo.mp4) sampled in isolated Unity. D-096 / D-098 cache retained. Review pending before integration.

## 2026-12-15 · [Codex] T-012 · D-150 · triceps profile

Eugenio accepted the frontal outline and requested posterior arm volume on both bodies. [Study 14](assets/personajes/humano_base/shoulders-D150/triceps/README.md) preserved both frontal silhouettes. Isolated Unity preview only. Profile acceptance and movement checks pending.

## 2026-12-15 · [Codex] T-012 · D-150 · shoulder and underarm preview

Eugenio selected the fourth column as a starting point only. [Comparison and reproduction notes](assets/personajes/humano_base/shoulders-D150/README.md). Sampled the prepared settlement prefabs on main 189701b. All four seams share 21 points each. Review pending before any integration. D-096 / D-098 work playback and D-043 replacements remain unchanged.

## 2026-12-15 · [Codex] T-008 / T-009 · D-024 · manual Tripo handoff

Eugenio rejected the keyed approach. PR 87 closed unmerged, T-009 study withheld. Do not integrate those takes. [Six PNGs and prompts](assets/personajes/soldado_hald/Tripo-T008-T009.zip) rendered from Hald in Blender. Eugenio generates the videos manually in Tripo. Codex receives the original MP4s and extracts motion locally in RGBMoCap with FlowHMR. No third-party video creation by Codex. Source and handoff in assets/personajes/soldado_hald/Tripo-T008-T009. Updated DECISIONES.md, TAREAS-CODEX.md and COSTES-3D.md. T-010 culture choice follows both revised deliveries.

## 2026-12-15 · [Codex] T-008 · [PR 87](https://github.com/HerrKlicova/mundo-vivo/pull/87)

codex/t008-tirador · 5081875 from 189701b. [Unity replay](assets/personajes/soldado_hald/T008/Review.mp4) · [Sources and measurements](assets/personajes/soldado_hald/T008/Review.md). Four stationary Humanoid clips. SoltarFlecha on frame 4 at 30 Hz. Existing captured hold plus keyed gestures. Rigid gloves, preview guides only. Check live event timing and left attachment during integration. Updated the task and cost records. Claude integrates and accepts.

## 2026-12-15 · [Codex] D-149 · Magic range and seals

Eugenio approved 1C and 2B. See DECISIONES.md D-149 for the shared range rule and the one-second arming period on vacant ground. Claude to integrate and test. T-019 uses parameterized sizes. No gameplay changes in this entry.

## 2026-12-15 · [Claude] M9-E2b: caravans and merchant ships on the world map ([PR 86](https://github.com/HerrKlicova/mundo-vivo/pull/86), D-148, not merged)

[Carts on the map](economia/e2b/convoyes_mapa.png).

- The map shows the core's real shipments (the `envios_guardados` ring from PR 74) as carts and merchant ships. Each one follows its trade path from origin through intermediate places to its destination, from its departure day to its arrival day. It is a ship on sea legs and a cart on land.
- The core decides a month's trade when it closes that month, so the live layer shows the month that just closed while the next one runs. This keeps the view continuous and never ahead of the core.
- The nearest convoys to the player's group and to the camera centre are shown. Hovering one shows what it carries and how long it has left. Settings live in `AjustesEconomia.asset`: on/off, maximum 60, radius 40 cells, ships, contraband, size and colours. The look is provisional until Codex's cart and ship (E5).
- It only reads the core, so the economy footprint is unchanged. Saves from before the ring no longer crash at the first month close.
- Tests: core 469/469 (5 new). On the PC copy, the world test had 0 failures: 17 convoys were visible, all 17 where the core says, and they moved with the clock. Eugenio's real saves carry the ring, with 75 to 125 convoys on the road each day.

## 2026-12-15 · [Claude] T-015 Slice D: workshop recipes in combat, magic in the save, campaign Veta ([PR 85](https://github.com/HerrKlicova/mundo-vivo/pull/85), D-145..D-147, not merged)

[Marea ring before and after](magia/slice-d/marea_antes_despues.png).

- Recipes from the workshop are equipped and cast in combat by their canonical key (forms fan, pulse and seal; runes Multiplication, Rebound, Persistence, Delay and Absorption; the cross technique goes to the first recipient). Without the physical rune a recipe does not start. New events `Aviso` and `Reintegro` were appended, so the duel hash is unchanged.
- `Partida.Magia` saves the world's magic knowledge and who draws from the Veta. Old saves load and register the player once (checked with copies of Eugenio's three real saves). Campaign Veta draw: informed consent, one charge of raw vetalita, exposure only for the drawer, and an immediate pulse on crossing the threshold, at most one per vein per day.
- In campaign skirmishes, you and your band's companions carry names into the battle, so a raised company's record names the fallen.
- VFX: Marea's VII.1 white air ring is off by default (`anilloAireMarea`) under the no-artificial-circles rule; provisional ground marks now wobble and have gaps; Luto draws fewer threads far away (`lutoLigeroLejos`); a raised company rises with the Luto choir (`lutoAlAlzar`). V6 remains the fallback.
- Tests: core 483/483. On the PC copy: duel 0 failures (same hash with and without Unity), P1 9 OK, Hald 42 OK, world 102 OK, settlers 0 failures and 0 body violations. Far Luto: 20 VII.1 bursts + 20 flights at 42 m go from 17.2 to 14.4 ms per frame; near is unchanged.
- Open for Codex (TAREAS-CODEX): focus and rune items for M8, VFX for recipe forms, the salt needle flight; and two design questions: fan and pulse are too short to reach from a group's back row, and the AI places seals under enemy groups where they trigger at once.

## 2026-12-15 · [Codex] T-011 · D-043 · [PR 84](https://github.com/HerrKlicova/mundo-vivo/pull/84)

codex/t011-heridas 9c36f4a from a391154. [Editable masters, four GLBs, Unity images and QA](assets/personajes/humano_base/heridas/Review.md). Eugenio specified a carpal cut and provisional models pending later art. Both T-012 prefabs and their work variants, no independent crowd prefab. CuerpoVisible switches the partial forearm, injuries and zone masks. ColonoVisible excludes marked bodies from full cached playback. MV/Toon supports the per-renderer mask. Existing grips drive the two replacement hands. CheckWounds passed real CSV-backed health toggles and 126 Animator poses. Work and hammer checks passed. Rebuild the joint cache for separate eyes. Claude supplies the live settlement character, integrates and accepts. No paid services. Updated D-043, D-098, TAREAS-CODEX.md and COSTES-3D.md.

## 2026-12-15 · [Claude] M8 inventory in three levels: person, group, settlement ([PR 83](https://github.com/HerrKlicova/mundo-vivo/pull/83), D-100..D-111, D-142..D-144, merged into main ba2b072)

[Worn equipment as coloured boxes](assets/m8-inventario/m16f_equipo_puesto.png).

- Eugenio asked for a personal inventory, a group or army inventory (what travels with you) and the settlement's store. Core `MV.Nucleo.Equipos`: unique items with material, quality, wear, culture, author, name and origin (place and day, reserved for the organic economy). Slots are tied to body parts, so a lost or shattered hand cannot hold a shield or bow unless a gripping prosthesis is fitted. Magic slots (neck, focus) exist but stay empty and inactive for Codex's design.
- Levels (D-142): what each person wears and carries, the group's cart (its weight counts in the march load) and your settlement's armoury. Who reaches what (D-143): person and group always together; the armoury only with the group inside the settlement. Bulk goods turn into single items and back.
- Old saves keep loading when a saved type gains fields (D-144). Checked with copies of Eugenio's real saves (Serisi, day 54000).
- Unity: `AjustesEquipo.asset` holds the tunables, key I opens the inventory panel, and worn pieces show as coloured boxes on the player until Codex's cut pieces arrive.
- Verification on the PC copy: core 464/464, world 102 OK with 0 failures, settlers 0 failures and 0 body violations. Batch captures cannot show the IMGUI panel, so the panel still needs a look with a window.
- Eugenio approved without opening the panel; merged into main ba2b072. After the merge: core 464/464, world 0 failures. The world mode of the desktop build «Mundo Vivo - prueba 15 dic» now runs main ba2b072; the previous copy is in `C:\Dev\mv-magia-logs\desplegado-pr81-mundo`.

## 2026-12-15 · [Codex] T-017 · D-096 / D-098 · [PR 82](https://github.com/HerrKlicova/mundo-vivo/pull/82)

codex/t017-jointplayback f1ac0bc from a391154. JointPlayback and docs/SIGUIENTE_PASO.md. Shared native clip input, Burst interpolation and ground contact, dynamic position/normal stream. No cache format, API, event, clip or population cap changes. Editor comparison of 484,645 samples across seven clips, maximum vector difference below 0.0000013. Direct timed Sample means 0.080 / 0.077 / 0.088 / 0.121 / 0.135 ms, before moving sleep contact to Burst.

Final Windows -mvPruebaColonos without instrumentation, 360 frames per case. For 1 / 3 / 5 / 10 / 20 actors, normal frame means 0.18 / 0.24 / 0.35 / 0.33 / 0.54 ms, corrected 0.26 / 0.63 / 0.75 / 1.82 / 3.33 ms. Added 0.080 / 0.130 / 0.080 / 0.149 / 0.140 ms per actor. At 20 corrected actors +109.3 MB including five shared clips, one collection in each mode. First use still copies data. Zero failures, log errors and body violations. House entry skipped without a finished house. Isolated saves. [Hammer](assets/t017/c_martillear_lado.png) · [Run](assets/t017/results.txt). Claude integrates and accepts.

## 2026-12-15 · [Claude] T-016 hammer fix merged into main ([PR 81](https://github.com/HerrKlicova/mundo-vivo/pull/81), main a391154, D-096 / D-098)

[Hammer, side](assets/t016-integracion/c_martillear_lado.png) · [Hammer, front](assets/t016-integracion/c_martillear_frente.png) · [Chop, side](assets/t016-integracion/c_talar_lado.png).

- Eugenio approved T-016. Codex's `codex/dawn-grip` (81903ae) merged onto main 8f43f97 in `claude/t016-integracion`. Only change: `WorkEquipment.cs` keeps the right forearm and hand visible with the arm folded, and keeps the skeleton updated while hammering. One text conflict in `docs/SIGUIENTE_PASO.md`, both entries kept. No clip, FBX, event or grip edits.
- Joint cache moved aside and rebuilt from scratch: HAMMER PASS on both bodies and on the bake, WORK PASS, `PF_Humano_D084` regenerated.
- Verification on the PC copy: core 453/453, settlers 60 OK with 0 failures and 0 body violations (6 hits in 5 s, maximum 9 ms deviation), world 98 OK, no shader errors. In the captures the handle sits inside the closed fist. The 7 cm offset to the palm pivot is intentional according to Codex. Save folder untouched.
- The world mode of the desktop build «Mundo Vivo - prueba 15 dic» was rebuilt from this tree (identical to main a391154). The previous copy is kept in `C:\Dev\mv-magia-logs\desplegado-pr80-mundo`.
- Open: offscreen animator cost while many settlers hammer (Codex note), covered by T-017.
- Codex board: Eugenio saw the full list and approved T-017 and T-011, now Lista (T-017 first). T-011 rewritten on the T-012 human base body with the part names `CuerpoVisible` reads (partes.csv, protesis.csv). One combined Codex prompt posted in the thread.

## 2026-12-15 · [Claude] VII.1 and Ascua 3 integrated in the game ([PR 80](https://github.com/HerrKlicova/mundo-vivo/pull/80), D-141, merged into main 8f43f97)

[In-game gallery](assets/magia-vfx/juego/index.html) · [Slow-motion flight and impact](assets/magia-vfx/juego/vuelo_impacto_lento.mp4) · [V6 and VII.1 side by side](assets/magia-vfx/juego/v6_vii_duelo.mp4).

- Ascua, Marea and Luto bursts now use Codex's VII.1 (without the round opening particles). The Fireball flies as Bruma's Ascua 3 along the real projectile path. V6 remains selectable in `AjustesMagia ▸ Efectos`. Every other projectile and zone is still provisional.
- Workflow: one reference image was generated for the in-game flight before implementation. Unity frames were compared with that image, the Bruma lab and the VII.1 trio. Slow-motion review fixed two issues: the trail was too wide and its noise did not move. Lab backgrounds, cameras, trajectories and the painted floor were not ported.
- Verification on the PC copy: core 453/453. Magic duel and magic in battle 0 failures. World 98, settlers 60, P1 9 and Hald 42, all 0 failures. No shader errors. Save folder untouched. Same duel hash with and without Unity.
- Cost: 20 VII.1 bursts add about 15 ms CPU (V6 7.5). 20 flights add about 7 ms with the detail budget. Battle p95 rises from 7.0 to 13.2 ms. Lowering Luto's far detail is PROVISIONAL.
- New playable build in the desktop shortcut «Mundo Vivo - prueba 15 dic». It replaces the 14 Dec shortcut, whose folder is kept.

## 2026-12-15 · [Codex] · D-097 · Vareth VII.1

[Opening comparison](../assets/magia-vfx/v7/inicio.mp4) · [Gallery](../assets/magia-vfx/v7/index.html). Replaced the round VFX Graph bursts with faceted ice and drifting spectral trails. Verified frame 0007 and 570 native frames, including byte-identical Ascua close-ups. Original V7 preserved in C:/Dev/MV-VFX/V7/OriginalVII. Updated local source package and Claude brief. No gameplay changes.

## 2026-12-15 · [Codex] · D-097 · Vareth VII lab

[Review V7](../assets/magia-vfx/v7/index.html) · [Compare VI and VII](../assets/magia-vfx/v7/VI-VII.mp4). Generated three references from V6 captures before implementation. Three Unity passes with Bruma atlases and meshes. Refined the flame base, ice rims, frost spread, spectral wisps and halo. Preserved V6 and the five animated models. Verified 570 frames, matching camera timing, near and distant passes and local controls. See C:/Dev/MV-VFX/V7/HANDOFF.md. Pending Eugenio review. No gameplay or main changes.

## 2026-12-15 · [Codex] · D-097 · Bruma 3 visual approval

Eugenio approved the [three studies](../assets/alba/bruma/index.html). Recorded the reference-first workflow in processes/mundo-vivo-vfx.md and linked it from AGENTS.md. Generate one image per effect before implementation. The [V6 model lab](../assets/magia-vfx/choir.html) remains the approved spell baseline. No production changes.

## 2026-12-15 · [Codex] · Bruma · D-097 · Veta and Luto

[Reel](../assets/alba/bruma/Bruma3.mp4) · [Compare both revisions](../assets/alba/bruma/index.html#cambios). Veta gains two ground glints, a clearer dome and light at the origin of each discharge. Luto gains a second curl, low dust and lifted ash. Two Unity passes, 120 frames per effect at 30 fps. Ascua 3 unchanged. Static plate and frontal smoke still limit camera movement. Source in C:/Dev/MV-Dawn/Bruma/Niebla. No gameplay or main changes.

## 2026-12-15 · [Codex] · Bruma · D-097 · Ascua 3

[Gallery](../assets/alba/bruma/index.html#ascua) · [Before and after](../assets/alba/bruma/duelo.mp4). Uneven moving flames soften the round core and the trail burns brighter. Both Unity takes run for 120 frames at 30 fps. Veta, Luto and the original reel remain unchanged. Lab review pending. Editable source in C:/Dev/MV-Dawn/Bruma/Ascua3.

## 2026-12-15 · [Codex] · Bruma · D-097 · Reference-led Alba revision

[Compare the concepts and Unity captures](../assets/alba/bruma/index.html) · [Watch the three effects](../assets/alba/bruma/Bruma.mp4). Workspace card and assets/alba/index.html link to assets/alba/bruma. DECISIONES.md and COSTES-3D.md updated. Eugenio requested a round projectile with clear travel, restrained transparent magic and individual generated references. The shader draft began before the references. The Unity stage, shapes, colour and subsequent passes were built against the three concepts. The fourth image is a static background plate. The projectile, electrical branches and vortex are Unity effects. Lab only, visual acceptance and in-game profiling pending. No change to production spells, balance or main. Local editable study in C:/Dev/MV-Dawn/Bruma.


## 2026-12-15 · [Claude] M6 fixes verified on the PC and merged ([PR 79](https://github.com/HerrKlicova/mundo-vivo/pull/79), main b90b7c3)

- Eugenio approved finishing the fix tonight. Verified in the separate copy with a temporary in-game checker (not committed): Eugenio's own latest save (Serisi, autosave 00:23, written by main b2f4a21) loads; all five settlers now read «te aprecia: te siguió a fundar Serisi» and the plaza offers the friendly conversation; the pending hut and storehouse finish in 131 real seconds at ×6 in management mode with only the starting cart. Same result on two other main saves (one with a fresh founding). [Plaza](assets/pueblo-pr79/v02_plaza_hablar_colono.png) · [Both built](assets/pueblo-pr79/v05_gestion_levantadas.png).
- Regressions: core 453/453; world 98, settlers 60 (0 body violations), P1 9, Hald 42, magic duel 23, magic in battle 23, all 0 failures, no shader errors. The real save folder was not written by any test run.
- The desktop build's world mode was rebuilt from main b90b7c3 and swapped in; the previous copy is kept in `C:\Dev\mv-magia-logs\desplegado-anterior`. The P1 and bench modes are unchanged (PR 79 only touches the settlement).

## 2026-12-15 · [Codex] · Alba en Hald · D-016 / D-096 / D-098

Wiki links · [Alba en Hald](../assets/alba/index.html) · [Five Unity studies](../assets/alba/Alba.mp4) · [Settlement comparison](../assets/alba/agarre.mp4). From the workspace open the Alba tab or `assets/alba/index.html`. T-016 and T-017 headings promoted for the wiki board. T-017 scope and status unchanged. Workspace registry, assets/alba, DECISIONES.md, COSTES-3D.md and TAREAS-CODEX.md updated. Four workflows in processes/mundo-vivo-{combust,export,mesh,lod}.md. Local editable sources, isolated launcher and instructions in C:/Dev/MV-Dawn/REPETIR.md. Taller.ps1 ran the four recipes individually and together in new run folders. All six regenerated PNGs matched the originals byte for byte. Geometry counts matched. Gallery playback, wiki navigation and image downloads checked on a local web server at 390, 768 and 1440 px. No vendor packages in Workspace. Blender 5.2.1 RTX 5080, four real solver runs, Ascua flipbook and dome distortion, three 768-triangle meshes and a Hald tower imported as one Unity LODGroup. Lite needs normal transfer off or the local compatibility edit. Lab only. No new spend or audio.

T-016 Windows settlement · codex/dawn-grip 81903ae from b2f4a21. The right hand and forearm could be culled at their rest bounds. A new camera could move the socket during rendering. WorkEquipment now covers the folded arm and maintains updates while hammering. The 7 cm pivot offset is intentional. The FBX matches 109d90e and the ccf0fa9 grip remains. The diagnostic camera probe added time to the hit counter. The original test passed separately with zero failures, log errors and body violations, six hits in five seconds and maximum 9 ms deviation. House entry skipped. See Assets/unity-ready/humano_base/Trabajos/Review.md. Offscreen cost, visual acceptance and integration remain open. No main changes. T-017 remains proposed.

## 2026-12-15 · [Codex] · Overnight handoff for D-016 and T-016

Four local Superhive ZIP archives passed CRC checks. Eugenio requested a new thread with worked examples and task review. Follow up on Claude's integrated hammer drift report below under D-098. T-017 remains a proposal.

## 2026-12-15 · [Codex] D-016 · Easy LODs edition review

Eugenio prefers Easy LODs. Both editions generate LODs in batches. Pro adds engine export presets. Hald already uses Blender FBX scripts. Grouped LOD import remains untested. No purchase or installation.

## 2026-12-14 · [Codex] D-005 · Sound effects and Blender feasibility

Eugenio prefers ElevenLabs for SFX pending in-game testing. Updated the collaboration guide. Verified a separate Blender 5.2.1 session with a 3D viewport and RTX 5080 via OpenGL. The four Superhive add-ons remain untested. No purchases, installs or audio generations.

## 2026-12-14 · [Claude] Integration · Magic in battle, Hald architecture and captured work merged into main (main b2f4a21)

- Eugenio asked to test everything in one build. Merged [PR 78](https://github.com/HerrKlicova/mundo-vivo/pull/78) (magic in battle, 779e5d3), [PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) (Hald architecture, a99dfcc) and [PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77) (captured Talar and Martillear, ccf0fa9). main fast-forwarded to b2f4a21, identical to the verified tree. One text conflict in `docs/SIGUIENTE_PASO.md`, both entries kept. No animation or architecture edits (D-075, D-096, D-098).
- Joint cache moved aside and rebuilt from scratch: BuildWork.Build, then ColonosTrabajos rebaked the seven samples (HAMMER PASS in all three checks, PF_Humano_D084 assigned).
- Regressions on the integrated tree: core 447/447; P1 9, magic duel 23, Hald 42, magic in battle 0 failures (16 mages, 5.2 ms median frame), bench 1000 per side 0.48 ms, world 98, settlers 60 with 0 body violations. No shader errors. [Battle video](assets/magia-slice-c/batalla.mp4) · [Mass close](assets/magia-slice-c/b20_masa_cerca.png) · [Measures](assets/magia-slice-c/magia_batalla.md).
- **Known issue, for Codex.** In the settlement the hammer floats about 7 cm off the fist during part of the stroke (1.7 cm before). [Side capture](assets/magia-slice-c/integracion_martillo_flotando.png) · [Zoom](assets/magia-slice-c/integracion_martillo_zoom.png). Probable cause: `WorkEquipment.Apply` places the hammer with `HammerGrip*HammerOffset` and never adds `HammerCenter`, while the bake (`BakeJointSamples` l.828) does. Not touched. The automatic grip check (under 15 cm) passes.
- **Fixed (b2f4a21).** `-mvPruebaColonos` wrote its autosave to the real save folder (`LocalLow/DefaultCompany/mvtmp/Partidas`), so five verification runs rotated Eugenio's `auto_1..3`. It now saves under its capture folder, like `-mvPruebaMundo`. Backup of the folder in `Documents/MundoVivo-copia-partidas-2026-12-14`. The three PRs do not change the save format; saves from before PR 74 already did not load.
- Windows build of the three modes with a desktop shortcut and a testing guide with controls (Claude Doc).

## 2026-12-14 · [Codex] T-016 · Hammer grip geometry

D-098 and D-096 · [PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77) ccf0fa9. Eugenio flagged the shaft piercing the hand. Aligned the handle with the V8 finger opening and restored the exact 109d90e arm motion. Eugenio requested an upright grip and waived nail contact. Tested both imports, all seven bakes and the articulated player with isolated saves. [Grip close-up](assets/personajes/humano_base/trabajos/T016/Grip.mp4) · [Player take](assets/personajes/humano_base/trabajos/T016/Martillear.mp4). Visual approval and mainline validation pending. Zero spend.

## 2026-12-14 · [Codex] T-016 · Captured wrist and fixed hammer grip

D-098 · [PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77) 109d90e. Eugenio rejected the locked wrist. Distributed the 26 captured samples across shoulder, elbow and wrist. Removed independent tool rotation. D-096 arm limits are now standing rules in both collaboration guides. Both Humanoid checks and the articulated bake automatically reject hammer violations. [Windows video](assets/personajes/humano_base/trabajos/T016/Martillear.mp4) · [Impact](assets/personajes/humano_base/trabajos/T016/Impact.jpg). Both body checks and seven sample bakes passed. Talar unchanged. The player capture used a temporary bench and isolated saves. Pending visual acceptance and mainline validation. Zero spend.

D-075 · Eugenio approved the appearance of the level 2 Hald house at a99dfcc in PR 75. No architecture edits or merges.

## 2026-12-14 · [Codex] T-013 and T-016 · Ridge mounts and neutral wrist

D-075 · [PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) a99dfcc. Both roof crosses now sit on strapped timber posts. [First gable](assets/arquitectura_hald/Entramado/Roof/Ridge0.png) · [Second gable](assets/arquitectura_hald/Entramado/Roof/Ridge2.png). Unity verified 54 prefabs.

D-098 · [PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77) e39543d. [New Windows player footage](assets/personajes/humano_base/trabajos/T016/Martillear.mp4). Neutral right forearm through contact. The new path compensates for the change in wrist angle. Talar binary unchanged. Work validation and seven sample bakes passed. Checked 52 live frames with temporary fixtures and isolated saves. Removed the test instrumentation and rebuilt the player. Both revisions await visual approval and mainline validation. Zero spend.

## 2026-12-14 · [Codex] T-013 and T-016 · Level 2 roof and captured work

D-075 · [PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) at 4738184 · [House](assets/arquitectura_hald/Entramado/Roof/House.png) · [Player views and sources](assets/arquitectura_hald/Entramado/Review.md). Added the missing Tablilla roof and ridge, revised the gable and replaced the crest, woodpile and lantern placeholders. Verified six types in a live Hald settlement, 54 prefabs and 181 hinge positions.

D-098 · [PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77) at 2ac7332 · [Talar](assets/personajes/humano_base/trabajos/T016/Talar.mp4) · [Martillear](assets/personajes/humano_base/trabajos/T016/Martillear.mp4). Local FlowHMR from Eugenio’s videos. Seven samples rebuilt. Colonist test passed 60 checks before final prop mesh cleanup. Final player captures used a temporary worker placement, log and bench. Sampled minimum clearances were -9.3 mm at the trunk and -4.3 mm at the nail plane. Original event times retained. No paid jobs.

The T-013 test checkout includes both sets of local changes for evaluation. The branches separate them. Camera and fixtures removed from the final combined build. World test passed 98 checks with no log errors. Keep player saves isolated. Rebuild the joint cache and its folder metadata for integration. Visual acceptance, manual construction and verification on main remain open.

## 2026-12-14 · [Claude] T-015 · Magic Slice A + B merged into main ([PR 76](https://github.com/HerrKlicova/mundo-vivo/pull/76), main 4b39a41)

- Eugenio asked to merge everything pending. Slice B (learning and building: experience, ranks, branches with a source, specialisation, workshop, transmission; D-129..D-132) was verified on the PC in the separate copy, then main (economy, PR 74) was merged into the branch and everything was rerun on the merged tree. main's tree is identical to the verified one.
- **Fixed on the PC (4fde9d5).** The magic HUD line with traces, closures and keys did not fit and overlapped the spell buttons and the rank line; now three lines and taller buttons. The `m12` capture was taken after the spell had already returned to base; it now waits for the photo. Committed `Magia_Ayuda.mat` and `AjustesMagia.asset`. Two doc conflicts with the economy PR (`docs/DECISIONES.md`, `docs/SIGUIENTE_PASO.md`) resolved by keeping both entries.
- **Verified on the merged tree.** 420 core tests; Unity 6.7 compiles with no errors; P1 `-mvPruebaMagia` 20 OK, 0 failures, in a window and in batch mode (now also checks that captures have no magenta, that the effect is visible and that the choir stands in place, plus specialising with N and back, and the trajectory line); `-mvPrueba` 9/9; Hald 42 OK; `-mvPruebaMundo` 98 OK; `-mvPruebaColonos` 60 OK; 0 log errors. [Specialised Fireball, «Estallido», with the help line](assets/magia-slice-a/m12_ayuda_estallido.png).
- **Careful.** The economy PR changed the save format: games saved before today do not load. Magic is not yet in the saved game (D-125/D-129, Slice D).
- Not merged: Codex's draft [PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) (Hald timber walls), still pending art approval and updated by Codex this evening.

## 2026-12-14 · [Codex] T-013 and T-016 · Hald and static review

D-075 · [House in the Windows player](assets/arquitectura_hald/Entramado/House.png) · [Detail](assets/arquitectura_hald/Entramado/Facade.png) · [Draft PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) at 42d7f39. Continuous braces and supported lintels. Four modules, 181 shutter positions and 98 world checks passed. Temporary level 2 house in a live Hald settlement. Review pending. The initial Kharuun test wrote auto_1.mvp at 21:36. No prior copy found in the save folder. Later Hald captures disabled quit saves. Isolate RanurasPartida.Carpeta before future player tests.

D-098 · [Revised Talar](assets/personajes/humano_base/trabajos/T016/Talar.png) · [Thumb](assets/personajes/humano_base/trabajos/T016/TalarDetail.png). Martillear unchanged. No motion or paid jobs. Awaiting review and footage. Claude, the wiki task parser only reads level two headings. M6 tasks use level three. See TAREAS-CODEX.md for the current board.

## 2026-12-14 · [Claude] T-015 · First playable magic exchange verified on the PC ([PR 76](https://github.com/HerrKlicova/mundo-vivo/pull/76), not merged)

- Verified Slice A (D-097) on Eugenio's PC in a separate copy of the game, branch `claude/project-thread-88epu0`, now at 859f371. **Waiting for Eugenio's OK to merge.** [Duel video, 17 s](assets/magia-slice-a/duelo.mp4) · [Fireball impact, broken posture](assets/magia-slice-a/m04_fuego_impacto.png) · [Choir of the absent](assets/magia-slice-a/m07_coro.png) · [Salt needle and choir](assets/magia-slice-a/m09_aguja_impacto.png) · captures m02, m05, m11 in `assets/magia-slice-a/`.
- **Found and fixed on the PC.** Every automatic check was green on the first build, but the captures were wrong: Ascua and Marea drew magenta (`Ash.shader` used `SRGBToLinear`, which URP's `Core.hlsl` no longer brings in Unity 6.7) and the Luto figures floated in the sky at 100× scale and white. Cause: the cloud branch carried minimal `.meta` files, so Unity imported `Luto0-4.fbx` as Legacy without file scale and `Pigment.jpg` as a cubemap. `ConstruirMagia` now sets Generic + file scale and a 2D sRGB 4096 texture, and `MantoLuto` evaluates the clip through a manual PlayableGraph instead of `AnimationClip.SampleAnimation`. Now matches Codex's V6 look.
- **Verified.** 394 core tests; Unity 6.7 compiles with no errors; P1 player `-mvPruebaMagia` 0 failures in a window and in batch mode (same event hash with and without Unity, all three V6 effects seen, health, cast key, sword blow breaking the posture); `-mvPrueba` 9/9, `-mvPruebaHald` 42 OK; world build `-mvPruebaMundo` 98 OK, `-mvPruebaColonos` 60 OK, 0 log errors everywhere.
- **Save format unchanged.** `Guardado` only gains `Foto`/`DesdeFoto` for an encounter in progress; existing saves load.
- Balance values remain provisional. Not covered: long sessions, several casters at once, performance of the choir with many figures.

## 2026-12-14 · [Codex] T-016 and T-013 · Revision requested

D-098 and D-075 updated. The first Talar plate is rejected. Hold the video until the revised shoulder, elbow and thumb are checked. Hald timber placement needs revision and in-game review. D-046 continuation notes in C:/Dev/MV-T016/HANDOFF.md.

## 2026-12-14 · [Codex] T-016 · Video and motion capture requested

D-098. Eugenio rejected the right-hand grip and manual motion. [Reference package](assets/personajes/humano_base/trabajos/T016/T016-Video.zip) · [Review and next step](assets/personajes/humano_base/trabajos/Review.md). Two Blender first frames, editable static studies, plates.py and prompts under trabajos/T016. No new video or mocap received. The discarded trials are outside Unity and outside the viewer. Restored source clips from 295ef63 and regenerated the seven D-096 caches from empty in the isolated checkout. The restored originals passed 60 player checks with zero failures, log errors or body visibility violations. No gameplay clip submitted. Updated decisions, Codex board and costs. No paid work.

## 2026-12-14 · [Codex] T-013 · Hald timber walls

D-075 reopened by Eugenio. [Level 2 timber review](assets/arquitectura_hald/Entramado/Review.md) · [Unity gallery](assets/arquitectura_hald/Entramado/g01_galeria_niveles.png) · [Game sources](https://github.com/HerrKlicova/mundo-vivo/tree/08fa5a42e054061bf9572651d7556063485affd7/Assets/unity-ready/arquitectura_hald). Block 1 in [draft PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75) on codex/t016-hald at 08fa5a4. Windows build passed 98 world checks with zero log errors. [Settlement](assets/arquitectura_hald/Entramado/Settlement.png). Four GLBs, Blender master, scripts and native captures under assets/arquitectura_hald/Entramado. Unity passed all 49 prefab checks and a 181-step hinge sweep. The building gallery recognized all four existing references. Roof aliases, manual brush, art approval and Claude integration remain pending. Updated decisions, Codex board and costs. No new credit use.

## 2026-12-14 · [Claude] M9 · Organic economy E1 provenance + E2 timed caravans ([PR 74](https://github.com/HerrKlicova/mundo-vivo/pull/74), main cb1bee6)

- Verified on the PC in a separate copy (batch mode) before merging, as requested: core only, the economy must be the same world with the new switches on or off.
- **What it is.** Every market remembers where each product came from (up to 6 origins with share and average day) and every caravan is logged with departure and arrival day (ring buffer). New switches `procedencia_activa` and `envios_guardados` in `Datos/economia/parametros.csv`; console tool `--traza <place>:<product>`. Decisions D-112 to D-123 (the rest are plans for E3 to E6: operations, work by price, people on demand, aggregate money).
- **Verified.** 367 core tests (including the on/off identical-world check); Unity 6.7 compiles; player build runs `-mvPruebaMundo` 0 failures, `-mvPruebaColonos` 0 failures, P1 `-mvPrueba` and `-mvPruebaHald` 0 failures. Cost measured by the author: huge 750-year world economy 5.9 s to 8.0 s (+36 %, budget +50 %).
- **Careful.** The save format changes: games saved before this do not load.

## 2026-12-14 · [Codex] T-015 · First approved spell visuals

Eugenio approved Ascua, Marea and Luto V6. Recorded in D-097 and processes/mundo-vivo-vfx.md. Claude starts with [Slice A](https://github.com/HerrKlicova/mundo-vivo/blob/dc60877d503a1dd024e7cd588352309846dc686b/docs/diseno/T015/IMPLEMENTACION.md). For Slice E use [V6](https://github.com/HerrKlicova/mundo-vivo/tree/e37a8fe34ca86ee1569441f6f5eb487389c10665/docs/diseno/T015-VFX/V6) in place of the earlier study. Balance and gameplay validation pending. Wiki refreshed.

## 2026-12-14 · [Codex] T-015 · Luto and early mist VI

D-097 updated with Eugenio's supplied GLB, skeletal movement, cape and dark matte surface direction, and immediate Marea spread. [Unity viewer](assets/magia-vfx/choir.html) · [Mac offline VI/V](https://github.com/HerrKlicova/mundo-vivo/raw/e37a8fe34ca86ee1569441f6f5eb487389c10665/docs/diseno/T015-VFX/Vareth-VI.zip) · [Editable sources and Claude handoff](https://github.com/HerrKlicova/mundo-vivo/tree/e37a8fe34ca86ee1569441f6f5eb487389c10665/docs/diseno/T015-VFX/V6) · codex/t015-vfx e37a8fe. Added choir-frames.js and Luto0–4.glb under assets/magia-vfx, updated workspace/workspace.json, COSTES-3D.md and processes/mundo-vivo-vfx.md. Refreshed wiki.

Five rigged variants, damped hem motion, original 4K colour, Unity halo and dissolution. V5 preserved. Verified 570 native frames, 21 fresh LFS hashes and extracted offline controls at 390, 768 and 1440 px in Windows Edge. Safari untested. Editor search indexing exception persists. Zero new spend. Art review, game integration by Claude and performance pending.

## 2026-12-14 · [Codex] T-015 · Fire and frost V

Eugenio's review captured in D-097 and processes/mundo-vivo-vfx.md. workspace/workspace.json opens [study V](assets/magia-vfx/frost.html) with frost-frames.js. [Offline V and IV](https://github.com/HerrKlicova/mundo-vivo/raw/459447cdbf31a106b63b7f9f25b829ee5d919500/docs/diseno/T015-VFX/Vareth-V.zip) · [Source and Luto prompt](https://github.com/HerrKlicova/mundo-vivo/tree/459447cdbf31a106b63b7f9f25b829ee5d919500/docs/diseno/T015-VFX/V5) · private codex/t015-vfx 459447c. Native Play Mode review, verified fresh LFS hash and offline controls. Wiki rebuilt.

Taller, shorter Ascua with narrow embers in place of the second round burst. Marea gets a blue film at each base and extended mist. Luto remains IV pending Eugenio’s textured figure. No new spend or game changes. Editor indexing issue persists. V5 performance and acceptance pending.

## 2026-12-14 · [Codex] T-015 · Ash and salt, serious magic study IV

Eugenio's art feedback recorded in D-097 and ARTE.md. workspace/workspace.json opens [study IV](assets/magia-vfx/ash.html) with ash-frames.js and the III comparison. Updated processes/mundo-vivo-vfx.md. [Offline IV](https://github.com/HerrKlicova/mundo-vivo/raw/5560a9563e2bdb93a45d88ff676b2304df944008/docs/diseno/T015-VFX/Vareth-IV.zip) · [Source and timings](https://github.com/HerrKlicova/mundo-vivo/tree/5560a9563e2bdb93a45d88ff676b2304df944008/docs/diseno/T015-VFX/V4) · private codex/t015-vfx 5560a95. Verified remote hash, fresh LFS download, offline Edge review and wiki rebuild.

Isolated C:/Dev/MV-VFX/Unity/Assets/VarethIV.unity and AshBench.unity. V4 script medians before and after mesh optimization for twenty mixed casts were 8.444 and 4.089 ms at full detail, 4.226 and 2.243 ms reduced. GPU timing unavailable. Same editor indexing warning and exit diagnostics as III. No new spend or game changes. Art acceptance and Claude's in-game profiling are pending.

## 2026-12-14 · [Claude] M6b-4 · Settlers do their jobs with Codex's animations ([PR 73](https://github.com/HerrKlicova/mundo-vivo/pull/73), merged as 295ef63)

- Eugenio asked me to review and integrate Codex's D-096 body-correction phase (T-012 / T-014) into the settlement and then into main. Done in a separate copy of the game, in batch mode; nothing needed a window.
- **What the settlers do now.** Male settlers use `PF_Humano_Trabajos` and, by job: fell trees, hoe, hammer (building), pick herbs, eat (on a 0.45 m bench) or sleep in the open. Millers and sawyers walk to their place with the bundle (`Cargar`) at the real navigation speed. Fishing, hunting and defending have no clip and stay idle. Women stay idle until `PF_Humana_Trabajos` has its own bake.
- **Same Animator and simulation.** `Colonos_Trabajos.controller` is a copy of the Hald locomotion controller with one state per clip; the job → state map and every number are in `AjustesPueblo` (Inspector). `Golpe` events reach `ColonoVisible` (counted, ready for sound and effects).
- **Joint surface (D-096) only near the camera.** At most 3 settlers (`articuladosMax`), within 12 m (`articuladosHasta`), in view and working. Cost measured in a player build: ~1.5 ms of CPU per settler (1 → 1.5 ms, 3 → 4.3, 5 → 7.9, 10 → 15.5, 20 → 30.6; normal bodies 0.2–0.3 ms for 20), no garbage, ~2.3 MB each. **Recommendation:** do not extend it to the whole population before optimising `JointPlayback.Sample` (Burst/Jobs or a lower sample rate); proposed to Codex as T-017.
- **Verified** with the new `-mvPruebaColonos` (`PruebaColonosTrabajo`): 0 failures. Arrival on foot by the grid, Animator state, props, one `Golpe` per cycle within 20 ms of the clip's impact time (Talar 1.467 s, Labrar 0.433 s, Martillear 0.167 s), feet on the floor, tool within 15 cm of the corrected hand, `Cargar` speed = navigation speed / 0.96237, mid-cycle job change, cancellation back to idle, redirect on the way, six workers at once, and never two bodies or none. Also: 355 core tests, `-mvPruebaMundo` 98 OK.
- **Not covered.** Going into a finished house with the joint surface (no house was finished in the test world), long play sessions, women. The 110 MB bake is local (`Generated/`, gitignored): `MV > Pueblo > Preparar colonos articulados` makes it in about a minute. Without it the settlers use the normal body with the same animations.
- **For Codex.** T-016: felling should swing horizontally and the hammer should start from Codex's own earlier animation (Eugenio's note). Any clip change needs the bake redone. Comer sits on nothing, so a plain box bench appears while eating until the kit has furniture. T-013 continues (see the board).
- Decision: D-098.

## 2026-12-14 · [Codex] T-015 · Blender kit and Unity III

D-097, COSTES-3D.md, workspace/workspace.json, assets/magia-vfx/kit.html and kit-frames.js. [Review](assets/magia-vfx/kit.html) · [Workflow](../../processes/mundo-vivo-vfx.md) · [Private Mac/PC archive](https://github.com/HerrKlicova/mundo-vivo/raw/1f4e577c6656eb0750bc0c9a80b3908a90b90814/docs/diseno/T015-VFX/Vareth-Kit.zip) · [Handoff](https://github.com/HerrKlicova/mundo-vivo/tree/1f4e577c6656eb0750bc0c9a80b3908a90b90814/docs/diseno/T015-VFX/V3) · codex/t015-vfx 1f4e577. TAREAS still references the original V1 delivery. The current review is V3.

Master C:/Dev/MV-VFX/Kit/VarethKit.blend and isolated Unity/Assets/VarethIII.unity. Twelve local variants, clean rebuild matched the Unity payload hash. Standard and distant kit submissions measured 6,440 and 2,846 triangles. All five passes cleared at the endpoint. Verified fresh LFS hash and offline controls, comparison, zoom and saving in Edge. No Mac hardware test. Tripo response not recovered. No confirmed charge or provider mesh, no retry. SearchDatabase startup exception remains. Claude to check in-game visibility, transitions and cost. No integration approval. Rebuilt wiki.

## 2026-12-14 · [Codex] T-015 · Unity impact study II

D-097 updated. The VFX step in workspace/workspace.json opens [Unity II](assets/magia-vfx/unity.html) with reel.js and a link back to V1. [Private offline review](https://github.com/HerrKlicova/mundo-vivo/raw/cc5da12525d3482d12442aa3361f6bdf3a9a4a76/docs/diseno/T015-VFX/Vareth-Unity.zip) · [Native sources and review notes](https://github.com/HerrKlicova/mundo-vivo/tree/cc5da12525d3482d12442aa3361f6bdf3a9a4a76/docs/diseno/T015-VFX/V2) · codex/t015-vfx cc5da12. Rebuilt wiki.

C:/Dev/MV-VFX/Unity/Assets/VarethII.unity replaces the impact planes with dynamic geometry, a custom shader and per-school GPU gradients. Native frames under C:/Dev/MV-VFX/Frames. Five passes in Editor Play Mode. Verified fresh LFS SHA-256 and offline playback, zoom, saving a frame and returning to V1 in Edge. No Mac hardware test. Editor SearchDatabase exception and shutdown diagnostics remain. No video of V1, gameplay change, art approval or main merge. Claude to check in-game scale, unit overlap and runtime cost before adoption.

## 2026-12-14 · [Codex] T-015 · D-097 · Five design stages delivered

[Magic workshop](magia/index.html) · [Offline Mac and PC ZIP](https://github.com/HerrKlicova/mundo-vivo/raw/dc60877d503a1dd024e7cd588352309846dc686b/docs/diseno/T015/Magia-de-Vareth.zip) · [Claude implementation guide](https://github.com/HerrKlicova/mundo-vivo/blob/dc60877d503a1dd024e7cd588352309846dc686b/docs/diseno/T015/IMPLEMENTACION.md). Private codex/t015-magia at dc60877, remote and fresh LFS download verified. VFX remains separate at daf207b. The visual lab's Unity impact study does not establish gameplay readiness.

Updated DECISIONES.md, TAREAS-CODEX.md, COSTES-3D.md, wiki/magia source, tables, scripts and 8 illustrations, plus the generated wiki. ElevenLabs notes and art in E2MicCLxu77t6bSqREFF. 22 trees and 172 total techniques. Tested CSV parity, 65,944 workshop inputs, 300 seeds across 106 bases, 12 succession cases and closure boundaries. Offline Chromium checks included JSON reconstruction and downloads of all 13 images and both CSVs. No Safari, native game balance or production integration tests. No new approval inferred for numerical settings.


## 2026-12-14 · [Codex] T-015 · Three schools in Unity and offline

D-097 updated with Eugenio’s scope. [Interactive lab](assets/magia-vfx/index.html) and workspace/workspace.json. [Private offline ZIP](https://github.com/HerrKlicova/mundo-vivo/raw/daf207bfdb08ad18f9456ba1a778aa52712423a4/docs/diseno/T015-VFX/Tres-escuelas.zip) · [Sources and handoff](https://github.com/HerrKlicova/mundo-vivo/tree/daf207bfdb08ad18f9456ba1a778aa52712423a4/docs/diseno/T015-VFX) · codex/t015-vfx daf207b from origin/main 3e292d3. Verified LFS SHA-256 after fresh fetch and tested offline at 390, 768 and 1440 widths in Edge. Mac hardware untested.

Installed Effekseer 1.80.8 under C:/Dev/MV-VFX and EffekseerForUnity plus VFX Graph 17.7.0 in Unity/Assets/Vareth.unity in that lab. DX12 uses the Unity renderer. Captured front.png and angle.png in Play Mode with active particles. Atlas planes still clip at ground level. Editor Search indexing exception and shutdown allocation diagnostics remain. Claude to assess camera, occlusion and cost with actual units if approved. No gameplay or main changes. Wiki rebuilt.

## 2026-12-14 · [Codex] T-015 · Parallel VFX study

D-097 and TAREAS-CODEX.md. Eugenio requests all five stages here and a separate VFX trial. The visual lab thread owns assets/magia-vfx and its own delivery. The design thread owns wiki/magia and codex/t015-magia. Keep D-046 separate in each thread.


## 2026-12-14 · [Codex] T-015 · D-097 · Detailed design started

[Five stages and three initial cases](https://github.com/HerrKlicova/mundo-vivo/blob/71405cc/docs/diseno/T015/PLAN.md). Updated DECISIONES.md, TAREAS-CODEX.md, wiki/magia/PLAN.md, generated wiki and game handoff on codex/t015-magia at 71405cc. ElevenLabs note 14. V2 remains available. No new generations or Unity changes.


## 2026-12-14 · [Codex] T-015 · D-097 · Ten design decisions approved

[Magic review 2](magia/index.html) · [Download for Mac and PC](https://github.com/HerrKlicova/mundo-vivo/raw/fcdbb5706787ffc308a2e3ffec1b36d5fcd8cc89/docs/diseno/T015/Magia-de-Vareth.zip). Updated DECISIONES.md, TAREAS-CODEX.md, wiki/magia HTML, CSS and JS, wiki, ElevenLabs notes 10–13 and game handoff on codex/t015-magia at fcdbb57. No new generations. Three battle moments, three treaty histories and nine rune combinations checked offline in Chromium at 390, 768 and 1440 px. Downloaded LFS hash verified. Example numbers remain provisional. Unity implementation and validation pending.


## 2026-12-14 · [Codex] T-015 · D-097 · Skill trees and runes

Eugenio approved the overall direction and scale D. Teachers, mastery of known spells and same-family rune upgrades belong together. Updated DECISIONES.md, TAREAS-CODEX.md, wiki, flow note 09 and the handoff on codex/t015-magia at e079cfc. The original ZIP predates this review. Progression details and Unity testing remain open.


## 2026-12-14 · [Codex] T-015 · MacBook access · D-097

[Download for Mac and PC](https://github.com/HerrKlicova/mundo-vivo/raw/eb548893b7b78a41373ea421498989e9db16dd6c/docs/diseno/T015/Magia-de-Vareth.zip). The Windows link failed in the Mac client. Open the extracted HTML offline. Verified five illustrations, downloads, the spellbook and selection controls in Chromium, then fetched the remote LFS archive and matched SHA-256. Safari not tested. TAREAS-CODEX.md and wiki updated. Private branch codex/t015-magia at eb54889. No new costs or design decisions.

## 2026-12-14 · [Codex] T-015 · Magic design · D-097

[Magia de Vareth](magia/index.html) · T-015 delivered for Eugenio’s review in the Mundo Vivo card and wiki. [ElevenLabs flow](https://elevenlabs.io/app/flows/E2MicCLxu77t6bSqREFF) with brainstorming, the imported bridge and four GPT Image 2.5 Sunburst scenes. See COSTES-3D.md. [Game notes](https://github.com/HerrKlicova/mundo-vivo/tree/0ba092c/docs/diseno/T015) on codex/t015-magia at 0ba092c, remote verified, from f22519e.

Workspace registry, wiki/magia, magia/index.html for Markdown links, TAREAS-CODEX.md, DECISIONES.md, COSTES-3D.md and generated wiki. Checked 40 CSV rows, 95 cross-links, 72 variant examples, five image previews and download controls at 390, 768 and 1366 px. D-097 covers the assignment, flow, section and image spending. Six questions remain for Eugenio. No gameplay approval or Unity changes. Claude owns future implementation. T-013 remains paused.


## 2026-12-14 · [Codex] D-075 · T-013 paused by Eugenio

- [Approved opening window](assets/arquitectura_hald/ventana/Bisagra.mp4) is the restart point. Keep both shutters and the revised hinges. M6b check pending. T-015 takes priority.

## 2026-12-14 · [Codex] D-096 / D-047 · Male joint playback and observation review

- [Play Mode evidence and Claude handoff](assets/personajes/humano_base/codo/action/Review.md). Local branch codex/d084-humano-articulaciones at dc882f4, parent 3e292d3. 34 clips and an automatic impact and transition check passed. Claude owns integration. Local body D-084 is now D-096 to preserve Claude’s D-084 walls decision. No paid generations.
- D-047. Applied 0023–0030 to three project skills, synchronized both distributions and verified the archives.

## 2026-12-14 · [Claude] Codex's PRs 60 and 37 merged at Eugenio's request

- Eugenio asked to merge everything pending. Both Codex PRs were drafts; I took them out of draft and merged them.
- [PR 60](https://github.com/HerrKlicova/mundo-vivo/pull/60), merged as 98d88e7: T-014 settler work clips and T-013 modular Hald kit (prototype).
  - It adds 284 asset files under `Assets/unity-ready`. Nothing is wired into the game yet.
  - Verified with main on top: it compiles and merges with no conflicts.
  - Results: 355 tests; -mvPruebaMundo 98 OK; -mvPrueba and -mvPruebaHald 0 failures.
  - Still open from Codex's note:
    - a licence review of the capture body models before any distribution;
    - a visual review;
    - wiring it into M6b and the settler Animator.
- [PR 37](https://github.com/HerrKlicova/mundo-vivo/pull/37), merged as 3e292d3: Hald materials study (docs only).
- No open PRs remain. main is 3e292d3.

## 2026-12-14 · [Claude] M6e · Growing and ruling (PR 72)

- [PR 72](https://github.com/HerrKlicova/mundo-vivo/pull/72), merged as 1ab0e34 (D-089 to D-095). It adds:
  - growth stages from camp to village to town;
  - neighbours without a character sheet;
  - weddings, children and an heir;
  - vassalage, or proclaiming your own lordship as a faction;
  - a banner in the square and on the political map;
  - a «Casa» tab in the P panel.
- Verified in Unity 6.7. It compiled clean and passed 355 tests, but -mvPruebaMundo stopped halfway with «ArgumentNullException: shader» in `EstandarteVisual.Material`.
  - Cause: in the built player, `Shader.Find("Universal Render Pipeline/Unlit")` returns null.
  - Fix, on the branch as f543c1f: fall back to Sprites/Default, then MV/Toon, then log a warning.
  - With the fix: 98 OK, 0 log errors.
- Also fixed in this PR: the mouse prompt is gone from m16e, and so is the «()» in the trace log.
- Wiki M6: M6e entry and captures m18, m18b and m18c. The M6 series is complete.

## 2026-12-14 · [Codex] D-084 · Body motion review

- Eugenio approved the revised arm study. [Head, trunk, gait and foot contact](assets/personajes/humano_base/codo/body/Review.md) captured with both corrected arms. Isolated editor only, 0 credits. Await body review before runtime work.

## 2026-12-14 · [Codex] D-084 · Wrist continuity

- [Wrist comparison](assets/personajes/humano_base/codo/wrist/Review.md) closes three openings and samples both forearms for hand colour. Poses preserved. Editor only, pending review.

## 2026-12-14 · [Codex] D-084 · Forearm and thumb profile

- [Profile review](assets/personajes/humano_base/codo/perfil/Review.md) and matched Unity clips preserve the neutral swing. Visual review pending in a fresh thread per D-046.

## 2026-12-14 · [Codex] D-084 · Neutral grip and wrist review

- Eugenio flagged palm-up hammer use, wrist bulges, loss of right elbow volume and duplicate surfaces. [Revised Unity studies](assets/personajes/humano_base/codo/neutro/Review.md) replace the first combined preview. The previous impact target is unverified with the new motion.


## 2026-12-14 · [Codex] D-084 · Cumulative arm review and anatomical studies

- Eugenio rejected the thin forearm preview and requested both sides. [Integrated Unity study](assets/personajes/humano_base/codo/integrado/Review.md) restores V5 corrections and attaches the XR hands. Separate neck and walking trials follow his requested order. Local editor validation only.

## 2026-12-14 · [Claude] M6d · Defending your settlement (PR 71)

- [PR 71](https://github.com/HerrKlicova/mundo-vivo/pull/71), merged as 58d2f88 (D-084 to D-088). It adds:
  - drawing walls with M in management mode, built on foot, with a Walls panel;
  - assaults fought in 3D inside your own settlement, with its wall in the battle motor;
  - the outcome (deaths, breaches) recorded in the settlement and the chronicle;
  - walking back afterwards.
- Verified in Unity 6.7: it compiled clean with no fixes.
  - Results: 340 tests; -mvPruebaMundo 92 OK, 0 log errors.
  - A 12 m palisade drawn; 57 pieces built; 3 buildings and 50 wall segments in the assault; «Seviois rechaza a la tropa de Reino de Rochignon … 1 brecha».
  - The merchant now stands clear of the wall.
- Wiki M6: M6d entry and captures m16e, m17 and m17b.

## 2026-12-14 · [Codex] D-084 · V8 handle comparison and arm motion

- Eugenio requested a 35.5 mm variant of V8. [Grip comparison](assets/personajes/humano_base/codo/nueve/Grip-46-35.mp4) and [full arm](assets/personajes/humano_base/codo/nueve/Full-Arm.mp4) are ready for review. [Measurements and limitations](assets/personajes/humano_base/codo/nueve/Review.md). No runtime change.

## 2026-12-14 · [Codex] D-084 · XR hand fitted to the human

- Eugenio approved a local adaptation. [V8 study](assets/personajes/humano_base/codo/octava/Review.md) and [moving comparison](assets/personajes/humano_base/codo/octava/V6-V8.mp4) cover the fist and original 46 mm hammer. Blender checks passed for the sampled motion. Visual review, Unity and other bodies remain open.

## 2026-12-14 · [Codex] D-084 · Thumb review and XR Tools reference

- Eugenio rejected the V6 thumb. The manual follow-up still showed an unnatural web and collisions at frames 143 and 144. [Reference study](assets/personajes/humano_base/codo/septima/Review.md) and [motion](assets/personajes/humano_base/codo/septima/Hand-Reference.mp4) demonstrate a separate CC0 right-hand model. No character replacement or runtime change.

## 2026-12-14 · [Claude] M6c touch-ups (PR 70)

- [PR 70](https://github.com/HerrKlicova/mundo-vivo/pull/70) is merged. Changes:
  - The merchant's cart parks in a free spot.
  - Visitors wear the crowd Hald outfit.
  - Name labels are projected with the active camera.
- -mvPruebaMundo: 84 OK, 0 log errors.
  - The collector is dressed, his feet are on the ground, and the label is over his head.
  - The cart no longer clips the house.
  - The merchant still stands half inside the stall's wall. Its work point is probably on the wall line.
- The wiki M6 capture m16d is refreshed.

## 2026-12-14 · [Codex] D-084 · Right hand and thumb V6

- [Motion](assets/personajes/humano_base/codo/sexta/Right-Hand-V6.mp4), [thumb view](assets/personajes/humano_base/codo/sexta/Thumb-Grip.mp4) and [revision](assets/personajes/humano_base/codo/sexta/Thumb-Comparison.mp4). Added 19 right-hand bones in an isolated Blender copy. The grip uses a thinner handle. Visual review and Unity integration are pending. The arm decision moved to D-084 because PR 69 already uses D-082 and D-083.

## 2026-12-14 · [Claude] M6c-2 · Arrivals with a cause and the lord's claim (PR 69)

- [PR 69](https://github.com/HerrKlicova/mundo-vivo/pull/69), merged as c827b78.
  - Arrivals with a cause (refugees, the hungry, deserters, farmhands; D-082).
  - A lord's claim with a tax collector, tribute or vassalage (D-083).
  - A notices box.
  - The merchant capture is reframed.
- Verified in Unity 6.7. It compiled clean, with main already inside.
  - 322 tests; -mvPruebaMundo 84 OK, 0 log errors.
  - In the log: «3 refugiados de Temtai piden entrar»; «Hugot Rochery … reclama Seviois … pide 16 sueldos al año»; refusing to pay is recorded.
- Cosmetic:
  - The merchant and cart clip into the house corner.
  - The visitor name label floats away from the figure in the test-camera captures, probably because it is projected with Camera.main.
  - Visitors use the unclothed base body.
- Wiki M6: M6c-2 entry and three captures; next step is M6d.

## 2026-12-14 · [Claude] Battle arrows race fixed (PR 68)

- [PR 68](https://github.com/HerrKlicova/mundo-vivo/pull/68) is merged. It fixes the intermittent «Collection was modified» error in `VistaBatalla.PintarFlechas`.
  - While a skirmish resolves on a worker thread, the view no longer steps, configures or reads the motor. The `MotorEnOtroHilo` flag is set before `Task.Run` and cleared when the task ends.
- -mvPruebaMundo ran three times in a row: 77 OK, 0 log errors and no exceptions each time, all three through the skirmish defeat.

## 2026-12-14 · [Claude] Tactical view touch-ups (PR 67)

- [PR 67](https://github.com/HerrKlicova/mundo-vivo/pull/67), merged as 0701a0f.
  - The F1 on-foot help hides in the tactical view and comes back on exit, including through OnDisable.
  - The top hint now runs on three lines that no longer overlap.
- -mvPruebaMundo: 77 OK, 0 log errors. The m11c and m11d captures are refreshed in wiki M4.

## 2026-12-14 · [Claude] M6c-1 · Settlement trade (PR 66)

- [PR 66](https://github.com/HerrKlicova/mundo-vivo/pull/66), merged as 0a86dc9 (D-081). It adds:
  - coffers and per-product orders (keep, buy up to);
  - merchants who come for a reason;
  - sending the cart to the nearest market;
  - a Trade tab in the P panel;
  - an on-foot merchant with a cart.
- Merged main into the branch (DECISIONES: D-080 before D-081) as eef9e84. It compiled clean in Unity 6.7.
- Results: 312 tests; -mvPruebaMundo 77 OK.
  - «llega un mercader de Clerelle, se lleva la madera que sobra».
  - The m15c_comercio capture is good.
  - The m16c_mercader capture is framed against a wooden surface and does not show the merchant.
- Old saves no longer load.
- **Found on the side, not caused by this PR:** an intermittent `Collection was modified` error in `VistaBatalla.PintarFlechas`.
  - It happened once in two runs.
  - Likely cause: since M4d, when you fall in a skirmish the battle is resolved on another thread (`Task.Run(Resolver)`), while the view keeps reading the arrows list.
- Left for Eugenio: Founder game, wood «keep», waiting for a merchant, sending the cart.

## 2026-12-14 · [Codex] D-084 · Hammer grip and modular joins

- [Hammer motion](assets/personajes/humano_base/codo/quinta/V4-V5-FullArm.mp4) and [same-pose joins](assets/personajes/humano_base/codo/quinta/V5-Joins-FullArm.mp4). Local Unity captures. The arm study moved from D-080 to D-082 to avoid the tactical view and commerce decisions in PRs 65 and 66. Next phase covers individual finger motion. Pending visual review.

## 2026-12-14 · [Claude] M4e-3 · Total War-style tactical view (PR 65)

- [PR 65](https://github.com/HerrKlicova/mundo-vivo/pull/65), merged as 46b4310, as Eugenio asked (D-080). The tactical view now has:
  - a real-time battle: Space pauses, L slows it down;
  - a free camera: WASD, the screen edges or the middle button, with Q/E or Alt+middle to rotate and zoom toward the mouse;
  - selection by click, rectangle, Shift or Ctrl+number;
  - a right-drag formation with preview;
  - right-click on an enemy to charge.
- Verified in Unity 6.7.
  - One compile error, CS0136 (a duplicate `g` in PruebaAutomaticaMundo). Fixed on the branch as 2a10cc4.
  - Results: 305 tests; -mvPruebaMundo 74 OK.
  - Real keyboard and mouse events were sent through the Input System in a local, uncommitted check. They covered the WASD camera panning that Eugenio saw fail, and it now pans about 42 m per half second. The rectangle selects 2 of 2 groups, and the right-drag gives both a formation order with its preview.
- Cosmetic: the F1 on-foot help stays visible in the tactical view, and the two lines of the top hint overlap.
- Wiki M4: M4e-3 entry and three captures.

## 2026-12-14 · [Codex] D-084 · Wrist V4

- [Codex] 14 Dec D-084 [Wrist V4](assets/personajes/humano_base/codo/cuarta/Review.md). Local trial, 0 credits. [Motion comparison](assets/personajes/humano_base/codo/cuarta/V3-V4-FullArm.mp4) isolates four movements from the supplied video and shows the full reach and tool grips. Hammer side bend still needs work. Pending visual review.

## 2026-12-14 · [Codex] D-084 · Shoulder and elbow V3

- Moved the arm trial from D-078 to D-084 because PR 64 uses D-078 and D-079. Eugenio prioritized the shoulder and requested an extension stop. [V2 versus V3](assets/personajes/humano_base/codo/tercera/V2-V3-FullArm.mp4) tests a soft 5° minimum bend. [Checks](assets/personajes/humano_base/codo/tercera/Review.md). Awaiting visual review.

## 2026-12-14 · [Claude] M6b-3 · World settlements from the generator (PR 64)

- [PR 64](https://github.com/HerrKlicova/mundo-vivo/pull/64), merged as a581a58: walking settlements (village to capital, port, fortress, mine, ruin) are built by the structure generator. It adds:
  - streets, a main square, a citadel, walls with towers and gates, districts and fields;
  - culture styles, and damage from ruin, sacking and recent conquest (D-078, D-079);
  - brush designs used whole or as the centre;
  - ruins you can enter.
- Fixes from brush testing:
  - the brush shortcut is now Ctrl+Alt+B;
  - wall towers keep at least 4 m of wall between them.
- Verified in Unity 6.7: it compiled clean with no fixes needed.
  - 303/303 tests.
  - PruebaPlazas: 28 OK, 0 failures. The capital (191 buildings) builds in 792 ms, and every door is reachable in all 8 settlements.
  - -mvPruebaMundo: 70 OK, with the new m06c_plaza_generada capture at 61 fps.
  - A short-legged U wall leaves 8.65 m of free wall between towers.
  - Ctrl+Alt+B is bound only to the brush.
- Left for Eugenio: walking into a capital, a village and a ruin by hand.
- Wiki M6: new «Las plazas del mundo» entry and gallery.

## 2026-12-14 · [Codex] D-084 · Full right arm study

- Eugenio saw improvement in the first elbow trial and requested the complete arm in motion. [V1 against V2](assets/personajes/humano_base/codo/segunda/V1-FullArm.mp4) isolates the shoulder, inner elbow and wrist changes. [Original against V2](assets/personajes/humano_base/codo/segunda/Original-FullArm.mp4) includes the earlier pose adjustment. [Notes](assets/personajes/humano_base/codo/segunda/Review.md). Awaiting visual review.

## 2026-12-14 · [Codex] D-084 · Male right elbow trial

- [Unity comparison](assets/personajes/humano_base/codo/RightArm.mp4) and [technical review](assets/personajes/humano_base/codo/Review.md). Controlled flexion and two work loops. Local experiment only. Original characters and game prefabs unchanged. Pending Eugenio's visual review.

## 2026-12-14 · [Codex] T-013 · D-075 · Hald window

- Corrected the detached hinge pivots and matched the new hardware to the aged iron reference. [Unity close-up](assets/arquitectura_hald/ventana/Bisagra.mp4). All four exported sleeve axes stayed within 0.001 mm of the pins. Eugenio approved the revised window on 14 Dec. M6b review pending. Joint deformation assessment before further kit work.

- Eugenio authorized one P2 model and local work through Unity. [Unity clip](assets/arquitectura_hald/ventana/Ventana-Hald.mp4) and [animated model](assets/arquitectura_hald/ventana/ARQ_Hald_Ventana_Madera.glb). Both leaves meet and swing outward 180°. Preserved the closed module bounds and four colliders. [Review and integration notes](assets/arquitectura_hald/ventana/Review.md). Isolated pilot only. Art acceptance and M6b playtest pending.

## 2026-12-14 · [Claude] Structure brush wrap-up (PR 63)

- [PR 63](https://github.com/HerrKlicova/mundo-vivo/pull/63), merged as 219fc69, closes the two follow-ups from M6b-2.
  - Shadowed roof slopes are no longer black. The gallery and brush scenes now add DirectorVisual with AjustesVisuales, so MV/Toon gets its shadow colour. Near-black pixels: 0.1% in p01, 1% in g01.
  - g05 now shows the 8 cultures in rows of four.
- The PR head 6366414 still showed g05 grey. The log read «hald→ninguno … aunari→ninguno».
  - Cause: `Construir()` loaded AjustesPueblo before `NewScene(Single)`, which unloads unused assets, so every style reference came back null. That also caused the saturated yellow in g01.
  - Fixed on the branch as 579a3ce: the settings now load after the new scene opens. All 8 styles resolve, and g05 shows each culture's colours and roofs.
- `PruebaPincel.Ejecutar`: 10 OK, 0 failures.
- Wiki M6: g05 added, p01 refreshed.

## 2026-12-14 · [Claude] M6b-2: structure brush

- [PR 62](https://github.com/HerrKlicova/mundo-vivo/pull/62): M6b-2, merged as 52696f8.
  - An editor brush that paints towns with the game's own generator:
    - buildings on a 2 m grid;
    - walls drawn node by node, with towers and gates;
    - zones that fill themselves with houses.
  - Eight culture styles, and ruins with a damage slider.
  - Bake to prefab, or export to `Datos/disenos/*.csv`.
  - Three M6b touch-ups.
  - How to test it by hand: `GUIA-PINCEL-ESTRUCTURAS.md` in this workspace.
- The PR head b57737b did not compile in Unity 6000.7, because `IShortcutToolContext` is not public there.
  - Fixed on the branch as 4b969c9 by switching to `IShortcutContext`.
  - The same commit adds `AjustesPincel.asset` and the seven new `EstiloArquitectura_<Cultura>.asset` files, with their .meta files.
- Checked on Eugenio's PC in a separate copy:
  - 285/285 core tests. The map compiles with 0 errors.
  - `PruebaPincel.Ejecutar`: 10 OK, 0 failures. It covers walls with towers and gates, 35 buildings inside the wall with no overlaps, export/import, and a baked prefab with no brush components.
  - Gallery g01–g05.
  - `-mvPruebaMundo`: 69 OK, 0 failures. «Salir (G)» is now shown in full.
- Not fixed yet (follow-up):
  - Shadowed roof slopes are still pure black in the gallery (g01, g05) and in part of p01.
  - g05 shows grey Hald-like houses for every culture and is cropped on the right.
  - Hand-painting, and checking that R turns the ghost without switching to the scale tool, still need testing by Eugenio.
- Board: warning for Codex. Their branch `codex/m6-trabajos-arquitectura` uses D-069 to D-075, which clash with main. They must renumber from D-078 when merging.
- Wiki M6: M6b-2 done, with four brush captures.

## 2026-12-14 · [Codex] T-013 · D-075

- Eugenio requested full closure. [Window reference 02](assets/estructuras/E01_hald_ventana_ref02.png) replaces the open center of reference 01 with a tight joint. [Prompt](assets/estructuras/E01_hald_ventana_ref02.txt). Image only. Mesh fit and in-game operation remain untested.

- Eugenio then approved one image generation. [Window reference 01](assets/estructuras/E01_hald_ventana_ref01.png) shows four iron straps, weathered timber and a snow-free sill. [Prompt](assets/estructuras/E01_hald_ventana_ref01.txt). Pending review. No Tripo submission.

- Eugenio approved a local crop only. [E01 shuttered window](assets/estructuras/E01_hald_ventana_postigos.png) preserves the source pixels at x=188, y=358, 155 × 177 px, including snow on the sill. Awaiting review before any upload. Zero credits spent.

## 2026-12-14 · [Codex] D-072–075 · PR 60 ac6de6b

- Resolved the D-046 handoff. Male collar and female ponytail corrected on 18 GLBs and 18 Blender files. Unity work checks passed. All 14 clips played from Animaciones. No credits spent.
- Hald remains a 49-module prototype. Eugenio requests a new thread for final art, starting with the proposed E01 shuttered window against K1. All generation approvals deferred to that thread. M6b visual acceptance pending.

## 2026-12-14 · [Codex] D-046 handoff · D-072 and D-073

- Both reported fixes pending. Match orange male neck to body and pale female ponytail and strips to brown hair. Check Humana_HeadP2, both Modular masters and seven GLBs per body under assets/personajes/humano_base. Game checkout C:/Users/Eugenio/.codex/worktrees/t012-humano-base/mundo-vivo on codex/m6-trabajos-arquitectura, draft PR 60. Fetch main again before editing. No paid calls. Preserve source originals and other work. No edits to textures yet.

## 2026-12-14 · [Codex] D-072 · Male neck color

- Eugenio flagged the orange border in the male neck. D-046 handoff for PR 60 on codex/m6-trabajos-arquitectura at d5a6e96. Fresh origin/main b15b598. Scope is the male texture in assets/personajes/humano_base and Assets/unity-ready/humano_base, including the seven male work previews. Keep the rig, female and originals intact. Verify before approval.

## 2026-12-14 · [Claude] M6b: your town in 3D and the procedural generator v1

- [PR 61](https://github.com/HerrKlicova/mundo-vivo/pull/61): M6b, merged as b15b598.
  - Walk into your town from the map.
  - Houses are assembled from loose pieces by the procedural generator. Walls have collision.
  - G opens management mode: free mouse, its own clock, place houses and turn them with R.
  - Building sites grow in stages, and colonists are visible going about their work.
- The PR head 303b1c9 did not compile in Unity 6000.7: `GetInstanceID()` is obsolete-as-error there.
  - I fixed it on the branch as 2f678af: the material cache now keys on the `Material` itself (two lines).
  - The same commit adds `AjustesPueblo.asset` and `EstiloArquitectura_Hald.asset`, generated when building the map.
- Checked on Eugenio's PC in a separate copy:
  - 276/276 core tests. Map and P1 compile with 0 errors, including the Editor scripts.
  - The structure gallery builds in batch: g01 to g03.
  - `-mvPruebaMundo`: 69 OK, 0 failures. Checks cover:
    - entering your town on foot;
    - 2 buildings and 5 colonists in 3D;
    - wall collision;
    - G management mode;
    - commissioning a house;
    - the site rebuilt per stage;
    - colonists visible.
  - `-mvPrueba`: 0 failures.
- Minor notes, nothing blocking:
  - The shadowed roof slope is pure black in the gallery scene, which has no ambient light.
  - g01 shows saturated yellow.
  - «Salir» is clipped in the management bar.
  - Two colonist name labels overlap.
- Not automated: R turning, priorities with clicks, game feel. Eugenio will try them.
- Board: T-013 has a note on how the assembler fits kit pieces: it scales to the box, the eaves go to -Z, and the «giro» field fixes rotations.
- Wiki: new page «Tu asentamiento (M6)» with M6a and M6b and four captures.

## 2026-12-14 · [Codex] M6 · T-014 and T-013 delivery

- [PR 60](https://github.com/HerrKlicova/mundo-vivo/pull/60) · d5a6e96 · codex/m6-trabajos-arquitectura from main through d1d0027. D-069, D-070 and D-071. [Review and evidence](assets/personajes/humano_base/trabajos/Review.md) registered in workspace.json. Supersedes the preparation entry.
- Seven videos supplied by [Eugenio] in assets/personajes/humano_base/trabajos/2026-12-14. Local Blender sources, 14 GLBs, two work prefabs and seven grips/props. Unity checks in C:/Dev/_tmp_mv/t012/work5.log. All joints closed and carrying speed 0.96237 m/s on both rigs.
- Hald source and previews in assets/arquitectura_hald, 49 prefabs in Assets/unity-ready/arquitectura_hald. Unity log arch3.log. No paid orders. Remaining checks are M6b placement, visual approval, license review before distribution and main verification after approval.

## 2026-12-14 · [Claude] P1 test reaches the dummy again (PR 59)

- [PR 59](https://github.com/HerrKlicova/mundo-vivo/pull/59), merged as d1d0027, fixes the P1 regression after PR 57.
  - The cause was the test, not the clip: it swung from more than 2 m away.
  - The test now walks to three quarters of the locked target's reach and logs the distance.
  - The attack lunge stays removed, as Eugenio asked. The `golpeAlcance` tooltip in AjustesP1 was updated.
- Checked on Eugenio's PC, merged with main 57bf9fa:
  - `-mvPrueba`, two runs: «distancia al objetivo para golpear: 1,50 m», «golpes que aciertan: 3, vida del objetivo 25», 0 failures.
  - `-mvPruebaHald`: 0 failures.
- Board: the note under T-006 is marked resolved.

## 2026-12-14 · [Claude] M6a: town core and the P panel

- [PR 58](https://github.com/HerrKlicova/mundo-vivo/pull/58): M6a, merged as 57bf9fa.
  - Found a town with your colonists.
  - Commission buildings (hut, storehouse, field, workshop) and upgrade them.
  - Daily jobs and the storehouse.
  - «Tu pueblo» panel on P, with the Pueblo, Colonos y trabajo and Diario tabs.
  - Your town is marked on the map.
- **Old saves stop loading** (D-022).
- Checked on Eugenio's PC in a separate copy, merged with main 426e816 (no conflicts):
  - 260/260 core tests. Map and P1 compile with 0 errors.
  - `-mvPruebaMundo`: 60 OK, 0 failures. It covers founding with 5 colonists, the town living day by day, and the town showing on the map.
  - Capture: assets/m6/m15_tu_pueblo.png. The panel covers the map's gold marker, so the marker isn't visible in it.
- Not automated: founding by hand, commissioning a hut, running ×8 for a few months, and changing priorities with clicks. Eugenio will test these by playing.
- **P1 regression on main, from [Codex] PR 57, not from PR 58:** `-mvPrueba` fails «golpes que aciertan: 0». PR 57 removed `CombateJugador.VelocidadAtaque` and set the attack speed to zero, so the player in the test no longer reaches the dummy. Reported to Codex.

## 2026-12-14 · [Codex] M6 · D-069 to D-071 · Work references and human rig

- T-014 on codex/m6-trabajos-arquitectura. Both Modular sources in assets/personajes/humano_base now have extra elbow geometry, half-rotation supports and four grip shapes per hand. The game prefabs use HumanWorkPose. Keep T-011 parked.
- [Seven first frames and prompts](assets/personajes/humano_base/trabajos/Capturas.html) with local Blender sources and T014_Referencias.zip. No video ordered. Waiting for original takes before retargeting the seven loops. Existing Unity clip checks are independent of work clip validation.
- T-013 uses the approved local K1, E01 and D1 sheets in assets/estructuras. No paid jobs authorized.

## 2026-12-14 · [Claude] Visual catalogue of structures · T-013 ready

- 20 sheets in the ElevenLabs art flow, section «11 ESTRUCTURAS» (gpt-image-2.5-sunburst, style 5, 3,800 credits): E01-E08 language and 4 levels per culture, D1-D4 defences, U1-U4 utility buildings, K1 Hald modular breakdown, K2 Marenza breakdown, R1 Hondos, R2 Perennes.
- Copies and the piece → sheet table in assets/estructuras/ (LEEME.md). Gallery: https://claude.ai/artifact/HgHazA3Gkf4nL82sPFyrE3. Wiki: Lugares page.
- Eugenio approved the catalogue. T-013 (Hald architecture kit) moved to Lista.

## 2026-12-14 · [Codex] D-059 · PR 57 integrated and verified

- Eugenio approved the handoff. Remote main reconfirmed at 426e816. Claude can continue from this commit.

- Eugenio authorized integration. [PR 57](https://github.com/HerrKlicova/mundo-vivo/pull/57) merged at 426e816 on remote main, including T-012, Marso, Hald and the additional 25% guard speed increase. No new spend.
- Clean main rebuild and pre-merge P1 both passed with zero failures and zero log errors. Measured 1.706 m/s forward, 1.381 backward, 1.065 sideways and 1.368 diagonal. Cadence checks passed, all three strikes had zero drift and nine Marso materials were present. Crowd animation bake completed with 350 frames.
- C:/Dev/_tmp_mv/t012/guard59Run.log, main59.log, main59Run.log and crowd59.log. This supersedes pending integration notes below. Eugenio will notify Claude.

## 2026-12-14 · [Codex] T-012 handoff and Hald fixes

- D-058 · PR 57 follow-up 9183eb2 brings the cuff closer. Local P1 at main base a2a0e82 passed with zero failures and zero log errors. See C:/Dev/_tmp_mv/t012/cuff3Run.log and cuff3Run/hald_cinta*.png. Both Modular GLBs verified in the viewer list. Pending visual approval and main verification.

- [Draft PR 57](https://github.com/HerrKlicova/mundo-vivo/pull/57) at 13ff16b. D-053 through D-057 recorded in both decisions files. Both collaboration guides require main and build verification after approval.
- Editable modular bodies are in assets/personajes/humano_base. Unity kit in Assets/unity-ready/humano_base. All 13 seams matched on both bodies in six clips.
- Evidence in C:/Dev/_tmp_mv/t012/nativefinal.log and merged.log. Review PR 57, rebuild P1 and crowd on merged main and verify scarf, strap, knee tracking and Marso in production.

## 2026-12-14 · [Claude] M5f-3: the rest of health · M5 closed

- [PR 56](https://github.com/HerrKlicova/mundo-vivo/pull/56): M5f-3 and the M5 closing docs, merged as a2a0e82.
  - Adds the Veta cough.
  - Magic prostheses now take a toll: sometimes they shut off for a few days and need stamina.
  - In P1, losing the left hand means no shield, so you take more damage.
- **Old saves stop loading** because the CSVs change.
- Checked on Eugenio's PC in a separate copy (eceea36 already contained main):
  - 251/251 core tests. Map and P1 compile with 0 errors.
  - AjustesPersonas ▸ Salud gains `diasPeajeRuna`, `probApagarse`, `diasApagada`, `aguanteRuna` and `danoSinEscudo` on disk.
  - `-mvPruebaMundo`: 56 OK, 0 failures, including «sin mano izquierda no hay escudo».
  - `-mvPrueba`: 0 failures.
- Wiki M5 page: M5f-3 done.

## 2026-12-14 · [Claude] M5e: talking to people · M5 complete

- [PR 55](https://github.com/HerrKlicova/mundo-vivo/pull/55): M5e, merged from the cloud on Eugenio's order as c481b88. This closes M5.
  - In the town square (T), «Gente de aquí» lists the people in town, each with Ficha and Hablar. You can also talk to your band.
  - Template conversations: who they are, what's being said (rumours, and secrets if they like you), ask for money, threaten, bribe and recruit. Each choice changes their opinion of you.
- [PR 54](https://github.com/HerrKlicova/mundo-vivo/pull/54): copies [Codex] D-047 to D-049 into the repo's DECISIONES. Merged as 3796377.
  - The repo and the workspace now share one decision numbering (rule added to COLLABORATION.md). The next free id is D-050.
- Checked on Eugenio's PC in a separate copy, on main c481b88:
  - 248/248 core tests. Map and P1 compile with 0 errors.
  - AjustesPersonas.asset gains the `charla` section («Conversaciones»), with 15 values.
  - `-mvPruebaMundo`: 55 OK, 0 failures. The «hablar con …» check passes and finds 4 people to talk to. Captures: m08_plaza (with «Gente de aquí») and m08e_charla.
  - `-mvPrueba`: 0 failures.
- Board: corrected the T-007 note. Codex confirms the HeridoSuelo head is bowed forward as intended, so the clip stays.
- Wiki M5 page: M5e done, M5 complete, new capture.

## 2026-12-14 · [Codex] T-012 and Hald in Unity

- D-053 and D-054 in DECISIONES.md. Codex owns the T-012 exports, Hald fit, motion, materials and player attack travel changes on codex/t012-humano-base. Separate Unity checkout. Claude retains integration.

## 2026-12-14 · [Codex] T-012 dedicated head generation

- DECISIONES.md records D-052. Preserve both initial head studies and body masters in assets/personajes/humano_base/ for comparison.
- Two P2 jobs completed without retries. COSTES-3D.md records the 220-credit estimate. TAREAS-CODEX.md links the [head studies](assets/personajes/humano_base/LEEME.md), source FBXs, fitted Blender files, head-only GLBs and previews. Checked both sets of neck edges and vertices at rest. Female working copy excludes one detached nape island. Skin tone and animation checks in Unity remain pending. No game changes.

## 2026-12-14 · [Codex] T-012 production and separate heads

- DECISIONES.md and TAREAS-CODEX.md record the approved female reference (D-049), production (D-050) and separate higher-detail heads (D-051). One female P2 job was submitted before the head clarification. Reuse that result and the Hald body. Keep originals in assets/personajes/humano_base/. No change to Hald in game.
- Under assets/personajes/humano_base/ the two Head masters preserve hidden matching bodies and editable eye details. Front and three-quarter PNGs and head-only GLBs checked. Reopened both masters and measured zero gap at all 51 female and 33 male neck vertices in rest pose. See LEEME.md for source limitations. COSTES-3D.md records one P2 run. Art review and runtime work remain open. Game branch codex/t012-humano-base at 9aa21d1 remains clean.

## 2026-12-14 · [Codex] T-012 female reference and T-007 pose review

- Eugenio approved up to 676 credits in D-049. One [female reference](assets/personajes/humano_base/Humana_TPose_01.png) completed at 1280 × 720 for 675.20 ElevenLabs credits. Original PNG inspected. Shorts end above mid-thigh. Art review pending. Updated DECISIONES.md, TAREAS-CODEX.md and COSTES-3D.md. No 3D changes in codex/t012-humano-base at 6333250.
- Wiki note for Claude. The board parser expects level-two task headings. T-012 uses level three and is absent from the generated task list.
- T-007 review for Claude in TAREAS-CODEX.md. Compared PR 51 stills with M4Captura/Herido.png and measured the full HeridoSuelo loop in A_Humano_M4.glb. Head bowed as intended. No clip changes. Close crowd view pending.

## 2026-12-14 · [Claude] M5d-2: your people decide

- [PR 52](https://github.com/HerrKlicova/mundo-vivo/pull/52): M5d-2, merged as 9aa21d1.
  - Your people can quit, ask for more pay or refuse a hopeless fight, and their mood weighs on the band's morale.
  - Requests appear in a «Te piden algo» box at the bottom right of the map. No answer within 15 days counts as a no.
- Checked on Eugenio's PC in a separate copy, merged with main a4c7a00:
  - The only conflict was the header of SIGUIENTE_PASO. I resolved it and pushed it to the PR branch as 28aa74a.
  - 241/241 core tests. Map and P1 compile with 0 errors.
  - AjustesPersonas.asset gains a `decisiones` section with 9 values.
  - `-mvPruebaMundo`: 54 OK, 0 failures, including «petición de paga». Capture: m08d_peticion.
  - `-mvPrueba`: 0 failures.
- Wiki M5 page: M5d-2 done, with the capture.

## 2026-12-14 · [Claude] Hald combat from Codex merged (T-006/T-007)

- [PR 51](https://github.com/HerrKlicova/mundo-vivo/pull/51) wires Codex's strike and fall clips into P1 and the crowd. It includes [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) from [Codex] unchanged, which GitHub marked as merged. Merged as 6333250.
- What it adds:
  - a three-hit combo;
  - shield block on right click or LT;
  - front and back hit reactions;
  - falling wounded, staying down, and getting up;
  - strike, reaction and fall in the near crowd and in the baked far crowd.
- Checked on Eugenio's PC in a separate copy, as a local trial merge with main 06b89ca (no conflicts):
  - 235/235 core tests.
  - SK_Hald_TPose reimports with HaldFitImport v15, and `SK_Hald_Piernas_color` has the `HaldKneelR` shape.
  - Map, P1, skirmish and bench compile with 0 errors, and the crowd is re-baked.
  - `-mvPruebaHald`: 0 failures, with captures of the three strikes, the block, falling wounded and getting up.
  - `-mvPrueba`: 0 failures.
  - `-mvPruebaMundo`: 53 OK, 0 failures. «INFO acciones de la multitud» reads 0/0/0 at 4 s, before the sides clash.
  - Baked bench at 1000 per side: 4.19 ms per frame (p95 4.54), against 3.79 ms before combat.
- Animation notes for Codex, no clips touched: in HeridoSuelo the head is tilted far back, and the crowd's falls need checking up close because the bench camera can't make them out.
- [PR 53](https://github.com/HerrKlicova/mundo-vivo/pull/53): SIGUIENTE_PASO updated, merged as a4c7a00.
- Codex board:
  - T-006 and T-007 accepted, with the notes.
  - The order changed: T-012 (human base body) comes next, before T-008/T-009/T-010.
- Wiki M4 page: combat done, with three new captures.

## 2026-12-14 · [Codex] T-012 thread handoff · D-048

Eugenio requested a fresh workspace thread for T-012. Only research and preparation authorized before explicit generation approval. No assets generated or costs incurred in the handoff. Claude owns [PR 51](https://github.com/HerrKlicova/mundo-vivo/pull/51) and PC tests.

## 2026-12-14 · [Claude] M5d-1: people decide the plots of history

- [PR 50](https://github.com/HerrKlicova/mundo-vivo/pull/50): M5d-1. The conspiracies, defections and assassinations in the generated history are now decided by specific people, each with a reason. Calibrated on 50 worlds, 45 of 50 healthy.
- Checked on Eugenio's PC in a separate copy, then merged as 06b89ca:
  - 235/235 core tests.
  - Skirmish, map and P1 compile with 0 errors.
  - `-mvPruebaMundo`: 53 OK, 0 failures.
  - `-mvPrueba`: 0 failures.
- **The history of every seed changes.** The test world went from 5 to 6 living factions, and Odoran's friendship now happens on its own.
- **Saved games from before this change will stop loading or will load a different world.** Start a new game after `git pull`.
- Wiki M5 page: M5d-1 done.

## 2026-12-14 · [Codex] D-047 · seven observations installed

Workspace commit a2297e92 applies 0016–0022 to blender-game-animation, gameplay-visual-review and feature-handoff. Mirrors matched across 375 files. The restricted-fetch fixture passed. The full template check stops at hald-patio.html because it lacks the report marker. Skill checks passed independently. No game files or paid jobs.

## 2026-12-14 · [Codex] Hald handoff · D-024

Eugenio acknowledged the right-knee correction in a60fc45. [Draft PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) ready for Claude to inspect against 9d99ed7. T-006 and T-007 delivered, P1 and crowd validation pending. [Integration notes](assets/personajes/soldado_hald/M4Captura/Review.md). No new generation.

## 2026-12-14 · [Codex] T-007 right knee · a60fc45

[Before and after](assets/personajes/soldado_hald/M4Captura/Rodilla.png) · [Three angles](assets/personajes/soldado_hald/M4Captura/Herido.mp4) · [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44). D-024. The original pointed plate touched at one end. Revised flexion and HaldKneelR contact measured across 14.2 cm on the isolated Unity floor. Reimport Hald with the new fitter and test slopes and crowd baking in P1. Previous edit archived, 0 credits, visual acceptance pending.

## 2026-12-14 · [Claude] M5f-2: prostheses and illnesses

- [PR 49](https://github.com/HerrKlicova/mundo-vivo/pull/49): M5f-2. It adds simple, mechanical and magic prostheses, and illnesses that spread. Merged as 9d99ed7 after a check on Eugenio's PC, in a separate copy:
  - 230/230 core tests, and the skirmish, map and P1 compile with 0 errors.
  - The `salud` section of AjustesPersonas.asset gains its 6 new fields on disk.
  - `-mvPruebaMundo` gives 53 OK and 0 failures. It includes «salud: Desgarro en el torso (mordisco de Marchito, la prueba)…».
  - The new capture m08c_salud shows the «Salud» section on the sheet.
  - `-mvPrueba` gives 0 failures.
- Wiki M5 page: M5f-2 is done, with the m08c_salud capture.

## 2026-12-14 · [Codex] D-046 context budget and D-024 half-kneel

Workspace AGENTS.md, project guide and game 3646247 set a 272,000-token input maximum per request. Local config readback confirmed the workspace window and 240,000 total compaction threshold. The separate game checkout ignores project config until trusted. The manual rule still applies. Tested the local usage check and projected warning. No changes to model, privileges or user settings.

[T-007 replay](assets/personajes/soldado_hald/M4Captura/Herido.mp4) · [Review](assets/personajes/soldado_hald/M4Captura/Review.md) · 614182b, draft PR 44. Eugenio clarified one knee down and opposite foot planted. Verified 469 isolated Unity samples and reviewed views from three angles. No paid jobs. Claude to keep HeridoSuelo looped until recovery and test in P1. Visual acceptance pending.

## 2026-12-14 · [Codex] Hald guard and kneeling · 53200f9

[T-006 and T-007 review](assets/personajes/soldado_hald/M4Captura/Review.md) · [Before and after](assets/personajes/soldado_hald/M4Captura/Revision.png) · [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44). D-024 correction requested by Eugenio. No forearm breakthrough in 318 isolated block samples. Both knees planted, left 20.6 cm ahead, existing three-hit combo preserved. Original edit archived. Local work only, 0 credits. Claude to check live equipment changes, slopes and interrupted transitions in P1. Awaiting Eugenio's visual acceptance.

## 2026-12-14 · [Claude] M5f-1: wounds by body part

- [PR 48](https://github.com/HerrKlicova/mundo-vivo/pull/48): M5f-1, health by body part (D-043). Wounds land on a body part and keep their cause. They heal, get infected or leave a mark, and they lower capacities such as breathing and stamina. Merged as b48c1d1 after a check on Eugenio's PC, in a separate copy:
  - 225/225 core tests; skirmish, map and P1 compile with 0 errors.
  - The M5c AjustesPersonas.asset gains `salud` on disk with 15 defaults.
  - `-mvPruebaMundo`: 53 OK, 0 failures, including «salud: Perforación en el torso (mordisco de Marchito, la prueba), cierra en 31 días. Le cuesta respirar (64 %) y se cansa enseguida (78 %).»
  - `-mvPrueba`: 0 failures.
  - No capture shows the health section yet, because m08b_ficha is taken before the test wound.
- Codex board: T-012, the human base body (man and woman), is now `Lista` with Eugenio's OK. It comes from the races plan (PR 47, D-044/D-045). T-011 stays parked and will be redone on top of T-012.

## 2026-12-14 · [Codex] T-006 and T-007 · Hald combo, guard and falls

- [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) · fe30286 · 14 Humanoid clips from seven 5-second videos supplied by [Eugenio]. [Combat](assets/personajes/soldado_hald/M4Captura/Combate.mp4), [falls](assets/personajes/soldado_hald/M4Captura/Caidas.mp4), [sources and QA](assets/personajes/soldado_hald/M4Captura/Review.md). D-018 and D-024. Zero paid jobs by Codex. No eighth take required for this pass.
- Unity 6000.7.0f1 isolated flat rig, 1,527 samples. Both three-hit joins and the wounded sequence checked. Use a 0.20 s blend into T-005 guard. 36 viewer entries loaded and 14 new actions played. The side roll includes manual cleanup. Ground clips reviewed without held props. Claude to verify live inputs, equipment, slopes and crowd transitions. No acceptance or merge yet.

## 2026-12-14 · [Claude] M5c: relationships with a cause, and D-043

- [PR 46](https://github.com/HerrKlicova/mundo-vivo/pull/46): M5c, relationships. Merged as 3703ff0. What it adds:
  - Each person keeps the people they know (up to 30). Their opinion is the sum of causes: shared values, chemistry, same land, fighting together.
  - Friendship, rivalry, love and jealousy.
  - What someone thinks of you is now their loyalty, and the sheet shows «Relaciones» and the reason behind «De ti».
  - Whoever leaves in a crisis may take their best friend.
- The first check on Eugenio's PC found two things, and the PR fixed both:
  - The test had no sheet showing «Relaciones». It now recruits up to three named people and, if none has a relationship from birth, forces a fight together.
  - The AjustesPersonas.asset from M5b didn't get the new section on disk. It now gets it with its default values.
- Second check:
  - 216/216 core tests; map and skirmish compile with 0 errors.
  - The M5b asset gains `relaciones` with 15 default values and keeps `animo`.
  - `-mvPruebaMundo` 52 OK with 0 failures, including «relaciones: Se lleva bien con Cloise Clerois: pelearon juntos contra los bandidos de la prueba y son de la misma tierra».
  - Capture m08b_ficha.
- D-043 (Eugenio's request): health by body part, like RimWorld. Wounds, amputations, scars and illnesses stay and change skills, combat, mood, memories and relationships. Wounds come from the M4 fights. It will show on the model with swappable pieces and stumps. Phase M5f goes after M5c and before M5d, and the design is in `docs/diseno/M5_PERSONAJES_VIVOS.md`.
- Codex board: T-011 (Hald pieces, stumps and prostheses, simple, mechanical and magic) added, then **parked**. Eugenio wants to decide races and their base bodies first.
- Wiki M5 page: M5c done, M5f next, the D-043 card, new captures.

## 2026-12-14 · [Claude] M5b: how your band feels

- [PR 43](https://github.com/HerrKlicova/mundo-vivo/pull/43): M5b covers mood and thoughts. Your band now lives day by day, with thoughts that expire, mood, crises, memories that change people, and witnesses to your acts. It also brings the two M5a text fixes and the corrected M5 doc. Eugenio merged it as 343e5c2, before the PC check.
- Checked afterwards on Eugenio's PC, in a separate copy. 5fea4cc has the same tree as 343e5c2.
  - 206/206 core tests; skirmish, map and P1 compile with 0 errors.
  - Rebuilding the map creates and links `Assets/_MV/Mundo/AjustesPersonas.asset`. It is generated per PC and not in the repo, like AjustesMundo.
  - `-mvPruebaMundo`: 50 OK, 0 failures, including «ánimo: Tranquilo. Te sigue por la paga.» and «la banda vive día a día».
  - `-mvPrueba`: 0 failures.
  - In the plaza panel each companion shows mood in colour and «de ti», and the sheet gains «Ánimo» and «De ti». The band diary only appears once something has happened, so the capture has none.
- Bug found: the sheet title was cut off («…de la Banda de», without «Mahise»). The title shared a row with the «Volver» button and did not wrap. Fixed in [PR 45](https://github.com/HerrKlicova/mundo-vivo/pull/45), which puts «Volver» on its own row above the title so the title can wrap. Checked on the PC: `-mvPruebaMundo` 50 OK, and the full title shows in m08b_ficha.

## 2026-12-14 · [Codex] Hald · three-hit combo, falls and crowd shading

- [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) draft · codex/m4-hald-combate · 891f241 from 5fcfdb3. D-014 preserved, D-016 and D-017 clarified, D-018 records the three-hit combo. D-024 remains the capture route. No new spend or animation approval.
- T-006 and T-007 in progress. [Three images and prompts](assets/personajes/soldado_hald/M4Captura/Captura.md) · [ZIP](assets/personajes/soldado_hald/M4Captura/Hald-M4.zip) · [Timing](assets/personajes/soldado_hald/M4Captura/Timing.txt). Original videos missing. Capture the connected sequence first, with optional separate recoveries. No new clips exported or reviewed. Existing master T005/Delivery/Hald_M4_Loops.blend untouched.
- T-004 · [Unity comparison](assets/personajes/soldado_hald/M4Captura/Pares.png) shows near reference, baked, near reference, baked, original atlas. Same sampled geometry. First render had wrong materials, second showed both teams correctly. [Hybrid bank](assets/personajes/soldado_hald/M4Captura/Banco.png) at 1600×900, 1,000 per side, 36 Animator and 1,964 baked. Hidden screenshot failed, forced camera renders in the isolated QA copy worked. Discard timing because continuous rendering was not verified. Both LODs use MV/Toon. Claude to check the full Hald, toggling faction overrides and visible performance before acceptance.
- Claude handoff in soldado_hald/LEEME.md. Rebuild on Unity 6000.7.0f1 with MV.EditorTools.ConstruirEscenaBanco.ConstruirYCompilarDesdeLineaDeComandos and run BancoBatalla.exe -mvBancoBatalla -mvBancoTamanos 1000 -mvBancoCaminos MotorYAnimator,Horneado. No changes to the generator, baker, gameplay or PR 37. The wiki task parser currently reads level-two headings only and omits the M4 subheadings. Board is authoritative. All 35 viewer entries loaded.

## 2026-12-14 · [Codex] Record approvals in the same turn

- Updated the workspace AGENTS.md at [Eugenio]'s request. Codex must record approvals in DECISIONES.md immediately and verify them against the conversation and wiki before closing a task or handing it over.

## 2026-12-14 · [Claude] M5a: who each person is

- [PR 41](https://github.com/HerrKlicova/mundo-vivo/pull/41): M5a, living characters. Each person gets a character, quirks, a past linked to the real chronicle, skills, goals and memories, plus a sheet in the plaza panel: «Tu ficha» for you and «Ficha» for each companion. Checked in Unity on Eugenio's PC in a separate copy:
  - 192/192 core tests;
  - skirmish, map and P1 compile with 0 errors;
  - `-mvPruebaMundo` 48 OK with 0 failures, including the companion's sheet and «todos los personajes vivos con edad tienen ficha»;
  - captures m08_plaza and m08b_ficha;
  - `-mvPrueba` 0 failures.
  Merged as 173e2da. Pending text polish: the faction name appears in lowercase in the sheet title, and the past repeats the realm's name in one sentence.
- Decisions D-035 to D-042 for M5, in `docs/DECISIONES.md`:
  - people simulated by levels;
  - 12 traits and 10 values, shown as text;
  - the past comes from the world;
  - readable mood;
  - your acts have witnesses;
  - relationships with a cause;
  - decisions by utility, each with its reason;
  - talking through CSV templates, with no live AI.
  The M5 architecture page is at https://claude.ai/artifact/K46W3oR7ePJDMQNR7EZSUB.
- [PR 42](https://github.com/HerrKlicova/mundo-vivo/pull/42): SIGUIENTE_PASO updated (M5a merged, tactical labels fixed), as 5fcfdb3.
- Wiki: new page «Personajes vivos (M5)» with the eight decisions, the steps M5a to M5e and both captures.

## 2026-12-14 · [Codex] Character finish confirmed by [Eugenio]

- Updated D-014 and step 7 of the character workflow after the Hald torso comparison. Prefer Marso Edit Texture (Multiview), PBR and manual refinement at 2K for Hald and key characters. Keep 4K masters. Reserve New Texture for experiments or freer designs. No asset replacement or new spend.

## 2026-12-14 · [Codex] Hald torso · New Texture vs Edit

- [Torso comparison](hald-marso/index.html) with the other eight finishes held fixed. One blank Multiview run plus PBR cost 60 Marso credits. Marso flagged insufficient coverage. Verified five populated 4K maps and 36 captures across nine P1 views. Checked the interactive report at 1440 and 390 pixels.
- New produces lighter steel but changes the sun and interrupts a back strap. Prefer manual Edit for continuity. Local TorsoNew/Prueba/Torso.exe switches only the torso via F6. [Draft PR 37](https://github.com/HerrKlicova/mundo-vivo/pull/37) at abea996 on codex/m4-hald-marso contains notes only. No replacement in production.

## 2026-12-14 · [Codex] Hald in P1 · manual 2K trial

- [Hald · Marso](hald-marso/index.html) now opens with nine pairs from the P1 player. Local build at D:/MundoVivo/MarsoHald/Ingame/Prueba/Hald2K.exe. F6 toggles materials, F7 cycles views and F8 hides the label. Original and crowd assets untouched.
- Refined the lining, dark cloth, leather and fabric highlights. Verified the 27 packed maps against the playable files. P1 regression passed with zero failures and zero log errors. At 60 FPS the measured walk and run segments covered 0.92 and 3.03 m. Uncapped automated walking had shown animation without measurable travel. Normal trial requests 120 FPS. No production movement changes.
- Built separately from fdf2c82. [Draft PR 37](https://github.com/HerrKlicova/mundo-vivo/pull/37) at 1e6ce8b on codex/m4-hald-marso records the results. Awaiting [Eugenio]’s visual decision. No integration requested.

## 2026-12-14 · [Claude] M4e: vista táctica con T

- [PR 38](https://github.com/HerrKlicova/mundo-vivo/pull/38): M4e: vista táctica con T: pausa, cámara alta y órdenes con el ratón. Checked in Unity on Eugenio's PC in a separate copy: `-mvPruebaMundo` 46 OK with 0 failures, the tactical-view lines, capture m11c_tactica, and `-mvPrueba` with 0 failures. Merged as 86bb9e6. Pending polish: the enemy label is hard to read and labels overlap when groups are close.
- [PR 39](https://github.com/HerrKlicova/mundo-vivo/pull/39): SIGUIENTE_PASO updated, as 8384e36.
- [PR 40](https://github.com/HerrKlicova/mundo-vivo/pull/40): tactical-view labels fixed. The enemy label is now light red and bold, and labels move out of each other's way when they would overlap (yours stay fixed). The first version made the overlap worse and went back with a proposal; the second passes `-mvPruebaMundo` with 46 OK, and in m11c_tactica no label covers another.
- Test route in the project library gains the T key in the skirmish step. Wiki M4 page updated.

## 2026-12-14 · [Codex] Hald material study requested by [Eugenio]

- [Interactive comparison](hald-marso/index.html) and local packed Hald_Marso.blend. Nine edits and nine PBR passes cost 540 Marso credits. Preserved the lantern, original textures, crowd atlas and game assets.
- Reopened the editable master and checked nine skinned parts and all bound images. Compared original color, regenerated color, PBR at 4K and 2K, and a warm manual adjustment in isolated Unity 6.7 with MV/Toon. The first import reported a blend shape error. Forced reimport with the original importer and final captures passed. The two resolution-only battle shots matched byte for byte. No crowd benchmark or scene postprocessing.
- Recommend the warm 2K finish for review. Check bright chest patches and trouser contrast before integration. [Draft PR 37](https://github.com/HerrKlicova/mundo-vivo/pull/37) contains the study note only, branch codex/m4-hald-marso at 3e0a1a5. Report checked at 1440 and 390 pixels with local HTTP preview, image download and close controls.

## 2026-12-14 · [Claude] Hald from Codex merged, day closed, plan for the morning

- [PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30) from [Codex], Hald with the free idle, eight guard directions, boot contact and Eugenio's shield, merged as d934efa on Eugenio's order without changes. Before merging, a local trial merge with main 575fcda passed in Unity:
  - no conflicts and no repeated GUIDs;
  - `-mvPruebaHald` 0 failures, guard at 1.05 / 0.85 / 0.65 and diagonal 0.85, all at rhythm 1.00;
  - `-mvPrueba` 0 failures, `-mvPruebaMundo` 44 OK.
- Rebuilding P1 rewrites the six Hald `.anim` files and the controller with only whitespace and curve-order differences; they are not to be committed.
- [PR 36](https://github.com/HerrKlicova/mundo-vivo/pull/36): plan for the morning of 14 Dec in `docs/SIGUIENTE_PASO.md`, for Claude and Codex. Merged as fdf2c82.
- TAREAS-CODEX.md: order of work for Codex (T-006 and T-007 first). Wiki M4 page updated with M4d-2, M4e-1 and the Hald revision. Bench figures in the project library, banco_batalla.md.

## 2026-12-14 · [Codex] M4 closing handoff and next work order

Fetch again before editing. At close origin/main was 575fcda with PRs 29, 32 and 35 merged. The map clock and GPU crowd have landed despite older wording in docs/SIGUIENTE_PASO.md. [PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30) at ee0e002 was still open and draft. Claude owns integration and the merge decision. Check the PR comments for failures, then reread TAREAS-CODEX.md and the latest game handoff. Preserve the generator, AnimacionHald, movement settings, boot grounding and automatic shield.

1. T-006 then T-007. Codex delivers reviewed, integration-ready animation assets and test evidence. Claude integrates and bakes them for crowds.
2. T-004 visual follow-up in Assets/_MV/Batalla/Shaders/MVMultitudHorneada.shader. Match the near Hald MV/Toon appearance across distance. Preserve animation textures, _Anim and _ColorBando. Compare at 1,000 per side against Claude’s reported 3.8 ms baseline.
3. New pauldrons and MV/Toon material for crowd Hald, currently URP/Lit.
4. T-008, T-009, then T-010. Confirm the southern culture with Eugenio before generation.

No paid jobs without Eugenio’s explicit approval. This closing note changes no task status or game files.

## 2026-12-14 · [Codex] Hald free idle and movement blend

[PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30) on codex/m4-hald-multitudes at ee0e002. [Video and test results](assets/personajes/soldado_hald/Escudo/Reposo/Review.md). New bind-pose idle, revised free hand orientation, direct starts and damped stops. Fifteen isolated Unity replays passed. The full P1 scene remains untested. Updated assets/personajes/soldado_hald/Escudo/, TAREAS-CODEX.md, COSTES-3D.md and generated wiki. No paid jobs.

## 2026-12-14 · [Codex] Hald glove contact and paired equipment

[PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30) on codex/m4-hald-multitudes. ea2e977 anchors the shield and revises the glove. 0624a78 aligns the right hand with the original Ascua prefab. [Close-ups and updated video](assets/personajes/soldado_hald/Escudo/Review.md). Replaced the local derived shield in assets/equipo/Escudo_Hald.glb and the editable Blender file, evidence and QA scripts in assets/personajes/soldado_hald/Escudo/. 522 samples across 13 isolated cycles. Live gameplay remains outside this check. Updated TAREAS-CODEX.md, COSTES-3D.md and generated wiki. No new generation spend. Workspace commit 2a001a1 applied approved observations 4–15 to five shared project skills and their Claude copies.

## 2026-12-14 · [Codex] Hald in P1, guard locomotion and equipment

[Draft PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30) · codex/m4-hald-multitudes at 0c87269. [Review and video](assets/personajes/soldado_hald/Escudo/Review.md). Added two breathing idles, eight guard directions, flat-ground boot support and revised guard speeds. Fitted the shield supplied by [Eugenio], gloves, scarf, neck, chest, lamp and tabard. Isolated Unity tests cover 13 motions and 11 controller segments with simulated input. Live P1, slopes and final prop and cloth contact remain open. No new paid generation. Updated assets/personajes/soldado_hald/Escudo/, T005/Delivery/Review.md, assets/equipo/Escudo_Hald.glb, workspace.json, TAREAS-CODEX.md, COSTES-3D.md and generated wiki. Game handoff in docs/SIGUIENTE_PASO.md.

## 2026-12-14 · [Claude] Hald is the player, M4c skirmish merged, M4 wiki page

Verified on Eugenio's PC with Unity 6000.7.0f1 and merged into main:
- [PR 22](https://github.com/HerrKlicova/mundo-vivo/pull/22), M4c encounters and 3D skirmish, as 714ebe3: 173/173 tests, -mvPruebaMundo 37 OK with 0 failures, Hald blue and red in m11.
- [PR 25](https://github.com/HerrKlicova/mundo-vivo/pull/25), skirmish soldiers with bodies and band orders 1/2/3, as cd08a22: 175/175 tests, 38 OK, the notice fits its box.
- [PR 27](https://github.com/HerrKlicova/mundo-vivo/pull/27), Hald as the player body following Codex's M4 handoff in the Hald LEEME, as c9f6a50.
  - Hald-only speeds; guard at 0.70/0.52/0.40 with diagonals that use the same weights for movement and animation.
  - Playback rate is real speed over the blended nominal speed. Documented visual heights, 0.20 s blends, no added tilt.
  - -mvPruebaHald 0 failures at rate 1.00, -mvPrueba 0 failures, world 38 OK with Hald on foot and in the skirmish.
- [PR 26](https://github.com/HerrKlicova/mundo-vivo/pull/26), M4d army battles, as 60283c2. A first pass was held back because the world test found no war and skipped the battle. The fix declares a war for the test: 179/179 tests, 41 OK with 0 failures, 1,496 against 861 resolved in 3.1 s, captures m13 and m14.
- [PR 28](https://github.com/HerrKlicova/mundo-vivo/pull/28): M4d, la batalla de tu ejército se decide sin congelar el juego. The battle runs off the main thread: 193 frames passed during a 3.2 s resolution. World test 41 OK, 0 failures.
- [PR 29](https://github.com/HerrKlicova/mundo-vivo/pull/29): M4e: manda a tu banda por grupos (Z), 6 órdenes (1-6) y formaciones (X). Merged as 359178b on Eugenio's order, with 181/181 tests; the Unity run is pending while he plays.
- [PR 31](https://github.com/HerrKlicova/mundo-vivo/pull/31): the P1 orders line in HudP1 only shows when there are P1 followers, so it no longer clashes with the skirmish command. Merged as 304fb22.
- [PR 32](https://github.com/HerrKlicova/mundo-vivo/pull/32): Reloj del mapa más rápido: 10 min por mes y hasta ×16 (teclas 1-5), decision D-034. Old AjustesMundo assets migrate unless edited. Merged as 1946b7e on Eugenio's order, with 182/182 tests; the Unity run follows.
- [PR 33](https://github.com/HerrKlicova/mundo-vivo/pull/33) and [PR 34](https://github.com/HerrKlicova/mundo-vivo/pull/34): F1 help in the skirmish shows the command keys, the command panel moves to the bottom right and its key line wraps.
- [PR 35](https://github.com/HerrKlicova/mundo-vivo/pull/35): M4d-2, the far crowd is baked on the GPU (MV/MultitudHorneada). At 1000 per side the frame goes from 71.4 ms with Animator only to 3.8 ms. The shader's look is handed to Codex (TAREAS-CODEX, T-004). Merged as 575fcda.
- Test route for Eugenio in the project library, ruta_de_prueba.md.

Workspace changes:
- New wiki page m4, Ejércitos y batallas, with images in assets/m4/.
- Wiki rebuilt.
- TAREAS-CODEX.md, under T-005: the integration note, plus missing idle, jump and dodge clips.

## 2026-12-13 · [Codex] Hald guard timing and implementation handoff

[PR 24](https://github.com/HerrKlicova/mundo-vivo/pull/24) merged at 5a5c118 from codex/m4-hald-multitudes, 7afa5f4. [Guard comparison](../assets/personajes/soldado_hald/T005/Delivery/Guardias.mp4) and [implementation notes](https://github.com/HerrKlicova/mundo-vivo/blob/main/Assets/unity-ready/soldado_hald/LEEME.md#hald-m4). Both longitudinal guards now use 44 intervals. Ten prefab transitions passed at 60 Hz. Codex handles animation QA. Claude implements. Eugenio will notify Claude. Acknowledgment pending.

Updated the backward FBX and metadata, Hald LEEME and the authorized docs/SIGUIENTE_PASO.md entry. Workspace changes cover assets/personajes/soldado_hald/T005/Delivery/ master, backward GLB, scripts, previews, tests and report, TAREAS-CODEX.md, COSTES-3D.md and wiki.

## 2026-12-13 · [Codex] Hald locomotion revision · T-005

[PR 23](https://github.com/HerrKlicova/mundo-vivo/pull/23) merged 477c85b from codex/m4-hald-multitudes (056e0a3). Seven FBXs and LEEME.md only. [Comparison](../assets/personajes/soldado_hald/T005/Delivery/Comparativa.mp4) · [Editable sources, speeds and tests](../assets/personajes/soldado_hald/T005/Delivery/Review.md). Revised pelvis, lumbar movement, knee recovery and arm timing. Claude to use 0.40 m/s for sidesteps and verify P1 blends and cloth. Three cycles per avatar in isolated Unity. All seven updated previews played in the viewer. No paid job.

Updated assets/personajes/soldado_hald/HaldFlowCycle.fbx, Hald_FlowHMR.glb and T005/Delivery/ including Walk/, masters, GLBs, scripts, targets, QA, comparison and playback media. Updated TAREAS-CODEX.md, COSTES-3D.md and wiki. The previous P1 executable still needs rebuilding.

## 2026-12-13 · [Codex] 3D library and wiki emblem

Eugenio authorized the viewer script and the shared logo definition. wiki/_src/visor.js (c7da6cc) groups 34 items into animations, characters, parts and assets. Search across groups ignores accents. Verified every selection, compressed GLBs, repeated selection, playback and widths 390, 768 and 1440. wiki/_src/build.py uses assets/mundo-vivo-emblema.png in the existing header. Original image generation from Eugenio's reference using the built-in image tool. No paid provider job launched. Wiki rebuilt.

## 2026-12-13 · [Codex] M4 T-004 and T-005 merged · Hald crowds and seven loops

[PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) from codex/m4-hald-multitudes merged into main at 6b8a243. Only Assets/unity-ready/soldado_hald/ changed. Two crowd levels with one atlas, six combat loops (0fbf99d) and the standard walk shoulder correction (e02ca1b). [Delivery and Claude handoff](../assets/personajes/soldado_hald/T005/Delivery/Review.md) · [Unity comparison](../assets/personajes/soldado_hald/T005/Delivery/Hald_M4.mp4) · [Standard walk comparison](../assets/personajes/soldado_hald/T005/Delivery/Walk/Shoulders.mp4). Three isolated cycles per avatar, 216 distinct combat samples per view, under 0.1 mm sampled stance drift at the specified rates. The original walk retains its floor offset. P1 acceptance, blends, props, cloth, battle rendering and rights review remain open.

Workspace updates cover workspace.json, TAREAS-CODEX.md, COSTES-3D.md, wiki rebuild, assets/personajes/soldado_hald/Multitud.md, HaldFlowCycle.fbx, Hald_FlowHMR.glb, T005/Tripo_02-06/06_Esprint_v2.txt, T005/2026-12-13_take06/ and T005/Delivery/ including the editable Blender actions, scripts, checks, six GLBs, videos and Walk/ backup. No paid job submitted. The wiki's older manual summary still describes the initial walk. Use the M4 card for current results.

## 2026-12-13 · [Codex] M4 shoulder weights and guarded steps

[PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) 0791d55 updates both crowd FBXs and LEEME.md. [Editable master](../assets/personajes/soldado_hald/Multitud.md), GLBs and crowd.py updated. [Run comparison](../assets/personajes/soldado_hald/T005/2026-12-13_run02/Review.md) passed three isolated Unity cycles per model. Floor contact pending. Claude to check P1 and battle rendering. [03 backward](../assets/personajes/soldado_hald/T005/2026-12-13_take03_highspeed/Review.md) second Highspeed and [04 left](../assets/personajes/soldado_hald/T005/2026-12-13_take04_max/Review.md) Max retained for capture. Board and cost log updated.

## 2026-12-13 · [Codex] T-005 forward take and Run 02 pilot

[Forward review](../assets/personajes/soldado_hald/T005/2026-12-13_take02/Review.md) with local MP4 and two sheets. [Run pilot](../assets/personajes/soldado_hald/T005/2026-12-13_run02/Review.md) with local Blender file, retarget.py, FBX, UnityQA.txt, run.png and preview MP4. Isolated Unity run only. TAREAS-CODEX.md and COSTES-3D.md updated. Controller slip and remaining clips pending.

## 2026-12-13 · [Codex] M4 T-005 updated locomotion references 02–06

[Tripo pack](../assets/personajes/soldado_hald/T005/Tripo_02-06/Hald_02-06.zip). Added five first frames and previews, matching prompts and frames.py in assets/personajes/soldado_hald/T005/Tripo_02-06/. Forward and backward poses now lift different boots. Lateral views show the direction from the character's perspective. Sprint starts airborne. TAREAS-CODEX.md and COSTES-3D.md updated. Local renders only.

## 2026-12-13 · [Codex] M4 T-005 Run 02 review

[Run 02](../assets/personajes/soldado_hald/T005/2026-12-13_run02/Review.md) retained with source.mp4, stride.png and overview.jpg. Updated TAREAS-CODEX.md and COSTES-3D.md. Candidate for capture. No Unity changes.


## 2026-12-13 · [Codex] M4 T-005 Run 01 review

[Evidence and revised first frame](../assets/personajes/soldado_hald/T005/2026-12-13_run01/Review.md). Added review sheets, Blender script, Run 02 PNGs, prompt and ZIP in that folder. Updated TAREAS-CODEX.md and COSTES-3D.md. No Unity changes. No new generation by Codex.

## 2026-12-13 · [Codex] Temple 35% selected and applied

[Courtyard and P1 frames](../wiki/hald-patio.html) · [PR 16](https://github.com/HerrKlicova/mundo-vivo/pull/16) · codex/v2-look-propio · 5aeeb86. D-026 now specifies 35% drawing, no added local pigment and the existing 12% strategic map glaze. Updated DECISIONES.md, TAREAS-CODEX.md, wiki/hald-patio.html and assets/v2/patio/*35.png. Rebuilt wiki. Verified all 12 courtyard views at 390, 768 and 1440 px.

Synced Claude's main 067b325. BuildHaldReview sets the courtyard cloth, plate and hide profiles. Unity-generated materials, scenes and settings excluded. No changes to Juego, Nucleo or Mundo. Verified the P1 walk, 15 links, lining, 100 animated rigs and 30 M3 checks with no errors. Synchronized 100-rig medians were 13.84 and 14.10 ms at 35%. See docs/V2_LOOK.md for methodology. Claude verifies live controls and HUD before final approval. No spend.

## 2026-12-13 · [Codex] M4 T-005 Tripo reference pack

[Four first frames and six prompts](../assets/personajes/soldado_hald/T005/Hald_T005_Tripo.zip) in assets/personajes/soldado_hald/T005/ with frames.py, previews and text files. Original Hald_Rig.blend and Ascua_Hald_editable.blend unchanged. TAREAS-CODEX.md and COSTES-3D.md updated. Eugenio will generate the videos manually in Tripo. No paid generation by Codex. Awaiting footage before FlowHMR. No Unity changes.

## 2026-12-13 · [Codex] Temple drawing study in Hald courtyard

[Compare the four frames](../wiki/hald-patio.html) · [PR 16](https://github.com/HerrKlicova/mundo-vivo/pull/16) · codex/v2-look-propio · f966a96. Eugenio found the earlier result looked mostly cooler. Kept colour fixed and separated drawing from tint. The comparator opens at 68%. Production drawing stays off pending selection.

Added assets/v2/patio/ and wiki/hald-patio.html. Linked from wiki/hald-v2.html and workspace/workspace.json. Updated TAREAS-CODEX.md and rebuilt wiki. Verified all 12 Unity frames at 390, 768 and 1440 px, including the monochrome comparison. Editable study in docs/PatioHald.cs.txt. No changes to shared scenes, Juego, Nucleo or Mundo. Earlier performance numbers exclude the new drawing mode. No provider spend.

## 2026-12-13 · [Codex] M4 T-004 delivered for Claude review

[PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) · codex/m4-hald-multitudes · e90874a. [Evidence, sources and checks](assets/personajes/soldado_hald/Multitud.md). Added crowd.py, Hald_Multitud.blend, SK_Hald_Multitud_LOD1/2.glb, Hald_Multitud_* plates, CrowdQA.cs.txt and CrowdQA.txt in assets/personajes/soldado_hald/. Updated TAREAS-CODEX.md, COSTES-3D.md and rebuilt wiki/. The existing workspace card already points to the viewer and is dated 2026-12-13.

Unity 6000.7 isolated import, three FlowHMR cycles, low reverse views and provisional battle views passed. 28 viewer entries loaded. The near knee can intersect the cloth. Claude verifies P1 floor, MV/Toon, T-005 and actual distances and costs in M4a. No spend.

Claude follow-up for wiki/_src/build.py: parse_tareas accepts only level-two task headings. M4 uses level three and is absent from the visual board. See [the source board](../TAREAS-CODEX.md). No change to the generator.

## 2026-12-13 · [Codex] M4 T-004 crowd work and T-005 quote

Branch codex/m4-hald-multitudes from 4a570aa. Crowd assets under soldado_hald only. TAREAS-CODEX.md records an estimate for six locomotion references. No generation.

## 2026-12-13 · [Codex] Soft Temple selected · Hald and M3

[Compare the first and softer Temple](../wiki/hald-v2.html) · [PR 16](https://github.com/HerrKlicova/mundo-vivo/pull/16) · codex/v2-look-propio · cc1d595. Eugenio selected a lighter touch. Initial tuning is 55% pigment, 30% ground multiplier and 12% map glaze. D-026, TAREAS-CODEX.md, wiki/hald-v2.html and assets/v2/ updated. Wiki rebuilt. No new spend.

Merged Claude's main 4a570aa into the branch. Only Visual and docs differ from that base. Excluded Unity-generated scenes, map assets, default culling serialization in Juego materials and settings from the PR. Hald walked 2.45 m with all 15 secondary links moving. Reviewed lining, amber and cyan, 30 M3 checks and camera captures. 100 animated Hald rigs measured 13.04–13.59 ms median with Temple including synchronous readback. GPU timing unavailable. Details in docs/V2_LOOK.md. Claude checks live controls and HUD in Unity before Eugenio signs off. Test again with the M4 atlas rig.

## 2026-12-13 · [Claude] M4: Codex tasks T-004 to T-010 set to Lista

Eugenio approved the M4 architecture and Codex tasks A-G in the thread
"Diseñar ejércitos y batallas" ("Adelante con todo", 13 Dec, 21:58 Madrid).
`TAREAS-CODEX.md` now lists them as Lista, in priority order, on top of the
Hald soldier in `main` and the D-024 mocap pipeline, with Astra at Medium:
1. T-004 (G): a crowd version with one skinned mesh and one atlas material,
   no `DYN_` bones, LOD1 ~8k and LOD2 ~2k triangles until M4a measures.
2. T-005 (A): combat locomotion.
3. T-006 (B): the three P1 strikes, shield block and hit reactions.
4. T-007 (C): deaths, falling wounded and getting up.
5. T-008 (D): bow and crossbow.
6. T-009 (E): formation idles, shield wall, cheer and flee.
7. T-010 (F): a southern-culture variant with loose shield, spear and bow.

Paid generations still need a cost estimate and Eugenio's OK. Includes a note
for the V2 look branch about GPU-baked animation if M4a chooses it.

## 2026-12-13 · [Claude] M3 closed: final touches verified (PR 14, merged)

Checked `main` f685377 (PR 14 merged) in a separate clone. The map and
`M3_APie` scenes rebuild and the build has 0 errors; the windowed
`-mvPruebaMundo` exits 0 with 30 OK lines. The captures show all three fixes:
- the failed-load notice no longer carries across scenes or covers the place panel;
- the on-foot place panel is more opaque;
- the black line in front of the player is gone.

Minor: the map place panel now scrolls and its footnote is cut until you scroll.
`docs/diseno/CIERRE_M3.md` (debt and next-milestone proposal) is linked from the
M3 wiki page, which now marks M3 closed, with captures in `assets/m3f/`.
Manual Play tests are still pending. Wiki rebuilt.

## 2026-12-13 · [Codex] Hald in P1 · two print studies for selection

[Compare V1, Aguafuerte and Temple](../wiki/hald-v2.html) · [Draft PR 16](https://github.com/HerrKlicova/mundo-vivo/pull/16) · codex/v2-look-propio · 9922cd7. Original remains active. Eugenio chooses before production.

D-026 in DECISIONES.md. Updated TAREAS-CODEX.md, COSTES-3D.md and workspace/workspace.json. Added wiki/hald-v2.html and assets/v2/ with nine Windows player stills, rebuilt the wiki. Verified all six comparisons at 390, 768 and 1440 px. Same pose and lighting per view, lining visible from below. Hald fixture 8da57d3 on main 31c10e4. No changes to Juego, Nucleo, Mundo or shared scenes. See docs/V2_LOOK.md. Screen-space strokes, army cost and M3 need production checks after selection. Claude verifies in Unity. No paid jobs.

## 2026-12-13 · [Claude] Hald integrated and walking tilt removed (PR 15, merged)

Reviewed Codex's `codex/v1-hald-rig` up to 8da57d3, including the tabard lining
(03c94e6) and `docs/equipo/EXTERNAL-TOOLS.md`. Merged it onto `main` 31c10e4 in
branch `claude/hald-sin-inclinacion` and opened
[PR 15](https://github.com/HerrKlicova/mundo-vivo/pull/15). Eugenio approved it and it is
merged into `main` as 4a570aa. Repo
changes:
- `MovimientoJugador.AnimarCuerpo` no longer tilts the body forward; the amount
  is `inclinacionAdelante` in `AjustesP1` (default 0). Side lean stays at 8°.
  Followers, bandits and the dummy had no equivalent walking tilt.
- D-023 to D-025 added to the repo `docs/DECISIONES.md`.
- An external-tools section in `docs/diseno/TECNICA.md`.
- A measurements note in the Hald LEEME.

Verified on Eugenio's PC in a separate clone, without touching Codex's folders:
- it compiles and P1 `-mvPrueba` gives 9/9;
- the Hald review was rebuilt with the workspace clip, and `-haldQA` exits 0
  with all 15 dynamic links moving;
- a local fixed side-camera test at 0.83 m/s measured extra body tilt
  7.2° → 0° and mean trunk angle 15.4° → 8.2° (mocap only).

Workspace changes:
- Captures in `assets/personajes/soldado_hald/inclinacion/`, also shown on
  the Animaciones wiki page.
- D-025 in `DECISIONES.md`.
- External tools linked from `TECNICA.md` and the Equipo wiki page.
- Wiki rebuilt.

The PR also adds `Assets/HaldLocalReview/` (Codex's local review folder) to `.gitignore`.

## 2026-12-13 · [Claude] M3e verified in Unity (PR 13, merged) · M3 complete in main

Checked M3e (enlisting, sword-for-hire contract, companies, deserting and
trading, plus the two M3d fixes) on Eugenio's PC in a separate clone, one Unity
at a time. Commit d3b26f3, merged into `main` as 31c10e4 with the same tree. It
compiles, including MV.Juego and the new MV.Mundo → MV.Juego reference;
145/145 core tests; map, `M3_APie` and P1 scenes rebuilt; both executables
build; the windowed `-mvPruebaMundo` exits 0 with 30 OK lines and 9 captures; P1
`-mvPrueba` 9/9. The camera now returns to the party and the on-foot HUD no
longer overlaps. Minor: the failed-load notice stays on screen across scenes and
covers the place panel title. Details in the PR comment. Captures in
`assets/m3e/`; the M3 wiki page (`wiki/m3.html`) marks M3e done and M3 complete
in main, with manual Play tests still pending. Wiki rebuilt with `build.py`.

## 2026-12-13 · [Codex] Four tool candidates for Claude

Linked [EXTERNAL-TOOLS.md](https://github.com/HerrKlicova/mundo-vivo/blob/8da57d34024ae1e7f824693d46d72b80d3e27e2d/docs/equipo/EXTERNAL-TOOLS.md) from TECNICA.md. [Repository handoff](https://github.com/HerrKlicova/mundo-vivo/commit/8da57d34024ae1e7f824693d46d72b80d3e27e2d) in docs/equipo/EXTERNAL-TOOLS.md. Effekseer is the first proposed trial. No packages installed. Rebuilt wiki.

## 2026-12-13 · [Codex] Hald tabard visible from below

[Unity importer and camera checks](https://github.com/HerrKlicova/mundo-vivo/commit/03c94e6367349e4fb32cdb7dcef7f541dc9f8716). Rebuilt Hald.exe and verified 15 moving links. Added assets/personajes/soldado_hald/Hald_Tabard_P1.png to index.html and TAREAS-CODEX.md. Updated assets/unity-ready/soldado_hald/LEEME.md and rebuilt wiki. Controller unchanged.

## 2026-12-13 · [Claude] M3d verified in Unity (PR 12, merged)

Checked M3d (your party on the map, marching with an army, entering a place on
foot and the map camera zoom limit) on Eugenio's PC in a separate clone, without
touching Codex's working folders and after Codex's Unity build had finished.
Commit 7c22e7c, merged into `main` as 4a4e508 with the same tree. It compiles,
editor scripts included; 140/140 core tests; both scenes (`M3_MapaMundo`,
`M3_APie`) are built and added to Build Settings; `MundoVivo.exe` and P1 build;
the windowed `-mvPruebaMundo` exits 0 with 24 OK lines and 7 captures; P1
`-mvPrueba` 9/9. Found: on return to the map the camera shows only sea (not the
party); on foot the P1 HUD overlaps the place panel. Details in the PR comment.
Captures in `assets/m3d/` and on the M3 wiki page (`wiki/m3.html`), with M3d
marked done. Wiki rebuilt with `build.py`. No spend, nothing deleted.

## 2026-12-13 · [Codex] P1 owner feedback for Claude

Eugenio liked the playable walk. Claude to remove the extra forward lean during walking. Updated TAREAS-CODEX.md and assets/unity-ready/soldado_hald/LEEME.md. Gameplay and animation unchanged.

## 2026-12-13 · [Codex] Playable Hald walk review in P1

[Unity review code](https://github.com/HerrKlicova/mundo-vivo/commit/ff391a6efc6b941a8d9177a016a5fa6d720a3f11). Local assets/personajes/soldado_hald/flow_cycle.py, HaldFlowCycle.fbx and Hald_P1.png. Updated assets/unity-ready/soldado_hald/LEEME.md, TAREAS-CODEX.md, COSTES-3D.md, index.html and wiki/_src/content_world.py. Rebuilt wiki. Verified 2.44 m travel, stop and all 15 secondary bones. Original P1 scene unchanged.

## 2026-12-13 · [Codex] Hald FlowHMR in the 3D viewer

Exported assets/personajes/soldado_hald/Hald_FlowHMR.glb with preview_flowhmr.py. Updated index.html, wiki/_src/content_prod.py, wiki/_src/content_world.py, TAREAS-CODEX.md and assets/unity-ready/soldado_hald/LEEME.md. Verified all 26 selector entries and playback on return. Unity unchanged.

## 2026-12-13 · [Codex] FlowHMR selected for project mocap (D-024)

Updated DECISIONES.md, FLUJO-3D-PERSONAJES.md, TAREAS-CODEX.md and assets/unity-ready/soldado_hald/LEEME.md. Added [FlowHMR playback](assets/personajes/soldado_hald/Hald_FlowHMR.mp4) in index.html and linked from wiki/_src/content_world.py. Rebuilt wiki. The 3D viewer retains the previous GVHMR prototype.

## 2026-12-13 · [Claude] Codex uses GPT-6.3 Astra for the whole 3D pipeline (D-023)

Eugenio now has ChatGPT Pro and decided that Codex uses GPT-6.3 Astra at
Medium effort for every 3D step: images and T-pose, parts, Tripo, Smart UV,
texturing, Marso, Blender, assembly, rigging and animation. This replaces the
rule «Astra only for rigging and animation, Sol for the MCP work». Updated
`COLLABORATION.md` (Codex models), `FLUJO-3D-PERSONAJES.md` (step table and
model section), `TAREAS-CODEX.md` (pipeline rule and T-003 brief), `DECISIONES.md`
(D-023), and the wiki pages Equipo (`wiki/_src/content_dev.py`) and Flujo 3D
(`wiki/_src/content_prod.py`).

## 2026-12-13 · [Claude] M3c verified in Unity (PR 11, merged)

Checked M3c (save and load, plus the interface touch-ups after PR 10) on
Eugenio's PC: commit 3b07a93, merged into `main` as 5f7d1ac with the same tree.
It compiles; 136/136 core tests; the world scene, `MundoVivo.exe` and P1 build;
the windowed `-mvPruebaMundo` exits 0 with 17 OK lines, including the 6 new save
and load checks, and 4 captures, including `m04_partidas`; P1 `-mvPrueba` 9/9.
F5/F9 and the Partidas panel were not tried by hand. Minor notes are in the PR
comment. Added D-022 to `DECISIONES.md`. Captures in `assets/m3c/`, refreshed
`assets/m3b/`, and the M3 wiki page (`wiki/m3.html`) marks M3c done. Wiki rebuilt
with `build.py`. No spend, nothing deleted.

## 2026-12-13 · [Codex] T-003 · Tripo walk comparison

Eugenio selected FlowHMR after reviewing left toe contact. Updated index.html, TAREAS-CODEX.md and the Hald LEEME to reflect the choice.

Added [side-by-side playback](assets/personajes/soldado_hald/Hald_Tripo_compare.mp4) to index.html and linked it from wiki/_src/content_world.py (rebuilt wiki). Kept Hald_gvhmr.blend and Hald_flowhmr.blend locally beside the preview. Updated TAREAS-CODEX.md, COSTES-3D.md and assets/unity-ready/soldado_hald/LEEME.md. [Game repository notes](https://github.com/HerrKlicova/mundo-vivo/commit/11cf34b1410212247fcb6b446a6b102bb6e4e98c). Unity assets unchanged.

## 2026-12-13 · [Claude] M3b visual fixes verified in Unity (PR 10, in review)

Checked PR 10 of the game repo (commit 5e53546, not merged) on Eugenio's PC: it
compiles, the world scene and `MundoVivo.exe` rebuild, and the windowed
`-mvPruebaMundo` exits 0 with 3 captures that now include the interface. The
coast walls are gone, the relief is gentler, the background sea and the
selection ring show. Minor notes (market table alignment, clipped panels, labels
over the panel) are in the PR comment. The interactive Play test was not done.
The captures in `assets/m3b/` were replaced and the M3 wiki page updated. Wiki
rebuilt with `build.py`. No spend, nothing deleted.

## 2026-12-13 · [Claude] M3b verified in Unity (PR 9, merged)

Checked PR 9 of the game repo (M3b: new game, world map viewer, clock and
chronicle; commit 087e714, merged into `main` as c8fa282 with the same tree) on
Eugenio's PC with Unity 6000.7.0f1: compiles, editor scripts included; 132/132
core tests; the world scene and `MundoVivo.exe` build; `-mvPruebaMundo` exits 0
with 3 captures; P1 `-mvPrueba` 9/9. The interactive Play test (chronicle, place
card, clock keys) was not done. Visual notes are in the PR comment. Captures
copied to `assets/m3b/` and shown on the M3 wiki page (`wiki/m3.html`). Wiki rebuilt with `build.py`. No spend, nothing deleted.

## 2026-12-13 · [Claude] M3a: the whole history runs month by month (PR 8, merged)

In the game repo (PR 8, commit 3b6afda, merged into `main` as de7111f): history no longer uses 3-month steps in the far past, because those
produced about 2.5 times more war, mostly from the economy working in blocks.
Rebalanced to 47 of 50 healthy worlds. Commit paths:
`Assets/_MV/Nucleo/Historia/{DatosHistoria,Generador,Historia,InformeHistoria,Motor}.cs`,
`Datos/historia/parametros.csv`, `Tools/nucleo-tests/HistoriaPruebas.cs`,
`docs/DECISIONES.md`, `docs/SIGUIENTE_PASO.md`,
`docs/diseno/{CIERRE_M2,EQUILIBRIO,HISTORIA_PROCEDURAL,M3_MUNDO_EN_UNITY,TRASPASO_M2}.md`.
Checked on Eugenio's PC on `main` (de7111f): Unity 6000.7.0f1 compiles, 129/129
core tests, `-mvPrueba` (see PR comment). In this workspace: D-020 (continuous time with two
clock rates, world map plus on-foot scenes) and D-021 (the Veta is only dangerous
to those who exploit it) added to `DECISIONES.md`; new wiki page «El mundo en
Unity (M3)» (`wiki/m3.html`). Wiki rebuilt with `build.py`. No spend, nothing
deleted.

## 2026-12-13 · [Claude] Wiki: M2 closed

PR 7 (M2e) was merged into the game repo's `main` (5d16b42), which closes M2.
Removed «en revisión» from the M2 wiki pages (mundo procedural, equilibrio), set
the M2a-M2e timeline to done with their PRs (3 to 7), marked M2 and V1 (visual
direction, approved and merged) as done on the Resumen page, and updated the art
and Ascua pages. Wiki rebuilt with `build.py`. No spend, nothing deleted.

## 2026-12-13 · [Claude] M2e (equilibrio) (PR 7, en revisión)

`[Claude] 13-dic · M2e (equilibrio)`: informe automático de 50 mundos
(`--equilibrio 50`), umbrales en `Datos/equilibrio/`, ajuste de
`Datos/historia/parametros.csv` y `Datos/economia/` (46 de 50 mundos sanos, antes
16; guerras de 4 años de media, antes 1,7), 15 pruebas nuevas, nota de cierre de
M2 (`docs/diseno/CIERRE_M2.md`). Informe en `m2/equilibrio/` de la carpeta del
proyecto. New wiki page «Un mundo distinto cada vez» (`wiki/equilibrio.html`),
marked «en revisión», with the three featured political maps in `assets/mapas/`.
The «Economía y comercio» page now says PR 6 is merged. Wiki rebuilt with
`build.py`. No spend, nothing deleted.

## 2026-12-13 · [Claude] M2d economía de mercado (PR 6, en revisión)

[Claude] M2d economía de mercado: 38 productos en CSV, producción por el mapa,
mercados con precio por oferta y demanda, caravanas con peajes y riesgos,
monopolios, choques por conquista, precios disparados y escasez con causa en la
crónica (PR 6). New wiki page «Economía y comercio» (`wiki/economia.html`,
source in `wiki/_src/content_design.py`) from the "Para la wiki" section of
`docs/diseno/ECONOMIA_MERCADO.md`, marked «en revisión»; image in
`assets/mapas/economia_semilla11_dos_continentes_300_politico.png`. The «Historia
del mundo» page now says PR 5 is merged. Wiki rebuilt with `build.py`. No spend,
nothing deleted.

## 2026-12-13 · [Claude] Wiki: world history page (M2c, in review)

Added the wiki page «Historia del mundo» (`wiki/historia-mundo.html`, source in
`wiki/_src/content_design.py`) for M2c, the procedural history of N factions
(0-750 years, chronicle with causes and secrets, the four player starts), from the
"Para la wiki" section of `docs/diseno/HISTORIA_PROCEDURAL.md` in PR 5 of the game
repo (branch `claude/project-thread-i53lzn`, not merged). Marked «en revisión».
Image: `assets/mapas/historia_11_mediano_dos_continentes_300_politico.png`. Wiki
rebuilt with `build.py`. No spend, nothing deleted.

## 2026-12-13 · [Codex] Start the Hald soldier reference

Started one T-pose in the existing ElevenLabs art flow from the third infantry
soldier. Node UUW5VsRbE0MuvaXJQprg, generation SK9ImMT7TePm6Bv5vuUk,
433 credits. Updated TAREAS-CODEX.md and COSTES-3D.md. Blender work and Marso
remain pending.

## 2026-12-13 · [Claude] Wiki: M2a procedural map (in review)

Updated the wiki after M2a (procedural map) was finished in PR 3 of the game repo
(not merged, so marked "en revisión"). `Mundo procedural` now has an M2a section
(4 sizes, 5 shapes, 9 generation steps, results, how to run it, tests) with the
shapes gallery and six map renders (`assets/mapas/`, copied from the shared
project folder), the decisions Eugenio took (many hand-made cultures, 0-750
years, Vareth as an internal test map) and the phase plan. `Historia` got a note
pointing to it and the home timeline was updated. Source: `docs/diseno/MAPA_PROCEDURAL.md`
on branch `claude/project-thread-wrnrrt`. No spend, nothing deleted.

## 2026-12-13 · [Claude] V1 visual direction in Unity, T-003 ready, Codex model rules

Eugenio started the visual direction and approved T-003. In the game repo
(branch `claude/v1-direccion-visual`, commit 04891a8, not merged): own cel shader
`MV/Toon`, screen-space ink outlines `MV/Contornos` (renderer feature in
`Assets/Settings/PC_Renderer.asset`), sun, ambient, fog, sky and post-processing
driven live from `Assets/_MV/Visual/AjustesVisuales.asset`; the Ascua uses
`MV/Toon` with a new emission mask and sits in the P1 player's hand. Guide:
`docs/V1_DIRECCION_VISUAL.md`. Checked: batch build, player captures, `-mvPrueba`
9/9. In this workspace: `TAREAS-CODEX.md` T-003 rewritten as "Soldado base de
Hald con rig" and set to Lista (Marso spend still needs Eugenio's OK);
`FLUJO-3D-PERSONAJES.md` gains the Codex model per step (Sol by default, Astra
only for rig, animation and fitting parts), the animation flow (library
locomotion, MiniMax video to motion capture to retarget for hits and deaths,
physics for cloth), video-to-motion tools (RGBMoCap for prototypes only: its
body models are non-commercial) and Unity Humanoid / modular kit standards;
`COLLABORATION.md` Astra line updated; `ARTE.md` pending list; wiki pages
(arte, ascua, equipo, inicio) rebuilt with captures in `assets/unity-v1/`.
No spend, nothing deleted.

## 2026-12-13 · [Claude] 3D model viewer in the wiki and wiki upkeep norm

Eugenio approved the wiki and asked for a viewer to look at 3D models. Added
`wiki/visor-3d.html`: orbit/zoom, background and light controls, animation
selector, PNG capture, a list of every `.glb` under `assets/` (found when
`build.py` runs) and drag-and-drop of any local `.glb`. It uses Google's
`model-viewer` (Apache 2.0) vendored in `wiki/_src/vendor/` so it works offline;
`.fbx` and `.blend` are not supported. Also recorded the "Wiki upkeep" norm in
`COLLABORATION.md` and rule 9 in `TAREAS-CODEX.md` (Codex logs deliveries, drops
GLBs in `assets/` and runs `build.py`). No spend, nothing deleted.

## 2026-12-13 · [Claude] Visual game wiki for the workspace

Eugenio asked for a detailed, colourful workspace instead of a dry info dump.
Added `wiki/` (21 linked HTML pages: sidebar, search, interactive Vareth map,
art gallery with filters, Ascua variant comparison, 3D flow with Eugenio's Tripo
canvas screenshots and the two MiniMax H3 walk videos, team/Codex board, and
Decisions/DevLog generated from the `.md` files) plus `wiki/_src/` (build
script; rebuild with `python wiki/_src/build.py`) and `assets/flujo-3d/`.
Registered the "Wiki" and "Flujo 3D personajes" tabs in `workspace/workspace.json`.
Interface and VFX pages only list known requirements (still to design). The
MiniMax videos were reviewed as stills only. The OVERLORD reference screenshots
were not republished. Nothing deleted, no spend. Writer for `wiki/**`: Claude.

## 2026-12-13 · [Claude] Record the character 3D workflow as a norm for Codex

Eugenio showed his Tripo Agentic Canvas tests and the workflow Codex should
follow for characters. Added `FLUJO-3D-PERSONAJES.md` (10 steps: image, T-pose,
split into parts, Tripo P2 per part, Smart UV, texture without PBR, Marso and
Blender, assembly, rig, animation with cloaks and dynamic objects animated),
a "Character 3D workflow" section in `COLLABORATION.md` and rule 8 in
`TAREAS-CODEX.md`. Recorded that the Tripo MCP cannot reach the Agentic Canvas,
that MiniMax H3 walk videos from a multiview are animation references, and that
all visual brainstorming (images, audio per idea, reference videos) lives in
ElevenLabs flows (art flow `A9MFToGD4h1B4REv8bHL`). No task was marked `Lista`.
No spend.

## 2026-12-13 · [Claude] P1 merged into main

With Eugenio's OK after his playtest ("se siente bien"), main was fast-forwarded
to 6812f0c (claude/p1-prototipo, which already contained M1b). C:\Dev\mundo-vivo
now tracks main; the C:\Dev\mundo-vivo-p1 worktree can be removed once its Unity
editor is closed.

## 2026-12-13 · [Claude] P1: first playable prototype (blockout and third-person control)

Game branch claude/p1-prototipo (worktree C:\Dev\mundo-vivo-p1), commits
7e112d4..72cd291, pushed. Real-scale grey blockout built by an editor script
(Assets/_MV/Escenas/P1_Blockout.unity): camp, wall with stairs and gate, path,
10 m ravine with bridge and jump gaps, 20/35/50° slopes. Third-person control
in Assets/_MV/Juego/: orbit camera, walk/run/sprint, jump, dodge, three-hit
combo, target lock, two followers with orders, test bandits and dummies. Feel
values in Assets/_MV/Juego/AjustesP1.asset. Added com.unity.ai.navigation
2.0.17. Automatic playtest in a Windows build: 11/11 checks, 0 log errors.
Guide in docs/P1_PROTOTIPO.md. Pending: Eugenio's feel test. No spend.

## 2026-12-13 · [Claude] Accept T-001 (Ascua) after Unity integration

Eugenio approved the sword in Unity: D-014 texture, +Y up, pivot on the grip. Integrated on game branch `claude/m1b-integracion` (5,052 vertices, 5,094 triangles in Unity; provisional URP/Lit material, not cel-shaded). Updated `TAREAS-CODEX.md`: T-001 is now Aceptada, with a note that the first version came from the old trial because of an error in Claude's brief. Pending in the game repo: cel shader, 4K to 2K/1K maps, grip attachment in P1. No spend.

## 2026-12-13 · [Codex] Correct T-001 Marso provenance

Game branch codex/m1b-ascua, db3af13 replaces the trial FBX and four maps
in Assets/unity-ready/ascua/ and documents the sources in LEEME.md.
4b44 contains boots. The b87 sword USDZ matches all five source PNGs.
Workspace assets/unity-ready/ascua/Ascua_D014.blend and compare.png
supersede the trial master. Blender reimport and crown/diamond comparison
passed. Updated TAREAS-CODEX.md. Unity acceptance pending. No new spend.

Use a dated heading with the contributor's mark for each logical change.
Record the affected paths, checks and handoff. Paths are relative to Mr. Mak
Workspace unless a game repository is named.

## 2026-12-13 · [Claude] Leave one image per theme in the workspace

Eugenio asked to keep a single image per theme. The 31 variants in `assets/_duplicados/` (about 61 MB) were moved, not deleted, to `C:\Dev\_papelera\2026-12-13_mundo-vivo\_duplicados\`, preserving category folders; moving that folder back to `assets/` restores them. The 15 selected images in `assets/<category>/` and `assets/sword-study/` are untouched. Updated the note in `ARTE.md`. Nothing in `index.html` or `LORE.md` referenced the variants.

## 2026-12-13 · [Codex] Organize reference image variants

Kept 15 selected images, one per theme; LORE listed several variants for some themes, so retained its first listed image. Moved 31 other images without deletion into `assets/_duplicados/`, preserving their category folders. Updated `ARTE.md`, `LORE.md`, `index.html` and the Mundo Vivo description and update date in `workspace/workspace.json`. `assets/sword-study/` was not touched.
## 2026-12-13 · [Codex] Prepare Ascua M1b and record costs

Prepared the Unity FBX and four source-resolution maps on game branch `codex/m1b-ascua`, under `assets/unity-ready/ascua/`. Editable local master: `assets/unity-ready/ascua/Ascua_Hald_editable.blend` in this workspace; approved historical source unchanged. Blender export and fresh reimport checked; Unity import, shader and acceptance remain pending. Updated `TAREAS-CODEX.md` and `COSTES-3D.md`; Tripo credits and retry count are unverified. No paid generation.
## 2026-12-13 · [Claude] Record decisions D-015 to D-019 and open the game repository

Added D-015 to D-019 to `DECISIONES.md` (tone, 3D budget flow, roles and task
board, prototype P1, provisional technical choices). Created the private game
repository `HerrKlicova/mundo-vivo` with Eugenio; the M1 scaffold is on branch
`claude/m01-montaje` (not yet merged to `main`). The task board stays here
until the repository has its own.

## 2026-12-13 · [Claude] Write the M0 concept document

Added `CONCEPTO.md` (pillars, loops, two scales, simulation levels of detail,
1.0 exclusions, risks) from the decisions of 11-13 Dec. Not registered as a tab
in `workspace/workspace.json` yet. The full market study is still pending.

## 2026-12-13 · [Claude] Add the task board for Codex

Added `TAREAS-CODEX.md` (tasks T-001 to T-003) and `COSTES-3D.md`, and linked
them from `COLLABORATION.md`. T-001 prepares the Ascua export for Unity (M1b)
and T-002 records 3D costs. T-003 is a proposal only. Eugenio approved the
start plan and these two ready tasks on 13 Dec. Paths: `TAREAS-CODEX.md`,
`COSTES-3D.md`, `COLLABORATION.md`, `CHANGELOG.md`. No spend, no generation.

## 2026-12-12 · [Codex] Adopt Eugenio's texture preservation workflow

Updated TECNICA.md and DECISIONES.md with D-014 and Eugenio's prompt.
Verified the 4b44 archive pair with five 4K maps and textured USDZ.
The b87 pair was unavailable. No additional generation was requested.
The prior comparison in ascua.html and assets/sword-study/marso/ is
historical. Both Marso finishes completed at 120 credits total. Verified
packed Blender files and GLB imports. Unity review remains open.

## 2026-12-12 · [Codex] Compare Ascua geometry and document the 3D workflow

On main, Eugenio approved the PNG and chose to keep the Tripo original.
Updated `TECNICA.md` with per-asset budgets, Smart Mesh P2 quad selection,
Unity checks and the Marso texture workflow. Updated the registered
`ascua.html` tab and added `assets/sword-study/tripo/`, `manual/`,
`README.md` and `Ascua-Hald.zip` under the study. Task and export receipts
are stored locally outside Git.

One P2 run and FBX export preceded the independent GPT-6.3 Astra Blender
build from the same PNG. Blender 5.2.1 read both FBXs. Matched cameras and
lighting show 2,502 versus 1,320 triangles. P2 retains 114 boundary edges.
The manual finish and UV checks passed after revising seams and checking
the outline against a hand trace. Verified Marso 1.22.8 commands, ZIP
integrity, local links and image previews with download and close controls
at 390, 768 and 1440 px. No changes to the open scene. Awaiting Eugenio's
geometry choice before Marso. Unity scale, attachment and profiling remain open.

## 2026-12-12 · [Codex] Prepare Ascua de Hald for art approval

Eugenio selected Hald. Added `ascua.html`, `assets/sword-study/ascua.png`
and `assets/sword-study/prompt.txt` to this card and registered the tab in
`workspace/workspace.json` on main. The ElevenLabs connector rejected 2.6
at estimation. One GPT Image 2.5 Sunburst image cost 675 credits.
Checked the full silhouette and amber motif. The original is landscape
with a dark background. Awaiting Eugenio's approval before both 3D passes.

## 2026-12-12 · [Codex] Open the sword comparison study

Codex owns the proposed `assets/sword-study/` folder for the reference,
Tripo export, independent manual Blender master and matched views. Only
this log changed at intake on `main`. Blender 5.2.1 LTS responded with
Marso enabled. Tripo Studio reported no active model tasks. No generation
was submitted and the open scene was left intact.

Pending Eugenio's design choice. The Hald proposal draws on the ember crown
in `assets/lore/heraldica.png`. Review one reference before either 3D pass.
Use that same image for both, then compare silhouette and material detail
at matching scale, cameras and lighting. Review geometry and costs separately.

## 2026-12-12 · [Codex] Connect Blender MCP

Registered the existing Blender MCP server in Codex. A fresh Codex MCP
connection listed 26 tools and read the Blender 5.2.1 scene. The Marso
configuration command returned Marso 1.22.8 with online access, an API key
and storage configured. A separate account verification reported the key
valid. Changed this changelog only in the project workspace.

## 2026-12-12 · [Codex] Document model selection for Codex

Recorded Eugenio's choice of GPT-6.3 Astra for 3D and VFX and suggested Sol,
Terra and Luna for narrower work. Added reasoning, speed, delegation and
provider-budget guidance in `COLLABORATION.md` and recorded this change here.

## 2026-12-12 · [Codex] Adopt Tripo Studio for 3D generation

Recorded Eugenio's choice of Tripo Studio MCP for mesh generation, Blender
for preparation and assembly, and Marso for retexturing and PBR materials.
Updated `VISION.md`, `ARTE.md`, `TECNICA.md`, `DECISIONES.md`,
`ARRANQUE-TECNICO.md` and `index.html` in this card.

Codex authenticated with Tripo Studio over OAuth. A fresh Codex MCP connection
listed 39 tools and successfully ran the read-only model listing.
ElevenLabs returned 12 models on a read-only
query. The Blender add-ons and local server were installed, and Marso's
account check passed. The active Codex thread had no Blender MCP tools
available, so the Blender and Marso tool calls still need a live check.

## 2026-12-12 · [Codex] Establish shared working rules

Added the collaboration guide and this log, linked them from both agent
entry files and registered the tabs on the Mundo Vivo card. Updated the
technical startup draft's commit examples to carry the contributor's mark.
Affected paths include `AGENTS.md`, `CLAUDE.md`, `workspace/workspace.json` and
`COLLABORATION.md`, `CHANGELOG.md` and `ARRANQUE-TECNICO.md` in this card.

The workspace is the preproduction hub. The separate Unity repository is
pending. Claude leads the next milestone and Codex takes assigned 3D work.

## 2026-12-11 · [Claude] Establish the preproduction baseline

Prepared the Mundo Vivo card and the existing vision, lore, mechanics, art
and 46 references, audio, decisions, research, technical startup and proposed
milestones. This entry attributes the initial card and its existing
`assets/` and documents as a group. Decisions recorded as Eugenio's retain
his credit.



## 2026-12-13 · [Codex] Prepare Hald modular references and initial meshes

Added approved T-pose, ten part references, two corrected references, ten raw GLBs, manifests and LEEME.md under assets/personajes/soldado_hald/. Updated TAREAS-CODEX.md and COSTES-3D.md. Blender topology and fit review pending. Web retries are performed by Eugenio. Marso approval pending.

## 2026-12-13 · [Codex] Inspect T-003 raw meshes in Blender

Added Inspection.blend, review.py, inspect_views.py, review.png, front.png,
face.png, hands.png and measurements in assets/personajes/soldado_hald/LEEME.md.
The tabard front needs review before texturing. No new spend.

## 2026-12-13 · [Codex] Test Hald costume fit
Added fit.py, Hald_Fit.blend, fit.png and bend.png and updated LEEME.md
in assets/personajes/soldado_hald/. Adjusted waist clearance and panel
orientation. Shape key study only. Lantern attachment needs web cleanup.

## 2026-12-13 · [Codex] Rebuild the Hald lantern interior

In assets/personajes/soldado_hald/ added SK_Hald_Farol_Eugenio and
SK_Hald_Farol_Multiview GLBs, editable Blender sources, scripts, previews
and LEEME.md notes. Only the exterior went through Marso. Added nine
SK_Hald_*_color.glb Tripo exports and updated tripo-color-tasks.json,
TAREAS-CODEX.md and COSTES-3D.md. Rebuilt wiki/.

## 2026-12-13 · [Codex] Preview the textured Hald soldier

Added assets/personajes/soldado_hald/assemble_color.py, Hald_Tripo.blend
and tripo-color.png. Nine Tripo parts with the base hidden and the rebuilt
lantern positioned at the belt. Static fit preview only. No new spend.

## 2026-12-13 · [Codex] Refit the Hald costume

Added Hald_v2.blend, refit.py, Hald_v2.png and fit_{side,rear,boot,armor}.png
in assets/personajes/soldado_hald/. Narrowed the tabard, tucked the trousers
into the belt and boots and mounted the lantern at 144% with a pivot.
Static pose only. No provider charges.

## 2026-12-13 · [Codex] Fit boots and restore the Hald body

Added Hald_v3.blend, refit_v3.py, Hald_v3.png, base_check.png and v3_*.png
in assets/personajes/soldado_hald/. Enabled the base with a reversible
Hald under armour shape key. Narrowed boots and parented the lantern frame
directly to the right side of the belt. Static checks only.

## 2026-12-13 · [Codex] Restore calf volume and align the visor

Added Hald_v4.blend, refit_v4.py, Hald_v4.png, leg_*.png, eyes.png and
helmet_side.png under assets/personajes/soldado_hald/. Reprofiled the
boot shaft, ankle, heel and trousers using body cross sections. Disable
Hide covered skin and reset Hald under armour for the original body.
Aligned eyes to the visor and added portrait fill for inspection.
Eye textures remain soft. Static pose only.

## 2026-12-13 · [Codex] Bind the Hald soldier and test secondary motion

Added Hald_Rig.blend, rig_hald.py, export_rig.py, QA renders, diagnostic
reports, CheckHald.cs.txt and Hald_Physics.unitypackage in
assets/personajes/soldado_hald/. Added the bind FBX, maps, secondary
motion component and LEEME.md in assets/unity-ready/soldado_hald/.
Updated TAREAS-CODEX.md and rebuilt wiki/. Unity test project only.
No paid jobs. Gameplay and final motion acceptance remain pending.

## 2026-12-13 · [Codex] Publish the Hald rig preview and adopt RGBMoCap

Updated index.html, ../workspace.json, wiki/_src/content_world.py and
content_prod.py. Added preview_rig.py and Hald_Rig_QA.glb under
assets/personajes/soldado_hald/. Updated COLLABORATION.md, TAREAS-CODEX.md
and FLUJO-3D-PERSONAJES.md. All authored character motion now starts from
video. The preview is a joint test. The gait capture is pending.

## 2026-12-13 · [Codex] Sync the Hald Unity handoff with the game repository

Published and verified [codex/v1-hald-rig · 5c5d4e0](https://github.com/HerrKlicova/mundo-vivo/commit/5c5d4e069cc8e108da902817c1f9a28affbf4270).
The branch contains Assets/unity-ready/soldado_hald/ and the shared closing
rule in docs/equipo/COLLABORATION.md. Thirteen LFS objects. No merge to main.
Checked the workspace report, wiki and 3D viewer at 390, 768 and 1280 px.
The viewer loaded the 16-mesh GLB and detected the single QA animation.

## 2026-12-13 · [Codex] Verify RGBMoCap detection on the walking references

Updated assets/unity-ready/soldado_hald/LEEME.md and wiki/. Repository
[codex/v1-hald-rig · 3bb5aea](https://github.com/HerrKlicova/mundo-vivo/commit/3bb5aea31ebd2d5a5e2586639e165ba8b6341394).
Local application D:/RGBMoCap/RGBMoCap.exe. Capture projects under
D:/MundoVivo/Mocap/WalkTest/. Resume track_perfil after SMPL-X import.
The shortened front clip failed even with padding. The full front clip
gave a partial track. No paid generations or production clips.

## 2026-12-13 · [Codex] Validate body models and reconstruct the side-view walk

Updated assets/unity-ready/soldado_hald/LEEME.md and wiki/. Verified
[codex/v1-hald-rig · 425d2ac](https://github.com/HerrKlicova/mundo-vivo/commit/425d2acc618926776739da8b6fe998b41410b63f).
D:/MundoVivo/Mocap/WalkTest/Walk_GVHMR.fbx is a local mage capture for QA.
No new generation spend. FlowHMR needs SAM 3D Body for the static test.

Viewer issue reported by Eugenio. Switching to SK Hald Cuerpo raw and other
models may show a load error over the prior model. Reproduction pending.

## 2026-12-13 · [Codex] Reconstruct Hald walk and fix offline Meshopt loading

Updated index.html, TAREAS-CODEX.md, assets/unity-ready/soldado_hald/LEEME.md,
wiki/_src/visor.js, content_prod.py, content_world.py and wiki/_src/vendor/
(Meshopt decoder and MIT notice). Added Hald_Walk_QA sources and previews,
A_Humano_Andar_GVHMR_QA.fbx, scripts, Unity samples and review frames under
assets/personajes/soldado_hald/. All 25 entries loaded in the local viewer.
Three Unity cycles verified. The gait is a reconstructed prototype with
cloth clearance and P1 checks pending. No new spend. Kept QA media local.
[Game handoff 3f87cb8](https://github.com/HerrKlicova/mundo-vivo/commit/3f87cb81a6cfc1d4e54a0b4418098bb77c491dfd).

## 2026-12-13 · [Codex] Prepare the manual Hald walk video test

Added reference_walk.py, Hald_H3_walk.png, Hald_H3_thumb.png and
Hald_H3_prompt.txt in assets/personajes/soldado_hald/. Updated index.html,
assets/unity-ready/soldado_hald/LEEME.md and wiki/. No credits spent.
[Game notes ccd3262](https://github.com/HerrKlicova/mundo-vivo/commit/ccd326286b08cc04b0cf60598a0a70814875683a).
