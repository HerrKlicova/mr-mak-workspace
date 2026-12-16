# Flujo 3D de personajes (norma para Codex)

[Codex] 14 Dec · D-072–074 · Matched the male collar to the torso and restored brown hair on the female ponytail and strands. Head albedos only. Meshes, UVs, rig, animation keys and Unity texture GUIDs are unchanged. Both bodies passed BuildWork.Build. Check lighting in M6b before acceptance. Use the Animaciones section for all Human[ao]_Trabajo_ previews.

[Codex] 14 Dec · M6 [work capture and checks](assets/personajes/humano_base/trabajos/Review.md). Use work prefabs for the object-specific grip driver, elbow supports and paired tool alignment. Check placement and contacts against the M6b station transforms before game acceptance.

**Autor:** [Claude] · **Origen:** pruebas de Eugenio en el Agentic Canvas de Tripo, 13-dic-2026 · **Estado:** norma vigente, ajustable por Eugenio.

Es el camino que debe seguir Codex para cualquier **personaje** (soldado, héroe, criatura, PNJ) que pase por Tripo. Los objetos sueltos (armas, props) siguen el flujo de [TECNICA.md](TECNICA.md) y D-014; este flujo lo amplía para personajes y no lo sustituye. Todo cambio de gasto o de herramienta lo autoriza Eugenio ([COLLABORATION.md](COLLABORATION.md)).

## P2 · D-154 · 15 Dec 2026 [Codex]

Eugenio requires four separate images for each P2 input. Prepare the front, back, left and right views in the same pose and framing. Define the back explicitly before the profiles. Verify asymmetric items, seam continuity and scale before handoff. For modular generation apply this to each part after step 3. The full figure is the design reference. T-010 update by Eugenio on 15 Dec. Codex generates the 12 P2 modules with 4K color, then manually refines materials in Blender. Marso is paused. D-154 excludes the Aunari vial from P2. Build its glass, metal and moving contents directly in Blender.

## Los 10 pasos

| # | Paso | Qué se hace | Quién / herramienta | Se entrega |
|---|---|---|---|---|
| 1 | **Imagen del personaje** | Una imagen de referencia aprobada (concept del estilo 5). | Flujo de ElevenLabs; la aprueba Eugenio | PNG aprobado |
| 2 | **T-pose** | Pasar ese personaje a T-pose, de cuerpo entero, fondo neutro. | Edición de imagen (ElevenLabs o Tripo) | PNG en T-pose |
| 3 | **Dividir en partes** | Separar el personaje en partes con sentido, **siempre manteniendo la coherencia del conjunto**: cabeza y pelo, cuerpo base, ropa, armaduras, cinturón y bolsas, tabardo o capa, pantalones, botas, guantes, arma. Una imagen por parte. | Extracción de elementos (imagen) | Una imagen por parte, con nombre |
| 4 | **Modelar cada parte con Tripo P2** | Una malla por parte con Smart Mesh P2. Más o menos quads según la complejidad de la pieza (una cabeza o una armadura pide más que un cinturón liso). | Tripo Studio vía MCP | Malla por parte + recibo del trabajo |
| 5 | **Smart UV** | UVs limpias en cada parte. | Tripo / Blender | Parte con UV revisada |
| 6 | **Textura por parte, sin PBR** | `texture=true`, `pbr=false` (D-014). Conservar el original sin tocar. | Tripo Studio | Parte con color |
| 7 | **Marso + Blender** | D-014 · [Eugenio] confirmed on 14 Dec. For Hald and key characters, prefer Edit Texture (Multiview), Generate PBR, manual refinement and 2K maps for MV/Toon. Reserve New Texture for experiments or designs with creative latitude. | Codex (Blender MCP + Marso) | Editable 4K master and 2K game maps |
| 8 | **Ensamblaje** | Juntar todas las partes en un solo personaje en Blender. | Codex con **GPT-6.3 Astra** (Blender) | Personaje ensamblado en T-pose |
| 9 | **Rig** | Esqueleto compatible con Unity Humanoid, pesos por parte, huesos extra para capas y colgantes (ver «Estándares para Unity»). | Codex con **GPT-6.3 Astra** (Blender) | Personaje con rig |
| 10 | **Animación** | Reposo, andar, correr, golpe. Todo el movimiento corporal desde vídeo con captura de movimiento; **capas y colgantes con física**, no a mano (ver «Animación»). | Codex con **GPT-6.3 Astra** (Blender) | Animaciones exportadas + comprobación en Unity |

## Reglas del flujo

