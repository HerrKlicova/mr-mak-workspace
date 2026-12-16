# Hald base soldier · T-003

Eugenio approved Tpose_approved.png on 13 December 2026.
The ten raw GLBs are initial untextured Smart Mesh P2 results.
Do not treat them as ready to rig or import into the game.
Geometry, topology, hands, scale, attachment and intersections need a Blender
review with Astra before UV generation and texturing.

The compact Bufanda_v2.png and Piernas_v2.png replace the first extractions.
The scarf still has a dark presentation background and needs scrutiny.
Cuerpo.png includes a head for the reusable body, with modest fitted underwear.
The helmet remains a separate modular part. Torso and Brazos overlap at the
shoulder and may require revised separation after the first mesh review.

Requested quad targets are provisional.

| Part | Target |
| --- | --- |
| Cuerpo | 6000 |
| Cabeza | 1800 |
| Torso | 3000 |
| Brazos | 3500 |
| Cinturon | 1600 |
| Tabardo | 1200 |
| Botas | 1800 |
| Bufanda | 900 |
| Piernas | 2400 |
| Farol | 1000 |

Model and export identifiers are in tripo-tasks.json.
Image generation identifiers and prompts are in reference-manifest.json
and the ElevenLabs art flow A9MFToGD4h1B4REv8bHL.
All Tripo models belong to the connected personal Studio account.
Eugenio can review and edit them on the web. Any free web retry is performed
there by Eugenio. MCP retries consume credits and are not assumed free.
Continue from the chosen edited model's ID.

ElevenLabs has charged 5,629 credits including the approved T-pose,
ten part extractions and two corrections. Tripo modeling is estimated at
1,000 credits for ten initial P2 tasks, with actual account charges unverified.
Marso has not run. Its ten-part estimate is 600 credits, subject to Eugenio's
approval after geometry review.

## Blender geometry inspection
Inspection.blend displays each part at an independent scale for review.
See face.png for the front view, front.png for the opposite angle, review.png
for the side and hands.png for a top detail. The lantern stays at its original
angle. All ten GLBs lack UVs at this stage. Triangle counts follow gallery order.

| Part | Triangles | Boundary edges after 1 micrometre weld in normalized space |
| --- | ---: | ---: |
| Boots | 3555 | 405 |
| Arms | 7097 | 670 |
| Scarf | 1697 | 105 |
| Helmet | 3469 | 261 |
| Belt | 3166 | 245 |
| Body | 12187 | 225 |
| Lantern | 2238 | 32 |
| Legs | 4911 | 193 |
| Tabard | 1693 | 930 |
| Torso | 5460 | 928 |

Check the tabard first. Its center panel presents the inner surface from
the front and may disappear under backface culling. Confirm orientation
and request a continuous front panel with the belt edge above the knees.
Current Tripo model LOCAL-ID.
One inspected hand has five distinct fingers on both base and glove.
The body has separate shells. Check continuity across deformation zones
before binding. Assembly and motion tests remain pending.

## Fit study
Open Hald_Fit.blend at frames 1 and 20. Run fit.py from Inspection.blend
in background mode to reproduce the study. The 1.80 m base is hidden under
the costume. Flat colors and temporary shape keys test the silhouette.
The long tabard panel faces forward after rotation. Recheck belt and knee
clearance during skinning. The lantern still has an unwanted horizontal
bar across its top. Web edit target LOCAL-ID
is the task ID. Model LOCAL-ID is the belt.
 
## T-003 lantern replacement, 2026-12-13

Eugenio supplied the multiview Tripo finish in antique lantern 3d model.glb.
The old raw lantern in Hald_Fit.blend is superseded. Frame.blend retains the
original exterior after removing 70 faces from the simulated glazing and core.
Guide.blend transfers its diffuse color to a single 4096 x 4096 UV atlas.
SK_Hald_Farol_Multiview.glb is the comparison version with that color guide.

The lantern is 0.258 m high with the origin at the bottom, Z up in Blender,
Y up in GLB. The socket, beeswax candle, wick, emissive flame and transparent
glass are separate procedural meshes. Only the frame goes through Marso.
The studio lights and warm point light are for Blender previews. In Unity
check transparency sorting and emissive bloom with the project shader.
The belt attachment and DYN_ rig remain pending.
 
Final SK_Hald_Farol_Eugenio.blend and .glb use Frame_result.blend from Marso
batch 21ae090ac64247dd, Edit Texture followed by Generate PBR. The bronze is
darker and several rivets are less distinct. Reimport verified 3,454 triangles
(frame 1,934, socket 444, wax 764, wick 28, flame 188, glass 96). GLB contains
albedo, normals, metallic/roughness and specular textures. See the matching
PNG detail and _back.png full view. Run lantern_final.py on Frame_result.blend
to recreate the assembly.