1. **Mantener el sentido.** Al dividir (paso 3) cada parte debe seguir siendo reconocible y encajar con las demás. Si una parte no tiene sentido por sí sola, no se separa.
2. **Presupuesto por parte.** Codex propone los quads de cada parte (ver [TECNICA.md](TECNICA.md), «Mesh decisions») y los anota en la entrega. No hay tabla fija hasta medir en Unity.
3. **Orden de reintentos** (D-016): reintentar en Tripo (gratis con Max) → editar la parte en Tripo → solo después Blender.
4. **Capas y dinámicos desde el principio.** Si el personaje lleva capa, tabardo, bufanda o colgantes (farol, bolsas), hay que separarlos en el paso 3 y darles huesos propios en el 9, para que en Unity se muevan con física.
5. **Costes.** Registrar el coste real de cada personaje y de cada parte en [COSTES-3D.md](COSTES-3D.md). Sin gasto de pago que la tarea no mencione.
6. **Huella.** Cada cambio con su entrada en [CHANGELOG.md](CHANGELOG.md) marcada `[Codex]` y cada commit con `[Codex] Mxx (3D): …`.

## Lo que el MCP de Tripo no da

El MCP de Tripo **no tiene acceso al Agentic Canvas**: los nodos de extracción de elementos, multivista, vídeo y ensamblaje del lienzo no se pueden lanzar desde Codex. Las pruebas de Eugenio fueron en el lienzo para ver qué cabe en el flujo. Para Codex, los pasos 1-3 se hacen con edición de imagen en el flujo de ElevenLabs, y los pasos 4-6 con las herramientas de Tripo que sí expone el MCP. Antes de empezar una tarea, Codex comprueba qué operaciones ofrece el MCP en ese momento (ver «3D delivery» en [COLLABORATION.md](COLLABORATION.md)). Si un paso solo se puede hacer en el lienzo, lo dice y Eugenio lo hace allí y entrega el resultado.

## Modelo de Codex en el flujo 3D (Eugenio, 13-dic-2026, D-023)

Eugenio tiene ChatGPT Pro, así que Codex usa **GPT-6.3 Astra con esfuerzo medio en todo el flujo 3D** (D-023), no solo en el rig y la animación:

| Pasos | Trabajo | Modelo |
|---|---|---|
| 1-10 | Imágenes, T-pose, partes, Tripo, Smart UV, textura, Marso, Blender, ensamblaje, rig, animación, exportar e importar | **GPT-6.3 Astra** a Medium |

Más esfuerzo solo si Eugenio lo pide. Fuera del flujo 3D sigue valiendo la tabla de modelos de [COLLABORATION.md](COLLABORATION.md).

## Animación (paso 10)

El vídeo no es la animación: es la fuente de una captura de movimiento.

1. All character motion, including idle, walk, run, turns, gestures and attacks, starts from custom video. MiniMax H3 is the preferred source.
2. Reconstruct in RGBMoCap, export skeletal FBX, retarget to Humano, clean feet, hands, loop and root motion in Blender, then test in Unity. Use the existing walking clips for pipeline tests only.
3. **Capas, telas y colgantes** (capa, tabardo, bufanda, farol, bolsas) **no se animan a mano**: se simulan en Unity con física (tela, o huesos dinámicos tipo muelle en los huesos `DYN_`). Codex deja los huesos y los pesos; Claude monta la física al integrar.
4. Multivista y vídeos de andar sirven además como referencia visual para el rig.

**[Codex] 14 Dec · Hald M4** — [Capture kit](assets/personajes/soldado_hald/M4Captura/Captura.md). For D-018 capture a connected three-hit phrase. Check the two interrupted recoveries separately using P1 phases. For T-007 keep the wounded fall, ground hold and rise in one take. Inspect real equipment and sole contact in multiple moving views before handoff. No new paid job without separate approval (D-016). [Seven-take delivery and Unity checks](assets/personajes/soldado_hald/M4Captura/Review.md).

### Herramientas de vídeo a movimiento

- **D-024**. FlowHMR es el modelo principal de captura de movimiento en RGBMoCap para Mundo Vivo. GVHMR queda como alternativa si una toma da problemas. Revisar en vídeo el ángulo de la puntera y el apoyo de la suela además del desplazamiento del tobillo.
- **[RGBMoCap](https://github.com/toyxyz/toyxyz_RGBMocap)** (elección de Eugenio, 13-dic): app de Windows, local y gratuita, con código MIT. Pide una NVIDIA y unos 78 GB de disco; exporta FBX o BVH (con poses A y T), corrige el contacto de pies y manos, sigue a varias personas y reasigna a Mixamo, VRM y PMX (Unity Humanoid no se menciona: hay que pasar por FBX y comprobarlo). **Licencias pendientes de revisión para distribución**: los modelos de pose que trae por defecto (ExMR, GVHMR, MAMMA, PromptHMR) y los cuerpos SMPL-X/SMPL-H son **de uso no comercial**. Antes de meter una animación hecha con ella en el juego hay que revisar la licencia **modelo por modelo** (FlowHMR tiene código Apache-2.0, pero sus datos de cuerpo siguen con restricciones) o rehacerla con una herramienta de uso comercial.
- [Eugenio] 13-dic-2026 · RGBMoCap is the selected local capture tool. Keep source video, model versions, usage terms and output FBX together in the production record. Review model rights before distribution.

## Estándares para Unity (Humanoid y kits modulares)

Pensados para que todos los personajes compartan esqueleto y se puedan vestir con piezas de cada cultura.

- **Escala y ejes:** 1 unidad = 1 m. Altura del cuerpo base 1,80 m (sin casco). Pivote del personaje en el suelo, entre los pies. Mirando a −Y en Blender, que llega a Unity como +Z; exportar FBX con «Apply Transform» y escala 1, y comprobar que en Unity la raíz queda con rotación 0 y escala 1.
- **Pose de rig:** T-pose, brazos rectos a los lados, palmas hacia abajo.
- **Esqueleto común:** uno para todos los humanos, con los huesos que pide Unity Humanoid (cadera, columna, pecho, cuello, cabeza, hombros, brazos, antebrazos, manos, muslos, piernas, pies y dedos de los pies; dedos de la mano recomendados). Nombres en inglés y con lado, al estilo `Hips`, `Spine`, `Chest`, `UpperArm_L`, `Hand_R`, iguales en todos los personajes.
- **Huesos extra:** los de capas y colgantes empiezan por `DYN_` (`DYN_Tabardo_01`…) y no entran en el mapa de Humanoid. Anclaje de arma: `Socket_Arma_R`, hijo de la mano derecha, en el centro del puño cerrado. Las armas (como la Ascua de Hald) tienen el pivote en la empuñadura, así que encajan sin desfase grande.
- **Kit modular:** una malla por hueco, todas pesadas al mismo esqueleto: `SK_<Cultura>_<Hueco>_<Variante>`, con huecos `Cuerpo`, `Cabeza`, `Pelo`, `Torso`, `Brazos`, `Manos`, `Piernas`, `Pies`, `Capa`, `Accesorio`. Ejemplo: `SK_Hald_Torso_Peto01`. Las partes del paso 3 deben coincidir con estos huecos siempre que tenga sentido.
- **Materiales y texturas:** uno por hueco como máximo; mapas `T_<Personaje>_<Hueco>_Albedo/Normal/Metallic/Roughness`. Unity los pasa al sombreado cel MV/Toon (los nombres de mapa son los de URP/Lit).
- **Animaciones:** un FBX por clip, `A_<Esqueleto>_<Accion>` (p. ej. `A_Humano_Golpe01`), a 30 fps, con el mismo esqueleto. Indicar si el clip lleva movimiento de raíz.
- **Presupuesto:** cifra provisional por personaje completo, a medir en Unity con una multitud de prueba (ver «Mesh decisions» en [TECNICA.md](TECNICA.md)).

## Ejemplo de las pruebas de Eugenio

Partiendo de `heroes_y_companeros.png` (cuatro héroes: guerrero acorazado con espada, hechicera encapuchada con bastón, exploradora con ballesta, sanadora viajera con mochila), el **guerrero** recorrió el flujo hasta el ensamblaje, el rig y una animación. Sus partes: cabeza y cabello, cuerpo base, cota de malla y jubón negro, armadura de hombros y brazos, tabardo rojo desgarrado, cinturón con bolsas y correas, pantalones negros, armadura de piernas y botas, espada. La **hechicera** llegó a la multivista, a los vídeos de andar y a sus partes (cabeza, capa con capucha, brazos con guantes, cinturones, falda larga, botas). Las capturas del lienzo están en la [wiki](wiki/flujo-3d.html).

## Dónde se hace la lluvia de ideas visual

Todo el brainstorming de imágenes, los audios ligados a cada idea y los vídeos de referencia (también con MiniMax H3) se hace en **flujos de ElevenLabs**. El flujo de arte actual es [A9MFToGD4h1B4REv8bHL](https://elevenlabs.io/app/flows/A9MFToGD4h1B4REv8bHL). Una idea, un grupo de nodos: imagen → audio → vídeo conectados.
