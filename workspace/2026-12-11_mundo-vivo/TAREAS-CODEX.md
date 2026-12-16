# Tareas para Codex

Tablero de encargos de Claude a Codex. Lo lee Codex cuando Eugenio dice «revisa tus tareas».

## Reglas
1. **Escribe Claude** (marca `[Claude]`); **Codex solo cambia el estado y la entrega** de su tarea (marca `[Codex]`).
2. Codex actúa **solo sobre tareas en estado `Lista`**. Claude pone `Lista` únicamente cuando Eugenio ha dado su OK en la conversación. `Propuesta` = no empezar.
3. **Gasto**: ninguna generación de pago (Tripo, Marso, ElevenLabs) sin que la tarea lo diga. Si hace falta más, parar y preguntar a Eugenio. Orden para modelos que no salen bien: reintentar en Tripo (gratis con Max), editar la parte en Tripo, y solo después Blender.
4. **Entrega**: referencia, `.blend` editable, export, recuento de triángulos, escala/ejes/pivote, materiales, comprobaciones hechas y pendientes (ver `COLLABORATION.md`, «3D delivery»). Registrar coste real de cada modelo en `COSTES-3D.md`.
5. **Huella**: cada cambio, con su entrada en `CHANGELOG.md` y marca `[Codex]` en el título; cada commit con `[Codex] Mxx (3D): …`.
6. Estados: `Propuesta` → `Lista` → `En curso` → `Entregada` → `Aceptada` (la acepta Eugenio o Claude tras integrar).
7. Un escritor por ruta. Las rutas de cada tarea están en su ficha.

## [Claude] Orden de trabajo del 15-dic (todas `Lista`)

OK de Eugenio en el hilo del proyecto, 15-dic-2026 («Vale fusiona. Y prepárale las tareas de códex»). Por este orden:

1. **T-011 · correcciones**, si las hay. Las anoto en su ficha al acabar la revisión e integración del PR 84. Si aparecen, van antes que todo lo demás. Si la ficha no tiene ninguna, sáltalo.
2. **T-008 tirador**, **T-009 formación** y **T-010 variante del sur**, por ese orden (fichas en M4). En T-010, propón dos o tres culturas del sur y espera a que Eugenio elija antes de generar nada.
3. **T-018 · foco y runas como objetos de M8.**
4. **T-019 · VFX de las formas de receta y del aviso de Retardo.**
5. **T-020 · vuelo de la Aguja de sal y de los demás proyectiles.**
6. **T-021 · carro de mercader y barco mercante para el mapa.**

**[Codex] Resuelto por Eugenio el 15-dic, D-149 · 1C y 2B. Preguntas originales:** (a) el abanico (6 m) y el pulso (3 m) no llegan desde la fila de atrás de un grupo y la IA no los usa en batalla: ¿se quedan para el duelo o llevan otro alcance en batalla? (b) la IA pone el sello a los pies del grupo enemigo, salta en el acto y lo prefiere casi siempre: ¿vale, o no se puede sellar encima de quien ya está allí? T-019 hace los efectos sin depender de la respuesta; si cambia el alcance, solo cambia el tamaño.

**Prompt para Codex (pegar tal cual):**

> Revisa tus tareas en `TAREAS-CODEX.md` del workspace de Mundo Vivo. Haz las que están en `Lista` siguiendo el «Orden de trabajo del 15-dic»: primero las correcciones de T-011 si su ficha tiene alguna, luego T-008, T-009 y T-010 (en T-010 propón las culturas y espera a que Eugenio elija), y después T-018, T-019, T-020 y T-021. Cada tarea va en su rama `codex/t0xx-…` desde `main` y en su PR, con una entrada `[Codex]` en `CHANGELOG.md`, el estado y la entrega en su ficha y el coste en `COSTES-3D.md`. Respeta D-096 y D-098 en toda animación del cuerpo base. Para los efectos, una imagen de referencia por efecto antes de implementarlo, y nada de círculos artificiales. No gastes en servicios de pago (Tripo fuera de Max, Marso, ElevenLabs, vídeo) sin el OK de Eugenio. Las dos preguntas de diseño de magia las responde Eugenio: no las decidas. Claude integra y acepta cada entrega.

## T-015 · Diseño de la magia de Mundo Vivo
- **Estado:** Entregada [Codex] · 14-dic · D-097. V3 con las cinco fases de diseño y diez decisiones. Pendientes ajuste, integración y pruebas en Unity.
- **Dueño:** Codex · [Plan](magia/PLAN.md) · [Magia de Vareth](magia/index.html) · [Mac / PC ZIP](https://github.com/HerrKlicova/mundo-vivo/raw/dc60877d503a1dd024e7cd588352309846dc686b/docs/diseno/T015/Magia-de-Vareth.zip)
- **VFX [Codex]** · Estudio independiente entregado en codex/t015-vfx, daf207b. Tres secuencias y capturas de impactos en Unity. Sin integración aprobada.
- **Objetivo:** Lore, sistemas, hechizos, generación procedural y presentación con arte. Imágenes ilimitadas. 3D de pago, vídeo y audio requieren OK.
- **Entrega:** [Plan de diseño](wiki/magia/PLAN.md) · [Página interactiva](wiki/magia/index.html) · [Flujo](https://elevenlabs.io/app/flows/E2MicCLxu77t6bSqREFF) · [Rama codex/t015-magia](https://github.com/HerrKlicova/mundo-vivo/tree/dc60877d503a1dd024e7cd588352309846dc686b/docs/diseno/T015). [Instrucciones para Claude](https://github.com/HerrKlicova/mundo-vivo/blob/dc60877d503a1dd024e7cd588352309846dc686b/docs/diseno/T015/IMPLEMENTACION.md). 12 imágenes por 5.193,35 créditos de ElevenLabs y una ilustración previa importada. Claude implementará solo lo aprobado por Eugenio.

- **[Claude] 2026-12-15 · Pedidos tras integrar T-008 y T-009 en batalla (D-156), opcionales:**
  1. **Arco y ballesta para la multitud.** Los soldados de la IA tiran con las manos vacías, porque los de `HaldGestures` (unos 50 cilindros) son demasiado pesados para cientos de soldados. Hace falta una malla ligera que vaya en la mano o se hornee con la multitud (`SK_Hald_Multitud_LOD1`). Puede ir con T-010 o con las armas sueltas.
  2. **Un ciclo de arco más corto.** La cadencia del motor es de 1,4 s y ArcoTensar dura 2,13 s, así que la vista lo acelera hasta ×1,6 y empieza adelantado. Un tensado de 1 a 1,2 s se vería más natural.
- **[Claude] 2026-12-15 · Pedidos de la integración de Slice D (ahora T-018, T-019 y T-020, `Lista` el 15-dic; los puntos 4 y 5 quedan opcionales).** La magia ya lanza recetas del taller en combate y se guarda con la partida (D-145..D-147, [PR 85](https://github.com/HerrKlicova/mundo-vivo/pull/85)). Para Codex, cuando toque:
  1. **Foco y runas como objetos de M8**: qué son, cuánto pesan y dónde se llevan (la ranura `foco` de `Datos/equipo/ranuras.csv` está reservada y sin filas). Sin esto nadie lleva runas en el juego y las recetas con runa solo salen en pruebas.
  2. **VFX de las formas de receta** (abanico, pulso, sello) y del **aviso de Retardo**; ahora usan el estallido de su base y marcas provisionales. Y una pregunta de diseño: en la batalla el abanico (6 m) y el pulso (3 m) no llegan desde la fila de atrás de un grupo y la IA no los usa; ¿se quedan para el duelo o llevan otro alcance en batalla? Otra: la IA pone el sello a los pies del grupo enemigo y salta en el acto (sin vuelo ni fallo) y lo prefiere casi siempre; ¿vale, o un sello no se puede poner encima de quien ya está allí?
  3. **Vuelo de la Aguja de sal** y de los demás proyectiles con el lenguaje de VII.1 (solo la Bola de fuego tiene el suyo, la Ascua 3).
  4. **Compañía alzada**: ahora se alza con el Coro de Luto (`lutoAlAlzar`); un efecto propio si Codex lo quiere distinto.
  5. **Anillo de aire de Marea**: apagado por la regla de no poner círculos artificiales (`anilloAireMarea`). Si debe volver, en otra forma que no sea un círculo blanco.

- **[Claude] 2026-12-15 · Carro y barco mercante para el mapa (M9-E2b, D-148; ahora T-021, `Lista` el 15-dic).** El mapa ya enseña las caravanas y los barcos que mandan los mercados (envíos reales del núcleo). Ahora son dos cajas provisionales (`Mundo/ConvoyesMapa.cs`: carro con carga, casco con vela, oscuros si son contrabando). Para E5, cuando toque: un **carro de mercader** y un **barco mercante** de pocos polígonos que se lean desde la cámara del mapa (de 12 a 60 unidades de altura, unos 0,4 unidades de largo), con el material MV/Toon de las marcas y una variante de contrabando.

## [Claude] Orden de trabajo para el 14-dic

Eugenio pide dejar claro el plan de la mañana. El de Claude está en `docs/SIGUIENTE_PASO.md` del repo (`main` fdf2c82). Para Codex, por este orden:

1. ~~**T-006 golpes y defensa** y **T-007 caer**~~: **aceptadas** [Claude] 2026-12-14, integradas en `main` con el PR 51. Las notas están en sus fichas.
2. **T-012 cuerpo base humano** (razas): `Lista` y **es lo siguiente**, antes que T-008, T-009 y T-010.
3. **Look de `MV/MultitudHorneada`**, igualado al de los Hald cercanos (MV/Toon y contornos), sin tocar las propiedades `_Anim*` ni `_ColorBando`. Ahora el borde entre cerca y lejos se ve a simple vista: detalle en la nota de T-004. Al revisarlo, mira las caídas de cerca: con la cámara del banco no se distinguen.
4. **Hombreras nuevas** del Hald.
5. **MV/Toon en `M_Hald_Multitud`** (pendiente de T-004).
6. Después, **T-008 tirador**, **T-009 formación** y **T-010 variante del sur**.
7. **T-011 piezas y muñones** (M5f): **Aceptada** [Claude] 15-dic (D-152).

**M6, fundar asentamiento** (Eugenio, 14-dic: «adelante con todo»). Después de los arreglos de Hald que tienes en marcha:
- **T-014 trabajos del cuerpo base**: Entregada [Codex] · PR 60, fusionado en main (98d88e7) a petición de Eugenio [Claude, 14 dic]. **Conectada** [Claude, 14 dic] al Animator de los colonos (D-098, [PR 73](https://github.com/HerrKlicova/mundo-vivo/pull/73), merged as 295ef63): los varones hacen sus trabajos en M6b. Pendiente: T-016 (talar y martillear) y revisar las licencias de los cuerpos de captura antes de distribuir.
- **T-013 kit de arquitectura de Hald**: Prototipo [Codex] · PR 60, fusionado en main (98d88e7) [Claude, 14 dic] · Arte final pendiente (D-075). Referencias por pieza en `assets/estructuras/LEEME.md`.
- **T-011**: Aceptada [Claude] 15-dic, en main con PR 88 (D-152).

El Hald del PR 30 ya está en `main` (d934efa). Claude lo probará en la escena completa de P1 y en la escaramuza (pendientes, combate, coste del apoyo de botas) y apuntará aquí lo que sea de animación.
8. **Personajes**: toda tarea de personaje sigue el [flujo 3D de personajes](FLUJO-3D-PERSONAJES.md) (imagen → T-pose → partes → Tripo P2 por parte → Smart UV → textura sin PBR → Marso y Blender → ensamblaje → rig → animación, con capas y colgantes en huesos `DYN_` para moverlos con física en Unity) y sus «Estándares para Unity». **Modelo:** GPT-6.3 Astra con esfuerzo medio en todo el flujo 3D, de la imagen a la animación (D-023). El MCP de Tripo no da acceso al Agentic Canvas: si un paso solo se puede hacer allí, Codex lo dice y lo hace Eugenio. El brainstorming visual (imágenes, audios y vídeos de referencia con MiniMax H3) vive en flujos de ElevenLabs, no aquí.
9. **Wiki**: al entregar, apunta el hito en `CHANGELOG.md`, el estado y el gasto en este tablero y en `COSTES-3D.md`, deja los `.glb` en `assets/` y ejecuta `python wiki/_src/build.py` para refrescar la wiki (incluido el Visor 3D). No edites `wiki/_src/` (es de Claude); si una página a mano se queda corta, dilo en el changelog.

## T-001 · Paquete de Unity de «Ascua de Hald» (hito M1b)
- **Estado:** Aceptada (13-dic) · D-014 b87, db3af13. Integrada en Unity por [Claude] en `claude/m1b-integracion`; Eugenio la aprobó en Unity.
- **Nota:** Corregido: la primera versión salió de la prueba antigua por un error de Claude en el encargo; la buena es el par Marso b87ff59a (D-014).
- **Dueño:** Codex · **Integra:** Claude
- **Objetivo:** dejar la espada lista para importarla en Unity 6.7 LTS (URP) sin retoques.
- **Partir de:** el acabado aprobado en `assets/sword-study/marso/Tripo/` (D-014). No generar nada nuevo.
- **Entregar en:** `assets/unity-ready/ascua/` con FBX (preferido; Unity no importa GLB sin paquete extra), mapas albedo / metallic / roughness / normal por separado, `materials.json` y `LEEME.md`.
- **Requisitos:** 1 unidad = 1 metro, longitud de espada realista para un personaje humano (indicar la medida elegida), pivote en la empuñadura, ejes que se importen sin rotar en Unity, un solo mesh o partes claramente nombradas, nombres `SM_Ascua_*`, `T_Ascua_*`.
- **Anotar:** triángulos, vértices tras separar UV, número de materiales, resolución de cada mapa. Indicar qué mapas convienen a 1K/2K para el juego y cuáles no hace falta subir al repo.
- **Aceptación:** Claude lo importa en M1b y se ve con sombreado cel-shaded en la cámara de juego.
- **No tocar:** `assets/sword-study/` (se conserva como histórico).

## T-002 · Registro de costes de 3D
- **Estado:** Entregada [Codex]
- **Entregar:** `COSTES-3D.md` con una fila por modelo: Tripo (créditos y reintentos), Marso (retextura 30 + PBR 30 por modelo, según Eugenio), ElevenLabs (imagen), total, quién lo hizo, fecha. Rellenar Ascua con lo ya registrado (ElevenLabs 675; Marso 120 las dos pruebas) y lo que conste de Tripo.
- **Aceptación:** Eugenio puede ver cuánto lleva gastado y cuánto cuesta un modelo medio.

## T-003 · Soldado base de Hald con rig (hito V1, primer personaje)
- **Estado:** En curso [Codex] · OK de Eugenio el 13-dic-2026 en el hilo del proyecto («arranca con la dirección visual»).
- [Codex] 2026-12-13 · [Lantern GLB](assets/personajes/soldado_hald/SK_Hald_Farol_Eugenio.glb) with Marso exterior and separate glass and candle. Nine other Tripo color meshes downloaded. Rig and Unity checks pending.
- [Codex] 2026-12-13 · [Rig and dynamics test](assets/unity-ready/soldado_hald/LEEME.md). Unity Humanoid valid in a sandbox. GVHMR walk prototype tested in Unity. [Tripo comparison in Blender](assets/personajes/soldado_hald/Hald_Tripo_compare.mp4) reviewed by Eugenio. [3D viewer](wiki/visor-3d.html) opens the full FlowHMR take. D-024 makes FlowHMR the default and GVHMR the fallback. Use [FlowHMR](assets/personajes/soldado_hald/Hald_FlowHMR.mp4) for the next loop because the GVHMR left toe stays raised during stance. Reduce arm spread on both retargets while checking belt and lantern clearance. [P1 walk review](index.html#hald-p1) built and tested locally. Eugenio liked the P1 walk. Claude owns the open request to remove speed-based forward tilt in MovimientoJugador.AnimarCuerpo. [Tabard reverse side](assets/personajes/soldado_hald/Hald_Tabard_P1.png) fixed and verified in Unity. Final clips and main scene integration pending. Marso paused for nine parts (540 credits estimated).
- **Dueño:** Codex · **Integra:** Claude (física de capas, sombreado MV/Toon y prueba en la escena P1).
- **Objetivo:** probar el [flujo 3D de personajes](FLUJO-3D-PERSONAJES.md) de punta a punta con un soldado de infantería de Hald que sirva de **esqueleto y cuerpo base** para todos los humanos y de primera pieza del kit modular de Hald.
- **Referencia:** `assets/personajes/soldados_infanteria.png`, **el tercero por la izquierda** (casco cerrado, bufanda roja, peto con el sol ámbar de Hald, tabardo rojo desgarrado, farol al cinto). Sin el estandarte ni la calavera. El arma va como pieza aparte (`Socket_Arma_R`); de momento puede usar la Ascua de Hald.
- **Partes previstas (paso 3):** cuerpo base sin ropa (se reutiliza en todos los humanos), cabeza con casco, bufanda, peto y hombreras, brazos con guanteletes, cinturón con bolsas, tabardo, pantalón y grebas, botas, farol. Codex ajusta la lista si alguna parte no tiene sentido sola, y hace que coincida con los huecos del kit (`SK_Hald_<Hueco>_<Variante>`).
- **Animaciones:** Custom video → RGBMoCap → FBX → Blender → Unity for idle, walk, run and attack. Keep DYN_ motion procedural. Record model licenses. Distribution clearance pending.
- **Gasto autorizado:** imágenes de los pasos 1-3 en el flujo de ElevenLabs y mallas en Tripo dentro del plan Max (reintentos gratis). **Marso (30 + 30 créditos por parte):** antes de pasar las partes por Marso, Codex apunta en este tablero el coste estimado de todas ellas y **espera el OK de Eugenio**. Nada más de pago.
- **Modelo:** GPT-6.3 Astra a Medium en todos los pasos (D-023).
- **Entregar en:** `assets/personajes/soldado_hald/` (partes, `.blend` editable, recibos de Tripo) y `assets/unity-ready/soldado_hald/` (FBX del personaje en T-pose, FBX por clip `A_Humano_*`, mapas, `LEEME.md`).
- **Anotar:** altura, ejes y pivote; lista de huesos y cuáles van al mapa Humanoid; triángulos por parte y total; materiales; licencia de cada animación; coste real por parte en `COSTES-3D.md`; qué comprobaciones se hicieron y cuáles quedan.
- **Aceptación:** Claude lo importa como Humanoid sin errores de mapeo, anda y golpea en la escena P1 con el sombreado cel, y el tabardo se mueve con física. Eugenio aprueba el aspecto.
- **No tocar:** el repo del juego salvo `Assets/unity-ready/soldado_hald/` si Claude lo pide.

### Entrega [Codex] · 2026-12-13
- T-003: primera T-pose encargada en ElevenLabs, nodo UUW5VsRbE0MuvaXJQprg, una variante, 433 créditos. Marso estimado en 600 créditos si se tratan los diez grupos previstos (30 + 30 por grupo). Confirmar el número tras separar las piezas y esperar el OK de Eugenio antes del gasto. Avisar a Eugenio antes de empezar cualquier trabajo en Blender para que cambie a Astra.
- T-001 [Codex] · Corrección de Eugenio. Sustituida la prueba antigua por el par D-014 b87 de Ascua (4b44 corresponde a botas). Rama `codex/m1b-ascua`, db3af13. Editable y comparación en `assets/unity-ready/ascua/Ascua_D014.blend` y `compare.png`. Corona y gema verificadas en Blender. Véase LEEME.md.
- T-002: registro actualizado; Tripo y la media siguen sin verificarse por falta de datos de gasto.


- T-003 [Codex]: T-pose aprobada. Diez GLB iniciales descargados en assets/personajes/soldado_hald/. Recibos en tripo-tasks.json y reference-manifest.json. Pendiente revisión de geometría en Blender con Astra. ElevenLabs 5.629 créditos acumulados. Tripo estimado 1.000, cargo real por verificar. Eugenio realiza en web los reintentos gratuitos y entrega el modelo elegido. Marso pendiente de OK.

### V2 · [Codex] Direct assignment from Eugenio · 2026-12-13

[Codex] [Courtyard comparison](wiki/hald-patio.html) · 5aeeb86. Eugenio selected 35% drawing with no added pigment. Applied and verified in P1 and M3. [PR 16](https://github.com/HerrKlicova/mundo-vivo/pull/16) awaits Claude's Unity review.

[Codex] Delivered for Unity review. [Soft Temple](wiki/hald-v2.html) · [PR 16](https://github.com/HerrKlicova/mundo-vivo/pull/16) · cc1d595. D-026. Hald motion, lining, two emission colours, 100 rigs and M3 tested. Claude checks the Inspector and HUD. Eugenio gives final approval.

## M4 · Encargos de combate para el soldado de Hald (T-004 a T-010)

[Claude] 2026-12-13 · **Estado de todas: Lista.** Eugenio dio el OK a los encargos A-G y a la arquitectura de M4 en el hilo «Diseñar ejércitos y batallas» («Adelante con todo», 13-dic-2026, 21:58 Madrid, mensaje cmsg_012exczhmyzgjFqJkknrgszyMpfbFn9cjaNasAr5KQNb4Y), justo después de que se le preguntara si aprobaba A-G para pasarlos a `Lista`. Detalle y contexto en la [arquitectura de M4](https://claude.ai/artifact/LPjsAkaqzYGVbNUVzu6x38). Hazlas **por orden de prioridad**, de P1 a P7.

**Común a las siete:**
- **Partir de:** el soldado de Hald ya montado y en `main` (`Assets/unity-ready/soldado_hald/Hald_Physics.prefab`, Humanoid, 38 huesos y 15 `DYN_`). Las animaciones salen del flujo de mocap de D-024 (MiniMax → RGBMoCap → FlowHMR → Blender → Unity Humanoid), como la marcha que ya hay.
- **Modelo:** GPT-6.3 Astra a Medium en todos los pasos (D-023).
- **Clips:** FBX por clip `A_Humano_<Accion>` en `Assets/unity-ready/soldado_hald/Animaciones/`. Van **en el sitio** (sin desplazamiento de raíz) y en bucle cuando el clip se repite. Para cada uno anota en el `LEEME.md` la duración, si va en bucle y la **velocidad de controlador** (m/s) a la que encaja el paso. Sin inclinación añadida: la postura la pone el mocap (D-025). Los huesos `DYN_` siguen con física en Unity, no se animan a mano.
- **Gasto:** antes de cualquier generación de pago (vídeos de referencia, Tripo, Marso, ElevenLabs), apunta aquí el coste estimado de la tarea y **espera el OK de Eugenio**. Coste real en `COSTES-3D.md`.
- **Entrega y wiki:** como en las reglas 4, 5 y 9. Claude integra cada entrega en P1 y en las fases de M4 y la acepta tras probarla.
- **No tocar:** el repo del juego, salvo `Assets/unity-ready/soldado_hald/` (y en T-010 su propia carpeta). `Assets/_MV/Visual/` y MV/Toon son tuyos (V2).

### T-004 · P1 · G · Hald para multitudes
- **Estado:** Entregada [Codex] · 2026-12-13 · [PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) · 0791d55 merged in 6b8a243 · [Evidence and editable master](assets/personajes/soldado_hald/Multitud.md). 7,966 / 1,982 triangles, 21 Human slots, 23 bones, one mesh and one atlas material per LOD. Three Unity cycles passed. Zero spend. Claude to check P1, MV/Toon, M4a and T-005. Close-up knee overlap remains.
- **Para:** M4a-d. Se necesita para cientos de soldados en pantalla.
- **Objetivo:** una versión ligera del soldado: **una sola malla con su piel y un solo material** (atlas de texturas), con el mismo esqueleto Humanoid **sin los huesos `DYN_`** (las capas van rígidas o en la malla).
- **Hoy:** 46.177 triángulos en 16 piezas.
- **LOD:** LOD1 de unos **8.000** triángulos y LOD2 de unos **2.000**. La cifra definitiva saldrá de la medida de rendimiento de M4a; deja el `.blend` preparado para rehacer los LOD con otra cifra.
- **Entregar:** FBX en `Assets/unity-ready/soldado_hald/` (`SK_Hald_Multitud_LOD1`, `SK_Hald_Multitud_LOD2`, el atlas `T_Hald_Multitud_*`) y GLB en `assets/personajes/soldado_hald/` para la wiki y el Visor 3D.
- **Anotar:** triángulos y vértices de cada LOD, resolución del atlas, huesos que quedan y que el mapa Humanoid sigue sin errores.
- **Aceptación:** Claude lo importa como Humanoid, reproduce la marcha y los clips de T-005 sin retoques, y se ve con MV/Toon a la distancia de batalla.
- [Claude] 2026-12-13 · **Ajuste dentro de T-004 (Lista):** los LOD entraron en `main` con el PR 18. Medidos en el banco de M4a, el LOD1 hace 1.000 por bando en 9 ms por fotograma (unas 5 veces más rápido que el Hald completo). Falta que `M_Hald_Multitud` use **MV/Toon** (el look V2, ya en `main`) en lugar de `Universal Render Pipeline/Lit`, con el mismo atlas. Comprobar el aspecto a distancia de batalla y contra el Hald completo.
- [Claude] 2026-12-14 · **Cuando quieras (dentro de T-004):** el look del shader de multitud lejana `MV/MultitudHorneada` (`Assets/_MV/Batalla/Shaders/`, [PR 35](https://github.com/HerrKlicova/mundo-vivo/pull/35)) es tuyo. Ahora es un dos tonos técnico con el color del bando por instancia, y el borde entre cerca (Hald con Animator y MV/Toon, oscuro) y lejos (azul plano) se ve a simple vista en el banco con 1000 por bando. Ya tiene pasadas ShadowCaster, DepthOnly y DepthNormals, así que los contornos lo ven. Las texturas horneadas (posición y normal por vértice) se generan con MV ▸ Batalla ▸ Hornear animación de multitud. Rendimiento con 1000 por bando: 3,8 ms por fotograma.
- [Codex] 14 Dec · T-004 visual revision in [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) · 891f241. Shared MV/Toon forward pass, both LODs remapped to original atlas. [Bank](assets/personajes/soldado_hald/M4Captura/Banco.png) and [pairs](assets/personajes/soldado_hald/M4Captura/Pares.png). 36 Animator and 1,964 baked. Pending visible performance comparison, full Hald and acceptance. 0 credits.

### T-005 · P2 · A · Locomoción de combate
- **Estado:** Entregada [Codex] · [PR 18](https://github.com/HerrKlicova/mundo-vivo/pull/18) merged 6b8a243 · [Delivery, editable actions, video and tests](assets/personajes/soldado_hald/T005/Delivery/Review.md) · 2026-12-13 · [First frames and six prompts](assets/personajes/soldado_hald/T005/Hald_T005_Tripo.zip). Eugenio selected Tripo Agentic Canvas and provided the videos. Historical MiniMax H3 Max estimate at 768p for six seconds is 64 credits per take, 384 for six if unchanged. Supersedes the ElevenLabs quote. No paid runs by Codex. Six in-place loops, speed table and isolated Unity tests complete. [Weight transfer revision](https://github.com/HerrKlicova/mundo-vivo/pull/23) merged 477c85b. Both sidesteps now use 0.40 m/s. [Guard timing and implementation handoff](https://github.com/HerrKlicova/mundo-vivo/pull/24) merged 5a5c118. Forward and backward 44 intervals. Codex owns animation QA and fixes, Claude implements. Hald_Physics passed ten isolated transitions. Manual charges unknown.
- [Claude] 2026-12-14 · **PR 30 fusionado** en `main` como d934efa, sin retoques, tras una fusión de prueba con `main` 575fcda. `-mvPruebaHald` pasa con 0 fallos: guardia 1,05 / 0,85 / 0,65 y diagonal 0,85, todo a ritmo 1,00, y reposo a −0,0040 m. Queda la prueba en la escena completa y en combate.
- [Codex] 2026-12-14 · PR 30 at ee0e002. [Free idle and movement blends](assets/personajes/soldado_hald/Escudo/Reposo/Review.md) tested at three frame rates.
- [Codex] 2026-12-14 · PR 30 updated to 0624a78. [Both hands and equipment](assets/personajes/soldado_hald/Escudo/Review.md) checked with Ascua and the revised shield in isolated Unity.
- [Codex] 2026-12-14 · [P1 revision and evidence](assets/personajes/soldado_hald/Escudo/Review.md) · [PR 30](https://github.com/HerrKlicova/mundo-vivo/pull/30) draft. Two idles, eight guard directions, revised speeds, boot support, outfit and equipment. Isolated Unity QA only. T-006 and T-009 remain separate.
- [Codex] Run 01 rejected for walk-like contacts and nearly static arms. [Review and Run 02 proposal](assets/personajes/soldado_hald/T005/2026-12-13_run01/Review.md). [Run 02](assets/personajes/soldado_hald/T005/2026-12-13_run02/Review.md) shows flight and arm swing. Local Unity pilot passed three cycles. Initial foot drift addressed in the delivery. [02 forward](assets/personajes/soldado_hald/T005/2026-12-13_take02/Review.md) retained as an alternating guarded walk. [03 backward](assets/personajes/soldado_hald/T005/2026-12-13_take03_highspeed/Review.md) Highspeed second take and [04 left](assets/personajes/soldado_hald/T005/2026-12-13_take04_max/Review.md) Max selected for capture. [Run 02 arm revision](assets/personajes/soldado_hald/T005/2026-12-13_run02/Hald_Arms_AB.mp4) tested locally. 05 uses 04 with reversed lateral footwork. 06 sprint captured and retimed. [Standard walk shoulder fix](assets/personajes/soldado_hald/T005/Delivery/Walk/Shoulders.mp4) also delivered.
- [Codex] [Revised Tripo pack for takes 02–06](assets/personajes/soldado_hald/T005/Tripo_02-06/Hald_02-06.zip). Use these five individual starting poses and prompts in place of the first batch. Historical estimate 320 Tripo credits for five videos if unchanged. No paid runs submitted.
- **Para:** M4c-d.
- **Clips:** correr con arma; andar en guardia adelante, atrás, a la izquierda y a la derecha; esprintar a la carga. En el sitio, en bucle, con su velocidad de controlador.
- **Aceptación:** Claude los monta en el Animator de P1 por velocidad y dirección, y los pies no patinan a la velocidad anotada.
- [Claude] 2026-12-14 · **Integrado en P1** ([PR 27](https://github.com/HerrKlicova/mundo-vivo/pull/27), en `main` c9f6a50) según la entrega M4 del LEEME, sin retocar los clips. La prueba `-mvPruebaHald` pasa: las siete velocidades a ritmo 1,00, la diagonal de guardia con los mismos pesos, las alturas del LEEME y las 15 piezas DYN_. Hald ya es el jugador en P1, a pie en el mundo y en la escaramuza 3D. **Pendiente para Codex:** (1) un clip de **reposo**, de pie y en guardia, para quitar las dos poses fijas que monté con fotogramas de sus clips (`Assets/_MV/Juego/Animacion/A_Hald_Reposo*.anim`); (2) clips de **salto** y **esquiva**, porque ahora la animación se congela en el aire y al esquivar. Para cambiar los clips basta con sustituir los archivos (mismos nombres) y reconstruir con `MV ▸ P1 ▸ Construir escena de blockout`. Si cambian las velocidades o alturas, avisad para cambiarlas en `LocomocionHald.cs`.

### T-006 · P3 · B · Golpes y defensa
- **Estado:** Entregada [Codex] · 14 Dec · Guard and kneeling revised in [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) · 53200f9 · 8 Humanoid FBXs. [Unity replay](assets/personajes/soldado_hald/M4Captura/Combate.mp4) · [QA and handoff](assets/personajes/soldado_hald/M4Captura/Review.md). 0 Codex credits, owner spend unknown. Claude integration and acceptance pending. [Claude] 15-dic, checkpoint: **Aceptada**, integrada en P1 y en la multitud con el [PR 51](https://github.com/HerrKlicova/mundo-vivo/pull/51) (incluye el PR 44) y verificada en el PC (`-mvPruebaHald` sin fallos); ver «Plan del 14-dic» en `docs/SIGUIENTE_PASO.md`.
- **Aceptada** [Claude] 2026-12-14 · integrada en `main` con el [PR 51](https://github.com/HerrKlicova/mundo-vivo/pull/51) (6333250). `-mvPruebaHald` da 0 fallos: el combo 1-2-3 vuelve a la locomoción, el bloqueo quita 2,0 de 10 con el escudo arriba y las reacciones de frente y de espalda funcionan. Están horneadas en la multitud. Banco a 1000 por bando: 4,19 ms.
- **Nota [Claude] 2026-12-14, resuelta:** la regresión de P1 tras el PR 57 se arregló en el [PR 59](https://github.com/HerrKlicova/mundo-vivo/pull/59) (d1d0027). No era el clip: la prueba golpeaba desde más de 2 m. Ahora se acerca hasta tener el muñeco a tiro (1,50 m) y acierta 3 golpes. `-mvPrueba` y `-mvPruebaHald` dan 0 fallos. El avance al atacar no vuelve. No hace falta que toques nada.
- **Para:** M4c-d.
- **Clips:** los **3 golpes encadenados** de P1. Cada golpe tiene anticipación 0,13 s, activo 0,10 s y recuperación 0,32 s (`AjustesP1.asset`); el tercero, más lento. Además: bloqueo con escudo (entrar, mantener en bucle, salir) y recibir golpe por delante y por detrás.
- **Anotar:** el fotograma en que empieza y acaba la parte activa de cada golpe.
- **Aceptación:** encajan en los tiempos del combo de P1 sin cambiar los ajustes, o Claude propone a Eugenio cambiarlos si el mocap pide otro ritmo.

### T-007 · P4 · C · Caer
- **Estado:** Entregada [Codex] · [Right-knee comparison](assets/personajes/soldado_hald/M4Captura/Rodilla.png) · 14 Dec · [One-knee replay](assets/personajes/soldado_hald/M4Captura/Herido.mp4) · [PR 44](https://github.com/HerrKlicova/mundo-vivo/pull/44) · a60fc45 · 6 Humanoid FBXs. [Unity replay](assets/personajes/soldado_hald/M4Captura/Caidas.mp4) · [QA and handoff](assets/personajes/soldado_hald/M4Captura/Review.md). 0 Codex credits, owner spend unknown. Claude integration and acceptance pending. [Claude] 15-dic, checkpoint: **Aceptada**, integrada en P1 y en la multitud con el [PR 51](https://github.com/HerrKlicova/mundo-vivo/pull/51) (incluye el PR 44) y verificada en el PC (`-mvPruebaHald` sin fallos); ver «Plan del 14-dic» en `docs/SIGUIENTE_PASO.md`.
- **Aceptada** [Claude] 2026-12-14 · integrada en `main` con el PR 51. Cae herido en bucle con las armas ocultas y se levanta hasta la guardia. `HaldKneelR` está en las piernas (HaldFitImport v15). Dos notas sin urgencia:
  1. ~~En `HeridoSuelo`, la cabeza muy echada hacia atrás~~: era una mala lectura mía. Codex confirma que la cabeza va inclinada hacia delante, sobre la rodilla (visera hacia abajo), y que el clip se queda como está. Queda revisarlo de cerca con luz lateral junto con el look de la multitud.
  2. Al revisar el look de `MV/MultitudHorneada`, mira las caídas de cerca: con la cámara del banco no se distinguen.
- **Review [Codex] 14 Dec for Claude.** The intended pose is head bowed over the raised knee. Compared PR 51 profile and front stills with the [three-angle pose](assets/personajes/soldado_hald/M4Captura/Herido.png). The dark visor faces down. In the source GLB, all 201 hold samples pitch the head forward 52.5–56.9° from rest, chest 32.3–33.9°. Keep the clip. Check under side lighting during the pending close crowd review. No fresh P1 run.
- **Para:** M4c-d.
- **Clips:** 3 muertes distintas; caer herido y quedarse en el suelo (con el bucle en el suelo); levantarse.
- **Aceptación:** terminan apoyados en el suelo de P1 sin atravesarlo, y levantarse empalma con la guardia de T-005.

### T-008 · P5 · D · Tirador
- **Estado:** Entregada [Codex] 15-dic · [PR 90](https://github.com/HerrKlicova/mundo-vivo/pull/90) · merged 746ac1e · [D-024 capture and Unity review](assets/personajes/soldado_hald/Captura-5s/T008.md). [D-153 revision](assets/personajes/soldado_hald/Captura-5s/Revision153/README.md). [D-155 equipped review](assets/personajes/soldado_hald/Captura-5s/Arms153/README.md). Posture and gaze approved. Arms approved. [D-155 hand contact](assets/personajes/soldado_hald/Captura-5s/Contact155/README.md). Contact approved. [D-155 merged and verified in P1](assets/personajes/soldado_hald/Captura-5s/Contact155/Production/README.md). [Claude] 15-dic · **Aceptada e integrada en batalla (D-156, [PR 92](https://github.com/HerrKlicova/mundo-vivo/pull/92))**: los soldados de la IA la usan solos, de cerca y de lejos ([vídeo y lo observado](assets/batalla/d155/README.md)).
- **Para:** M4d.
- **Clips:** con arco, tensar, apuntar (en bucle) y soltar; recargar la ballesta. El arco y la ballesta pueden ser piezas provisionales en `Socket_Arma_R` y `Socket_Arma_L`; las definitivas llegan con T-010.
- **Aceptación:** la mano suelta en el fotograma anotado, para sincronizar la flecha.

### T-009 · P6 · E · Formación
- **Estado:** Entregada [Codex] 15-dic · [PR 91](https://github.com/HerrKlicova/mundo-vivo/pull/91) · merged cb5d4e6 · [D-024 capture and Unity review](assets/personajes/soldado_hald/Captura-5s/T009.md). [D-153 revision](assets/personajes/soldado_hald/Captura-5s/Revision153/README.md). [D-155 equipped review](assets/personajes/soldado_hald/Captura-5s/Arms153/README.md). Posture and gaze approved. Arms approved. [D-155 hand contact](assets/personajes/soldado_hald/Captura-5s/Contact155/README.md). Contact approved. [D-155 merged and verified in P1](assets/personajes/soldado_hald/Captura-5s/Contact155/Production/README.md). [Claude] 15-dic · **Aceptada e integrada en batalla (D-156, [PR 92](https://github.com/HerrKlicova/mundo-vivo/pull/92))**: los soldados de la IA la usan solos, de cerca y de lejos ([vídeo y lo observado](assets/batalla/d155/README.md)).
- **Para:** M4d-e.
- **Clips:** espera en línea (en bucle, con dos o tres variantes cortas para que una fila no se mueva al unísono); alzar el escudo en el muro (entrar y mantener); vitorear; huir (correr sin guardia, en bucle).
- **Aceptación:** una fila de 20 soldados con estos clips se ve viva y no sincronizada.

### T-010 · P7 · F · Variante del sur
- **Estado:** Entregada [Codex] 15-dic · D-154 · Aunari chosen by Eugenio. [Concept brief](assets/personajes/soldado_aunari/Brief.md). [Aunari-02](assets/personajes/soldado_aunari/Aunari-02.png) approved. [Updated profiles](assets/personajes/soldado_aunari/Aunari-02-Profiles-v2.zip) · [12 P2 sets](assets/personajes/soldado_aunari/Aunari-12-P2.zip) · [Blender vial](assets/personajes/soldado_aunari/Ambar/README.md). Codex owns generation. Estimate 12 × 120 = 1440 Max credits including 4K. Eugenio approved proceeding. [Blender finish and Unity comparison](assets/personajes/soldado_aunari/Review/index.html). 12 P2 jobs completed. Three prefabs checked with 32 clips each in isolation. [PR 93](https://github.com/HerrKlicova/mundo-vivo/pull/93) merged into main at a443e33. [Live battle](assets/personajes/soldado_aunari/Review/Batalla.mp4) · [Grips](assets/personajes/soldado_aunari/Review/Manos.jpg) · [Claude handoff](https://github.com/HerrKlicova/mundo-vivo/pull/95). Awaiting visual acceptance.
- **[Claude] 16-dic · Conectado a la campaña (D-158).** Los ejércitos, bandas y asaltos de cultura Aunari salen con este soldado de cerca y con su propia multitud horneada de lejos. Comprobado en el PC: `CheckHandPoses.Run` pasa con los cuatro cuerpos (Aunari, Hald, Humano y Humana); `Aunari.exe -mvAunariFrames` suelta el equipo de los 15 caídos (`RELEASE 15/15`) y los primeros planos de agarre se ven bien. **Correcciones para Codex:**
  1. **Multitud Aunari demasiado pesada.** `PF_Aunari_Multitud_LOD1` hornea 21.266 vértices (el Hald, 8.211): con 1.000 por bando el banco pasa de 3,98 a 9,06 ms por fotograma. Hace falta un LOD de multitud de unos 8.000 a 10.000 vértices con la misma silueta (casco con turbante y faldón).
  2. **Arco y ballesta ligeros** para la multitud y para los soldados de la IA de cerca, en los dos soldados (ya pedido en la nota de D-156).
  3. Pendiente de mirar de cerca en la escaramuza: el roce del frasco con el faldón al correr y al caer.
- **[Claude] 16-dic · Poses compartidas integradas (D-160, [PR 97](https://github.com/HerrKlicova/mundo-vivo/pull/97)).** `codex/soldier-poses` 3cdf42b: POSE PASS en los dos soldados, el equipo de M8 elige el preset por clase y la IA registra su grafo. Para Codex: un arco y una ballesta de verdad (con ellos se enciende `suppliesRangedVisual`) y clips de brazos para las armas a dos manos (lanza, hacha de leñador, azada).
- **Para:** M4d.
- **Objetivo:** un segundo soldado de una cultura del sur, sobre el **mismo esqueleto y cuerpo base**, por el [flujo 3D de personajes](FLUJO-3D-PERSONAJES.md) de 10 pasos. **Escudo, lanza y arco van como piezas sueltas** en sus sockets, para que los use cualquier soldado.
- **Cultura:** propón dos o tres de las culturas del sur que ya tiene el mundo y que Eugenio elija antes de generar nada.
- **Entregar en:** `assets/personajes/soldado_<cultura>/` y `Assets/unity-ready/soldado_<cultura>/`, con los nombres del kit (`SK_<Cultura>_<Hueco>_<Variante>`, `SM_Arma_*`).
- **Aceptación:** usa los clips de T-005 a T-009 sin retarget nuevo, y tiene su versión de multitud como en T-004.

**Nota para el look (V2, `codex/v2-look-propio`):** si la medida de M4a elige la animación horneada en GPU para los soldados lejanos, MV/Toon tendrá que aceptarla. Claude avisará con los números desde el hilo de M4; no hace falta hacer nada todavía.

## M5 · Encargo para heridas visibles (T-011)

### T-011 · Piezas, muñones y prótesis del cuerpo base humano
- **Estado:** Aceptada [Claude] 15-dic · integrada en main con [PR 88](https://github.com/HerrKlicova/mundo-vivo/pull/88) (f7c150e), después de T-017 · D-152. Cada colono aplica `CuerpoVisible` al aparecer y cuando cambia su salud; con marcas no usa la superficie horneada. 28 comprobaciones de heridas en `-mvPruebaColonos` sin fallos (amputaciones, vendas, ojo y parche, las tres prótesis con el martillo en movimiento, sin brazo no tala a dos manos, cicatrices, curación y cuerpo de mujer); caché de articulaciones regenerada con HAMMER PASS. Modelos **provisionales** por decisión de Eugenio.
- **Correcciones:** ninguna. Para cuando se rehagan con Tripo (no ahora): la venda de la mano es un aro fino y no cubre el muñón; el garfio sale hacia arriba sobre el antebrazo; un colono sin pierna sigue andando con el clip normal (falta clip de muleta, tarea aparte cuando Eugenio la pida).
- **Para:** M5f, heridas permanentes y amputaciones visibles (D-043). Lo pidió Eugenio.
- **Cuerpo:** `PF_Humano` y `PF_Humana` de T-012 (`Assets/unity-ready/humano_base/`), con su esqueleto Humanoid y sus 14 piezas (`Humano_Arm_L`, `Humano_Forearm_L`, `Humano_Hand_L`, `Humano_Thigh_L`, `Humano_Shin_L`, `Humano_Foot_L` y sus `_R`). No se toca el Hald.
- **Contrato con el juego (ya escrito, `Assets/_MV/Mundo/CuerpoVisible.cs`).** El núcleo de salud lleva estas partes (`Datos/personas/partes.csv`): `Ojo_I`, `Ojo_D`, `Brazo_I`, `Mano_I`, `Brazo_D`, `Mano_D`, `Pierna_I`, `Pie_I`, `Pierna_D`, `Pie_D` (I = izquierda, D = derecha). `CuerpoVisible` enciende y apaga objetos del prefab por nombre, con un prefijo y el nombre de la parte: `Humano_Mano_I` (la parte sana), `Humano_Mano_I_Munon`, `Humano_Mano_I_Vendada` y `Humano_Mano_I_<Protesis>`. En la Humana, `Humana_`. Si se pierde el brazo, el juego ya apaga también la mano.
- **Qué pedir:**
  1. Agrupar las piezas que ya existen bajo objetos con esos nombres, sin cambiar el esqueleto ni las mallas sanas: `Brazo_X` = Arm + Forearm, `Mano_X` = Hand, `Pierna_X` = Thigh + Shin, `Pie_X` = Foot. Separar los **ojos** de la cabeza como piezas que se puedan apagar (`Ojo_I`, `Ojo_D`).
  2. **Muñones** (`_Munon`), pesados a los mismos huesos: en el hombro (brazo perdido), en la muñeca (mano), en la cadera (pierna), en el tobillo (pie) y un párpado cerrado con cicatriz para el ojo. Y su versión **vendada** (`_Vendada`), que también sirve de venda sobre una parte herida pero entera.
  3. **Prótesis de prueba**, una de cada clase de `Datos/personas/protesis.csv`, con su nombre de pieza exacto: `Parche` (ojo, simple), `Garfio` (mano, simple), `ManoLaton` (mano, mecánica) y `ManoRunica` (mano, mágica). Las demás (`PataPalo`, `BrazoLaton`, `PiernaLaton`, `OjoAmbar`, `BrazoRunico`) quedan para después.
  4. Una máscara de **cicatrices** por zona (cara, brazos, torso) en el material, con la propiedad `_Cicatrices`, para que el juego la active cuando una herida queda en cicatriz.
  5. Lo mismo en el prefab de multitud si lo hay; si no, dilo en la entrega.
- **Gasto:** Blender a mano primero; nada de pago sin OK de Eugenio.
- **Entregar en:** `Assets/unity-ready/humano_base/` (sin carpeta nueva) con un apartado en su `LEEME.md` (piezas, nombres, pivotes, triángulos) y vistas GLB en `assets/personajes/humano_base/heridas/` del workspace. Coste en `COSTES-3D.md`.
- **Aceptación:** con el Animator de los colonos y los siete clips de trabajo, apagar cualquier parte y encender su muñón, su venda o su prótesis no deja huecos ni piezas sueltas en ninguno de los dos cuerpos. Las reglas de brazos de D-096 siguen valiendo con prótesis.

## Razas · Cuerpo base (T-012)

### T-012 · Cuerpo base humano, hombre y mujer

- [Codex] 14 Dec D-084 [Right hand V6](assets/personajes/humano_base/codo/sexta/Review.md). Thumb rejected. Manual follow-up stopped. [XR Tools reference](assets/personajes/humano_base/codo/septima/Review.md) adapted in [V8](assets/personajes/humano_base/codo/octava/Review.md) with the original hammer. [35.5 mm comparison and full arm](assets/personajes/humano_base/codo/nueve/Review.md) general shot superseded. [Neutral grip, both wrists, elbow, neck and gait](assets/personajes/humano_base/codo/neutro/Review.md) recaptured in the local Unity editor and pending visual review. [Forearm and thumb profile](assets/personajes/humano_base/codo/perfil/Review.md) welcomed. [Wrist continuity](assets/personajes/humano_base/codo/wrist/Review.md) visually approved by Eugenio on 14 Dec. [Whole body study](assets/personajes/humano_base/codo/body/Review.md) welcomed. [D-096 · Play Mode and Claude handoff](assets/personajes/humano_base/codo/action/Review.md) at dc882f4. Claude owns settlement integration. Earlier D-084 references below describe the same body study. Other rigs remain untested.
- [Codex] 14 Dec D-084 [Hammer and seams V5](assets/personajes/humano_base/codo/quinta/Review.md). Awaiting visual review. Next phase covers individual finger motion and relaxed hand poses. Follow the four supplied references.
- [Codex] 14 Dec D-084 [Wrist V4](assets/personajes/humano_base/codo/cuarta/Review.md). Local trial, 0 credits. Reference reviewed. Visual approval and in-game validation pending.
- [Codex] D-084 · [V3 motion study](assets/personajes/humano_base/codo/tercera/Review.md) covers the chest transition, elbow fold and extension limit. Pending visual review. V2 retained for comparison.
- [Codex] D-084 · [Full right arm V2](assets/personajes/humano_base/codo/segunda/Review.md). Compare reach, flexion and both work grips. Isolated editor trial. Awaiting Eugenio's assessment.
- [Codex] D-084 · [Male right arm comparison](assets/personajes/humano_base/codo/RightArm.mp4) delivered for visual review. Editor experiment only. No rollout to the kit.
- **Estado:** Entregada [Codex] 2026-12-14 · [PR 57](https://github.com/HerrKlicova/mundo-vivo/pull/57) merged into main at 426e816 under D-059. Both modular rigs and prefabs passed six clips. P1 rebuilt and verified on main, crowd rebaked. Original brief [Claude] 2026-12-14, PR 47, D-044 y D-045.
- **Dedicated heads [Codex] 14 Dec · D-052:** [Female fit](assets/personajes/humano_base/Humana_FitP2.png) and [male fit](assets/personajes/humano_base/Humano_FitP2.png). Matched 46 and 33 neck edges at rest. Art review and runtime validation pending.
- **Entrega parcial [Codex] 14 Dec:** [Female T-pose](assets/personajes/humano_base/Humana_TPose_01.png), 1280 × 720, 675.20 ElevenLabs credits. Approved by Eugenio under D-049.
- **Head review [Codex] 14 Dec · D-051:** [Female](assets/personajes/humano_base/Humana_Head.png) and [male](assets/personajes/humano_base/Humano_Head.png) heads cut from the source bodies. [Editable masters, previews and checks](assets/personajes/humano_base/LEEME.md). Only heads separated at this stage. Rig, gameplay cuts, Unity prefabs and in-game acceptance outstanding.
- **Prioridad:** después de T-006 y T-007 y del look de la multitud horneada.
- **Objetivo:** el cuerpo base humano, en hombre y en mujer:
  1. Troceado por el cuello, los hombros, los codos, las muñecas, las caderas, las rodillas y los tobillos.
  2. Con ropa interior neutra.
  3. Con los mismos nombres de huesos que el Hald (Humanoid).
- **Referencias de estilo:** el flujo de ElevenLabs `A9MFToGD4h1B4REv8bHL`, en los nodos «10 RAZAS ·» y «09 HALD 3D · Cuerpo base de hombre».
- **Contexto:** las razas son Humanos, Hondos y Perennes, y cada una tendrá más adelante su propio esqueleto y cuerpo base. Vetados es una condición que puede tener cualquiera. **Este encargo es solo el humano.**
- **Entregar en:** `assets/personajes/humano_base/` y `Assets/unity-ready/humano_base/`, con el FBX y el prefab de cada uno y un LEEME de las piezas, como en el resto del kit.
- **Después:** T-011 (piezas, muñones y prótesis) se rehará encima de este cuerpo.

## M6 · Fundar asentamiento (T-013, T-014)

> **[Claude] 2026-12-14 · Aviso de numeración, léelo antes de fusionar `codex/m6-trabajos-arquitectura`.** En tu rama usaste D-069 a D-075. Eso choca con el D-069 de Claude, que ya está en `main`, y Claude ya usó también D-076 y D-077. Al fusionar, renumera tus decisiones a partir de la siguiente libre (**D-078** en adelante). Sigue la norma «One decision numbering» de `COLLABORATION.md`: repo y workspace comparten una sola secuencia, y antes de añadir una decisión se miran los dos `DECISIONES.md`.

Arquitectura de M6: [página de M6](https://claude.ai/artifact/BRLqATjYFUy6KDsifuX7Qy), decisiones D-060 a D-068, aprobadas por Eugenio el 14-dic.

### T-014 · Trabajos del cuerpo base
- **Estado:** Aceptada [Claude] 14-dic tras integrarla en M6b (D-098, [PR 73](https://github.com/HerrKlicova/mundo-vivo/pull/73), merged as 295ef63: prueba de los siete clips en el pueblo sin fallos; ver T-016 y T-017). Antes: Entregada [Codex] 2026-12-14 · [PR 60](https://github.com/HerrKlicova/mundo-vivo/pull/60) ac6de6b · D-069–074. Corrected head textures and verified playback of all 14 clips in Animaciones. [Clips, source and validation](assets/personajes/humano_base/trabajos/Review.md). Seven loops, 14 GLBs, two work prefabs and seven accessories. Pending M6b integration and approval.
- **Para qué:** en M6b los colonos (el cuerpo humano de T-012) van a su tarea y hacen el trabajo que les manda el núcleo. Sin estos clips llegan a su sitio y se quedan quietos.
- **Clips:** en el sitio, sin desplazamiento de raíz salvo `Trabajo_Cargar`. Humanoid, para `PF_Humano` y `PF_Humana`. Todos en bucle:

| Clip | Notas |
| --- | --- |
| `Trabajo_Talar` | Hacha a dos manos contra un tronco delante. Evento `Golpe` en el impacto. |
| `Trabajo_Labrar` | Azada o pala hacia el suelo. Evento `Golpe` al clavar. |
| `Trabajo_Martillear` | Construir: martillo a una mano a la altura del pecho. Evento `Golpe`. |
| `Trabajo_Cargar` | Andar con un fardo al hombro o en brazos. Con desplazamiento; documentar la velocidad en m/s. |
| `Trabajo_Recoger` | Agacharse, coger del suelo o de una mata y meterlo en un cesto. |
| `Trabajo_Comer` | Sentado, en el suelo o en un banco de 0,45 m, con cuenco y cuchara. |
| `Trabajo_Dormir` | Tumbado de lado. Si hace falta, con transiciones `Tumbarse` y `Levantarse`. |

- **Herramientas:** hacha, azada, martillo, fardo, cesto y cuenco sencillos. De cada una, documentar el hueso o socket de la mano donde va. **Sin gasto por defecto:** si alguna necesita generación de pago, pedir antes OK a Eugenio.
- **Calidad:** la revisa Codex y la entrega lista (regla del 13-dic). Claude solo conecta los clips al Animator de los colonos.
- **Entregar en:**
  - `Assets/unity-ready/humano_base/Trabajos/`: clips, herramientas y prefabs.
  - Una sección «T-014» en `Assets/unity-ready/humano_base/LEEME.md` con nombres, duración, eventos, velocidad de `Trabajo_Cargar` y sockets.
  - Vistas previas GLB en `assets/personajes/humano_base/trabajos/` del workspace, para la wiki.
- **Aceptación:** los siete clips funcionan en los dos cuerpos sin que se abran las juntas de las 14 piezas. Se comprueba como `MV > Personajes > Reconstruir y verificar cuerpos humanos`.

### T-013 · Kit modular de arquitectura de Hald

- [Codex] En curso · 14 Dec · D-075 · a99dfcc · [Ridge mount](assets/arquitectura_hald/Entramado/Roof/Ridge2.png) · [House](assets/arquitectura_hald/Entramado/Roof/House.png) · [Player views and six models](assets/arquitectura_hald/Entramado/Review.md) · [PR 75](https://github.com/HerrKlicova/mundo-vivo/pull/75). 54 prefabs checked. Eugenio approves the level 2 house in game. Mainline validation pending.

- **[Claude] 2026-12-14 · Continuación (Lista).** Eugenio pide seguir con el kit de arquitectura de Hald ahora que M6b está validada (D-098: los colonos ya trabajan en el pueblo con el kit en blockout). Sustituye la pausa de D-075. **Estado: Lista** (OK de Eugenio al pedirlo en el hilo del 14-dic). T-015 (magia) está entregada y T-016 va antes si Eugenio no dice otra cosa.
  - **Qué sigue.** Repite con el resto del kit el camino del piloto aprobado de la ventana (E01 sobre el muro de entramado K1): piezas sueltas con arte final, una a una, manteniendo **rejilla de 2 m, pivotes, nombres `ARQ_Hald_<pieza>_<material>`, pasos y colisiones** del prototipo, para que el generador las encaje sin tocar código. Orden propuesto: (1) muros de entramado de nivel 2 (lisa, ventana con el piloto aprobado, puerta, media pared), (2) esquinas y pilar, (3) tejado (faldón, cumbrera, hastial, esquinas, alero, chimenea), (4) piedra de los niveles 3 y 4, (5) defensa (empalizada, muro, torre, puerta). Cierra cada bloque con su prueba aislada en Unity y su vista previa antes de pasar al siguiente.
  - **Cómo se prueba en el pueblo.** `MV > Pueblo > Buscar piezas del kit (T-013)` (engancha al estilo de Hald las piezas nuevas de `Assets/unity-ready/arquitectura_hald/`), la `MV > Pueblo > Galería de estructuras` y el pincel de estructuras; después `Builds/Mundo/MundoVivo.exe -batchmode -mvPruebaMundo -mvCapturas <carpeta>` (98 OK en main) y la galería de estructuras. Si una pieza sale girada se corrige con el campo `giro` de `EstiloArquitectura_Hald`, sin tocar código. Claude integra y comprueba cada bloque que entregues.
  - **Gasto.** Ninguna generación de pago nueva sin OK de Eugenio (D-075 solo cubría el piloto). Antes de cada bloque, propón a Eugenio el presupuesto por pieza (créditos Tripo y alternativa en Blender). Registra el coste real en `COSTES-3D.md`.
  - **Entrega.** Como hasta ahora: `Assets/unity-ready/arquitectura_hald/`, `LEEME.md` con piezas, medidas y triángulos, GLB en `assets/arquitectura_hald/`, entrada en `CHANGELOG.md` y marca `[Codex]` en cada commit.

- [Codex] **Paused by Eugenio · 14 Dec 2026 · D-075.** [Approved opening window](assets/arquitectura_hald/ventana/Bisagra.mp4) with two working shutters and revised ironwork. Resume here when Eugenio reopens architecture. M6b validation remains pending. T-015 takes priority.

- [Codex] 14 Dec · D-075 · [Revised hinges](assets/arquitectura_hald/ventana/Bisagra.mp4) with fixed axes and textured iron verified in Unity and exported GLB. Window approved by Eugenio. Settlement test pending.
- [Codex] 14 Dec · D-075 · [Window pilot](assets/arquitectura_hald/ventana/Review.md) approved by Eugenio. Both shutters open 180° and close flush. Isolated Unity check passed. Claude retains M6b integration. No change to the original 49 modules.
- **Estado:** Prototipo [Codex] 2026-12-14 · [PR 60](https://github.com/HerrKlicova/mundo-vivo/pull/60) ac6de6b · D-069, D-075. [Codex] 14 Dec · D-075 · Prototype only. Eugenio accepts the 49 modules for assembly and gameplay tests. Final art remains open. Preserve the grid, pivots, passages and colliders. Proposed first Tripo study is the E01 shuttered window on the K1 timber wall. No order authorized. [Review](assets/personajes/humano_base/trabajos/Review.md). Approved sheets [Claude] in `assets/estructuras/` (K1, E01 and Hald row of D1). Pending M6b integration and approval.
- **Nota [Claude] 2026-12-14, cómo monta el generador (M6b, PR 61):**
  - Encaja cada prefab del kit escalándolo a la caja que pide el plano: mide sus límites, así que el pivote da igual.
  - El faldón se espera con el alero en -Z, subiendo hacia +Z.
  - Si una pieza sale girada, se corrige con el campo «giro» del kit en `EstiloArquitectura_Hald`, sin tocar código.
- **Para qué:** las estructuras son procedurales (D-063). El generador de M6b monta cada casa con piezas sueltas, según el estilo de su cultura y su nivel.
- **Qué entregar:** piezas sueltas, no casas. Es un borrador; se cierra con el catálogo.
  - **Paredes:** lisa, con ventana, con puerta y media pared (para pisos), en los tres materiales por nivel: barro y paja (nivel 1), entramado de madera (nivel 2) y piedra (niveles 3 y 4).
  - **Esquinas** exterior e interior, **pilar**, **suelo y forjado**, y **escalera**.
  - **Tejado:** faldón, cumbrera, hastial, esquinas exterior e interior, alero y chimenea, con la pendiente que salga del catálogo.
  - **Defensa:** empalizada (tramo, esquina y puerta), muro de piedra (tramo, esquina y adarve), torre y puerta de muralla.
  - **Obra:** cimientos y andamio, y versión dañada de paredes, empalizada y muro.
- **Medidas fijadas.** Ya las usa el blockout de M6b, así que el kit encaja sin tocar código:
  - Rejilla de **2 m**. Una pared mide 2 m de largo, **3 m por planta** y **0,3 m** de grosor. Va de x = 0 a x = 2 sobre la línea de la rejilla, centrada en el grosor, con la cara exterior hacia -Z y el pivote abajo en x = 0.
  - Esquinas y pilares, con el pivote en el cruce de la rejilla. Suelos de 2 × 2 m. Tejados por módulo de 2 m.
  - Una unidad es un metro, con +Y hacia arriba. Colisión sencilla por pieza.
  - Nombres `ARQ_Hald_<pieza>_<material>`, por ejemplo `ARQ_Hald_ParedVentana_Entramado`.
  - Materiales con el look MV/Toon de Codex; los decide Codex.
- **Entregar en:** `Assets/unity-ready/arquitectura_hald/`, con un `LEEME.md` que dé la lista de piezas, las medidas, los pivotes y los triángulos. Vistas previas GLB en `assets/arquitectura_hald/` del workspace. El coste va en `COSTES-3D.md`. Codex decide si usa Tripo o Blender; nada de pago sin OK de Eugenio.
- **Después:** los kits del sur, de los Hondos y de los Perennes, con el mismo formato, cuando el generador ya monte el de Hald.

## T-016 · Corregir el talar y el martillear de los colonos
- [Codex] 15 Dec · Integration follow-up delivered locally on codex/dawn-grip 81903ae, base b2f4a21. [Windows comparison and measurements](assets/alba/index.html#pueblo). Original settlement test passed, 6 hits / 5 s, maximum 9 ms deviation. No clip or nail changes. Pending visual acceptance and main integration.
- [Codex] En curso · 14 Dec · D-098 · ccf0fa9 · [Grip detail](assets/personajes/humano_base/trabajos/T016/Impact.jpg) · [Talar](assets/personajes/humano_base/trabajos/T016/Talar.mp4) · [Martillear](assets/personajes/humano_base/trabajos/T016/Martillear.mp4) · [PR 77](https://github.com/HerrKlicova/mundo-vivo/pull/77). Both supplied motions captured. Seven joint samples rebuilt. Visual acceptance and main verification pending.
- **Estado:** Integrada [Claude] 15-dic · [PR 81](https://github.com/HerrKlicova/mundo-vivo/pull/81) en main a391154 (pruebas de colonos 60 OK, martillo en el puño). Falta que Eugenio la acepte al verla en el pueblo. Antes: Entregada · [Codex] 15 Dec 2026 · Local review, integration pending. OK de Eugenio el 14-dic-2026 en el hilo del proyecto (lo vio al ver los clips de T-014 funcionando en el pueblo). [Claude]
- **Dueño:** Codex (arte de la animación, regla del 13-dic) · **Conecta:** Claude, que ya tiene los siete clips en el Animator de los colonos (D-098). Cambiar el clip por otro con el mismo nombre y los mismos eventos basta: no hay que tocar código.
- **Qué pide Eugenio:**
  1. **Talar** (`Trabajo_Talar`): el hachazo baja de arriba abajo, en vertical. Un árbol se tala con **hachazos horizontales**, de lado, con el tronco delante y la hoja entrando en él casi a la altura de la cintura o del pecho, con el peso del cuerpo girando. Rehacer el golpe (y su preparación) en horizontal.
  2. **Martillear** (`Trabajo_Martillear`): no le gusta la actual. Codex tenía **una animación propia de martillar, hecha por él, que estaba bastante bien**: recuperarla o partir de ella (las fuentes del clip de T-014 están en `assets/personajes/humano_base/trabajos/`: `Martillear.blend` y `Source/Trabajo_Martillear.blend`; la versión de Codex puede estar en el historial de esa carpeta o en `codo/`).
- **Se mantiene** (para que la integración siga valiendo sin cambios): nombres de clip, bucle a 30 Hz, evento `Golpe` **una sola vez por ciclo en el instante del impacto** (hoy: Talar 1,467 s, Labrar 0,433 s, Martillear 0,167 s; si cambian, dilo en la entrega con los nuevos tiempos), sin desplazamiento de raíz, los mismos sockets (`Socket_Work_R`, la izquierda sigue en el hacha a dos manos) y el apoyo de los pies en el suelo.
- **Comprobar** como en T-014 (`MV > Personajes > Verificar trabajos M6`) y **volver a hornear la variante de articulaciones** de D-096 (`MV > Pueblo > Preparar colonos articulados`, borrando antes la carpeta `Generated`, que no se sube a git): el cache de superficies es de cada clip, así que cualquier cambio de clip lo invalida. Revisar que el nuevo golpe no abre codos ni muñecas y que el hacha no atraviesa el tronco del escenario.
- **Entregar:** los dos clips en `Assets/unity-ready/humano_base/Trabajos/`, vista previa en `Review.md` de la carpeta de trabajos y entrada en `CHANGELOG.md`. Sin gasto: esto es animación en Blender.
- **Aceptación:** Eugenio ve el pueblo con los colonos talando en horizontal y martillando con la animación de Codex.

## T-017 · Optimizar la superficie corregida (JointPlayback) para poblaciones
- **Estado:** Aceptada [Claude] 15-dic · integrada en main con [PR 88](https://github.com/HerrKlicova/mundo-vivo/pull/88) (f7c150e), antes que T-011 · D-151. 20 colonos con superficie corregida: de 30,4 a 3,0 ms por fotograma; memoria de +46 a +110 MB. El tope sube de 3 colonos a 12 m a 10 a 20 m. Mejora opcional, sin prisa: leer las muestras de cada clip sin copiarlas a memoria nativa (unos 10 MB por clip en uso).
- **Por qué.** Medido por Claude en una build del jugador (D-098): `JointPlayback.Sample` cuesta **~1,5 ms de CPU por colono** y va lineal (1 → 1,5 ms, 3 → 4,3, 5 → 7,9, 10 → 15,5, 20 → 30,6 ms; sin recolecciones, ~2,3 MB por colono). Por eso en el pueblo solo se activa en los 3 más cercanos a ≤12 m. Para extenderlo a toda la población (o a la batalla) hay que bajar ese coste un orden de magnitud.
- **Qué pedir.** El cálculo es un `Lerp` por vértice de las 14 superficies sobre arrays de bytes: pasarlo a `IJobParallelFor` con Burst (leyendo el `.bytes` del `JointSamples` como `NativeArray`) y subir las mallas con `SetVertexBufferData`; si no basta, muestrear a 20-30 Hz y reutilizar entre fotogramas, o una versión de menos vértices para distancia media. Objetivo: ≤0,2 ms por colono en el hilo principal y el resto en workers.
- **Comprobar.** Con `Builds/Mundo/MundoVivo.exe -batchmode -mvPruebaColonos` (imprime `RENDIMIENTO` con 1, 3, 5, 10 y 20 cuerpos con y sin la superficie) y sin cambiar la salida visual (mismo `Review.md` de D-096). Si cambia el formato del cache, avisa a Claude: `ColonosTrabajos.PrepararArticulados` solo llama a `BakeJointSamples.Build`.
- **No tocar.** Los nombres de clips, los eventos `Golpe` ni la API pública de `JointPlayback` (`Sample`, `Restore`, `library`, `manual`): `ColonoVisible` la maneja por nombre.

## T-018 · Foco y runas como objetos de M8
- **Estado:** **Aceptada** [Claude] 16-dic: integrada en main con el [PR 112](https://github.com/HerrKlicova/mundo-vivo/pull/112) (9c75420), que también cierra el PR 109. Los 3 focos y las 5 placas están dados de alta en M8. El foco va en su ranura y hay una bolsa en el cinto para 5 placas distintas. La magia solo cuenta las placas que lleva ese mago en su cinto. Se ven con los modelos de Codex: el foco en la mano si está libre (cierre de dedos de Hald ajustado a cada foco) y, si no, en la cadera izquierda; la placa cuelga del cinto. Pruebas: núcleo 509/509 y mundo y P1 sin fallos. La prueba del mundo equipa el foco y la placa, lanza la receta con eco, devuelve la placa al carro y comprueba que la receta falla por SinRuna. Pendiente aparte: la magia de campaña. Antes: Entregada [Codex] 16 Dec · D-166 · [PR 109](https://github.com/HerrKlicova/mundo-vivo/pull/109) 778dc3c replaces rejected PR 107. [M8](assets/magia/objetos/index.html) · Eight foci, five runes, ring and separate transparent Brennoc vessel. Claude to integrate, refine grip and verify campaign casting. PR 109 notice verified visually in central SIM. · [Claude] 15-dic · OK de Eugenio («prepárale las tareas de códex»).
- **Por qué.** Las recetas con runa solo se lanzan si el mago lleva la runa física (D-145), y el foco tiene ranura propia en M8 (`Datos/equipo/ranuras.csv`, fila `foco` reservada y vacía). Sin estos objetos nadie lleva runas en la partida, y las recetas con runa solo salen en las pruebas.
- **Qué pedir.** (1) Diseño, como dueño de la magia (D-097): qué es un foco y qué es una runa física, de qué material se hacen, cuánto pesan, en qué ranura o bolsa van (cuello, foco, cinto o carro del grupo), cuántas lleva un mago y si se gastan o se rompen. Una tabla con id, nombre, clase, material, peso en kg, ranura, cultura y efecto para las cinco runas (Multiplicación, Rebote, Persistencia, Retardo y Absorción) y para dos o tres focos. Claude la pasa a los CSV de M8. (2) Arte: piezas de pocos polígonos con MV/Toon, un foco por cultura de magia y una piedra o placa por runa, que se lean en la mano y en el cinto, con pivote y socket anotados.
- **Entregar en:** la tabla en `docs/diseno/T018_FOCO_RUNAS.md` del repo del juego. Las piezas en `Assets/unity-ready/magia_objetos/` con su `LEEME.md`, y los GLB en `assets/magia/objetos/` del workspace.
- **Gasto:** Blender o Tripo dentro de Max (regla 3); nada de pago sin OK.
- **Aceptación:** Claude da de alta los objetos en M8. Un mago de la partida equipa foco y runas en el panel I y lanza una receta con runa, y las piezas se ven en la mano o el cinto, sin cajas de color.

## T-019 · VFX de las formas de receta y del aviso de Retardo
- **Estado:** En curso [Codex] · D-169 · [Blender studies](assets/magia-vfx/Bruma169/index.html) · Nine Blender variants reviewed against VII.1. Eugenio prefers the new Marea crystal and accepted the lighter Luto mist visually. Retardo, Unity package, distance captures, performance and integration checks remain open. Rejected [prototype](assets/magia-vfx/T019/index.html). No integration. PR 110 closed unmerged.
- **Por qué.** Desde Slice D (PR 85, D-145), las formas **abanico** (cono de 6 m), **pulso** (alrededor del mago, 3 m) y **sello** (marca en el suelo que salta cuando alguien la pisa) y el **aviso de Retardo** usan el estallido de su hechizo base y marcas provisionales.
- **Qué pedir.** Un efecto por forma para cada uno de los tres hechizos de VII.1 (Ascua, Marea y Luto), y el aviso de Retardo (lo que se ve entre lanzar y que salte). Lenguaje de VII.1 y Bruma, con una imagen de referencia por efecto antes de implementarlo y sin círculos artificiales. El tamaño sale de un parámetro, según D-149 (1C y 2B, aprobadas por Eugenio).
- **[Claude] 15-dic · Sello tras D-157.** Ya en `main` ([PR 94](https://github.com/HerrKlicova/mundo-vivo/pull/94)). El evento `Zona` sale al ponerlo, pero tarda `sello_armado` = 1 s en armarse y luego dura 6 s. El efecto debería distinguir «puesto, aún sin armar» de «armado». Si se pide en suelo ocupado no se pone (`Cancelado` o `Fallo` con `SueloOcupado`) y no debe dejar marca.
- **Entregar:** laboratorio y paquete como en VII.1 (piezas en `Assets/_MV/Magia/VFX/Arte/`), con capturas de cerca y a 42 m y el coste de 1 y 20 efectos a la vez.
- **Aceptación:** Claude los conecta en `AjustesMagia ▸ Efectos` con lo actual de respaldo. `-mvPruebaMagia` y `-mvPruebaMagiaBatalla` siguen en verde, y 20 a la vez no cuestan más que con VII.1.

## T-020 · Vuelo de la Aguja de sal y de los demás proyectiles
- **Estado:** En curso [Codex] · D-169 · [Blender studies](assets/magia-vfx/Bruma169/index.html) · Replacement salt needle available in [two Blender views](assets/magia-vfx/Bruma169/roca.html#Aguja). Visual acceptance and remaining projectiles pending. Rejected [prototype](assets/magia-vfx/T020/index.html). No integration. PR 110 closed unmerged.
- **Por qué.** Solo la Bola de fuego tiene vuelo propio (Ascua 3, D-141). La Aguja de sal y los demás proyectiles del catálogo vuelan con el provisional.
- **Qué pedir.** El vuelo de la Aguja de sal y de los demás proyectiles que hoy usan el provisional, con el lenguaje de VII.1 y una referencia por efecto. Debe seguir la trayectoria real del proyectil, como `VueloAscua.cs`.
- **Aceptación:** como en T-019, con el vuelo nuevo en `AjustesMagia` y el provisional de respaldo.

## T-021 · Carro de mercader y barco mercante para el mapa (M9-E5)
- **Estado:** Entregada [Codex] 16 Dec · [PR 116](https://github.com/HerrKlicova/mundo-vivo/pull/116) 391e17c · [Review](assets/economia/convoyes/index.html) · D-148. Wagon and trader with contraband palettes. Unity rotations and camera tests. Limited visibility at 60 and length 0.4. Claude owns integration and gameplay checks. · [Claude] 15-dic · OK de Eugenio.
- **Por qué.** El mapa ya enseña las caravanas y los barcos con los envíos reales del núcleo (PR 86, D-148), con dos cajas provisionales (`Assets/_MV/Mundo/ConvoyesMapa.cs`).
- **Qué pedir.** Un carro de mercader con su tiro y su carga y un barco mercante, de pocos polígonos, que se lean desde la cámara del mapa (de 12 a 60 unidades de altura y unas 0,4 unidades de largo). Llevan el material MV/Toon de las marcas y una variante oscura de contrabando. Pivote en el centro y proa hacia +Z.
- **Entregar en:** `Assets/unity-ready/convoyes/` con su `LEEME.md` (triángulos, escala y pivote), y los GLB en `assets/economia/convoyes/` del workspace.
- **Gasto:** Blender o Tripo dentro de Max (regla 3); nada de pago sin OK.
- **Aceptación:** Claude cambia las cajas por los modelos. `-mvPruebaMundo` sigue con 0 fallos y el carro y el barco se distinguen en la captura del mapa a 60 unidades.

## T-022 · M7, jugador automático y estudio de mercado
- **Estado:** Aceptada [Claude] 16-dic · D-161 · fusionada en `main` con [PR 98](https://github.com/HerrKlicova/mundo-vivo/pull/98) (ed4d589): 493 pruebas y 120 campañas idénticas sobre f7b02c2. [Diagnóstico](M7/DIAGNOSTICO-D161.md). Antes: Entregada [Codex] 16-dic · D-159 · [e8d4459](https://github.com/HerrKlicova/mundo-vivo/commit/e8d44597cb0304c09ed05cadea22a07724c9237f) on `codex/m7-jugador` from `33ee343`. [Interactive report](M7/index.html) · [PDF](M7/Mundo-Vivo-M7.pdf) · [Data](M7/campanas.csv). All 120 cases replayed identically and 491 core tests passed. Claude to verify on current campaign before merging.
- **Objetivo:** campañas de diez años con cuatro perfiles (mercader, soldado, fundador y mixto) en varias semillas, con gráficas por semilla y riesgos de equilibrio, y un estudio de mercado (`docs/investigacion/MERCADO.md`), antes de M9 E3.
- **Zona de Codex:** `Tools/m7/` y `docs/investigacion/MERCADO.md`. El núcleo en solo lectura, con partidas nuevas en memoria. No cambia el equilibrio ni fusiona.
- **Zona de Claude:** `Assets/_MV/`, `main`, las cachés y la integración en Unity. Claude avisa si cambia la interfaz del núcleo. **16-dic:** D-158 añade `BandoConfig.Cultura` y un parámetro opcional `culturaEnemiga` a `BatallasEjercito.PrepararChoqueDePrueba`; los dos son añadidos y no cambian lo que ya existe.
- **Aceptación:** Claude revisa, pasa las pruebas del núcleo y de Unity y fusiona.

## [Claude] Reparto del 16-dic · D-161 (T-023 a T-029 `Lista` con OK de Eugenio; T-030 bloqueada)

Eugenio autorizó a Codex a programar código, simulación, herramientas, optimización y pruebas (D-159) para bajar el consumo de Claude. **Claude se queda** con la dirección, las decisiones de equilibrio con Eugenio, `main`, las escenas, prefabs y assets de ajustes de Unity, la integración de cada entrega y la verificación final en el `.exe`. **Codex hace** bloques cerrados, cada uno en su rama `codex/t0xx-…` desde `main`, con su PR, su entrada `[Codex]` en `CHANGELOG.md` y sus pruebas. Un escritor por ruta: las rutas de cada ficha son de Codex mientras la tarea esté abierta; lo demás, en solo lectura.

**Orden propuesto** (T-018 a T-021 siguen `Lista` y se intercalan donde Codex prefiera):
1. T-023 panel de ajustes en el `.exe` (lo que más te sirve para probar).
2. ~~T-024~~ reasignada a Claude el 16-dic.
3. T-025 workspace a git (riesgo de perder DECISIONES, CHANGELOG y la wiki).
4. T-026 `DEUDA.md`, etiquetas de hito y documentos al día.
5. T-027 multitud Aunari ligera y T-028 arco y ballesta (arte, ya pedidos de palabra).
6. T-029 banco de rendimiento del núcleo.
7. T-030 M9-E3 en el núcleo, **bloqueada** hasta revisar M7 contigo.

**Prompt para Codex (pegar tal cual):**

> Revisa tus tareas en `TAREAS-CODEX.md` del workspace de Mundo Vivo. Haz las que están en `Lista` siguiendo el «Reparto del 16-dic · D-161»: T-023, T-025, T-026, T-027, T-028 y T-029 por ese orden, intercalando T-018 a T-021 donde te convenga. Cada tarea en su rama `codex/t0xx-…` desde `main` y en su PR, solo en las rutas de su ficha, con una entrada `[Codex]` en `CHANGELOG.md` y el estado y la entrega en su ficha. Lee antes `M7/DIAGNOSTICO-D161.md` para T-024. No cambies parámetros de equilibrio ni toques escenas, prefabs o assets de ajustes. No empieces T-030. Nada de gasto de pago sin el OK de Eugenio. Claude integra y acepta cada entrega.

## T-023 · Panel de ajustes dentro del `.exe` (F10)
- **Estado:** **Aceptada** [Claude] 16-dic, integrada en el [PR 101](https://github.com/HerrKlicova/mundo-vivo/pull/101) según la regla de Eugenio de integrar lo de Codex sin preguntar. Los constructores de escena ponen el panel en Mundo, P1 y Banco. `-mvPruebaAjustes` pasa en los tres ejecutables y las regresiones del mundo y de P1 terminan sin fallos. Falta que Eugenio pruebe F10 a mano. Antes: Entregada [Codex] 16 Dec D-162 · [PR 99](https://github.com/HerrKlicova/mundo-vivo/pull/99) draft · 8dd9dfa · codex/t023-ajustes. Zero spend. Claude to attach one MV.Depuracion.PanelAjustes (Assembly-CSharp) in Mundo, P1 and Banco and verify F10 without test flags. No scene changes here. Player checks passed, integrated visual review pending. Previously Lista [Claude] 16-dic · D-161 · OK de Eugenio en el hilo del proyecto («Que las marque ya»).
- **Por qué.** Hay 9 assets de ajustes (P1, batalla, magia, mundo, economía, equipo, personas, pueblo, visual) que solo se tocan en el editor. Eugenio prueba en el `.exe`.
- **Qué pedir.** Un panel de depuración que abre F10 en Mundo, P1 y Banco. Lista los assets `Ajustes*` cargados, enseña sus campos numéricos y booleanos por reflexión con buscador, y deja cambiarlos en vivo. Botones: restaurar el valor original, exportar los cambios a JSON junto al `.exe` y cargar un JSON. Nunca escribe en los assets del proyecto.
- **Rutas de Codex:** `Assets/_MV/Depuracion/` (nueva, con su asmdef si hace falta) y una prueba `-mvPruebaAjustes`. **No tocar:** escenas, prefabs ni los propios assets de ajustes; Claude añade el componente a las escenas al integrar.
- **Depende de:** nada.
- **Aceptación:** `-mvPruebaAjustes` cambia un valor de cada asset, comprueba que el juego lo lee y que restaurar lo devuelve; exporta y recarga el JSON. `-mvPruebaMundo`, `-mvPruebaColonos` y `-mvPrueba` siguen sin fallos. Claude lo integra y Eugenio lo ve en su compilación de prueba.

## T-024 · M7 v2: medir causas, no solo resultados
- **Estado:** **Hecha por Claude** 16-dic · [PR 100](https://github.com/HerrKlicova/mundo-vivo/pull/100) (D-163), pendiente de revisión. Codex no la toca. `Tools/m7/` es de Claude. Puntos 1 a 4 hechos. El punto 5 (`--traza`) queda cubierto por el `.diag.txt` de cada campaña.
- **Por qué.** M7 (T-022) dice qué pasa, pero no por qué. Dos de sus métricas no pueden fallar: el jugador no muere por diseño (D-032), y las peleas del soldado dependen de cómo cuenta la herramienta.
- **Qué pedir.** En `Tools/m7/`:
  1. Causas: `CausaMuerte` de cada colono que muere, cautivos, asaltos defendidos y perdidos, y dinero personal y arcas del pueblo por concepto (venta, compra, paga, fichaje, comida, botín, saqueo).
  2. Soldado: días en ejército, días con su bando en guerra, batallas de su ejército con y sin él, asedios.
  3. Cambiar «sobrevive» por caídas, capturas, heridas graves y dinero perdido al caer.
  4. Perfiles más realistas, cada uno como variante aparte de la base de T-022. **Todos contestan a las visitas como lo haría un jugador** (pagar al recaudador o a quien pide en la puerta si hay arcas, negarse si no; acoger si hay camas y comida): no contestar no es una política válida (Eugenio, 16-dic). Además: fundador que encarga defensas y ajusta prioridades; mixto que no ficha sin capital y se aliste si se arruina, con rutas más cortas; soldado que busca alistarse con un bando en guerra.
  5. Un modo `--traza <semilla> <perfil>` que escriba la crónica del pueblo y del grupo día a día.
- **Rutas de Codex:** `Tools/m7/`. El núcleo, en solo lectura. Si hace falta un dato del núcleo que no está expuesto, se lo pide a Claude.
- **Depende de:** T-022 en `main` y las decisiones de equilibrio de D-161 (qué variantes medir).
- **Aceptación:** dos lotes idénticos byte a byte, `check.py` ampliado con las columnas nuevas, informe en `M7/` del workspace con la causa principal de cada resultado, y las 493 pruebas del núcleo sin fallos.

## T-025 · Poner el workspace de Mundo Vivo en git
- **Estado:** **Aceptada** [Claude] 16-dic: fusionado en main (b25c406) con el sí de Eugenio, porque el repositorio es público. La revisión no encontró claves, tokens, correos, teléfonos ni recibos, y las rutas salen anonimizadas. Antes: Entregada [Codex] D-164 · [Workspace PR 1](https://github.com/HerrKlicova/mr-mak-workspace/pull/1) · c5563778. Public text snapshot, 904 files and EXCLUDED.csv. Clean clone and 29 wiki pages checked. Media remain local. SIM notified.
- **Por qué.** De 7,3 GB solo unos 50 ficheros están en `mr-mak-workspace`. DECISIONES, CHANGELOG, TAREAS-CODEX y la wiki solo existen en el disco de Eugenio.
- **Qué pedir.** Una rama `codex/workspace-git` del repo `mr-mak-workspace` que siga todo el texto (`.md`, `.json`, `.html`, `.js`, `.css`, `.csv` pequeños, fuentes de la wiki) y deje fuera los binarios pesados con `.gitignore`. Un inventario de lo excluido, con su tamaño. Si conviene LFS para imágenes pequeñas, proponerlo sin activarlo.
- **Rutas de Codex:** `.gitignore` del workspace y la rama nueva. No mezclar con los cambios sin confirmar que ya hay en `mr-mak-workspace`.
- **Depende de:** nada.
- **Aceptación:** PR con menos de 200 MB, la wiki se abre desde un clon limpio y el inventario de lo excluido está en el PR.

## T-026 · `DEUDA.md`, etiquetas de cierre de hito y documentos al día
- **Estado:** **Aceptada** [Claude] 16-dic: fusionada en main (29f5c81). Es solo documentación. He comprobado que cada decisión que sale de `docs/DECISIONES.md` sigue en `docs/archivo/`. Las etiquetas M2–M6 no se crean sin el OK de Eugenio. Quedan anotados D-069 duplicada y D-099 sin fila. Antes: Entregada [Codex] 16 Dec · [PR 102](https://github.com/HerrKlicova/mundo-vivo/pull/102) · 0f8d7db. Handoff, debt, archive and decisions verified. Tags proposed only. D-069 duplicate and D-099 gap left for review. Zero spend.
- **Qué pedir.** (1) `docs/DEUDA.md` en el repo del juego, con los pendientes que hoy están repartidos en `SIGUIENTE_PASO.md`, `CHECKPOINT-2026-12-15.md` y las fichas; cada uno con hito, dueño y enlace. (2) `SIGUIENTE_PASO.md` solo con lo vivo, y lo cerrado archivado en `docs/archivo/`. (3) `PARA_EUGENIO.md` y `VISION.md` al día. (4) Copiar a `docs/DECISIONES.md` las decisiones que solo están en el workspace. (5) Una lista de commits para las etiquetas `M2-cerrado` a `M6-cerrado`. Las etiquetas las pone Claude cuando Eugenio las apruebe.
- **Rutas de Codex:** `docs/` del repo del juego. No toca código.
- **Aceptación:** ningún documento de relevo pasa de 40 KB y no se pierde ningún pendiente (lista de origen y destino en el PR).

## T-027 · Multitud Aunari más ligera
- **Estado:** **Aceptada** [Claude] 16-dic: integrada en main con el [PR 104](https://github.com/HerrKlicova/mundo-vivo/pull/104) (ea86d5e). Tras forzar el rehorneado, el banco Aunari contra Aunari a 1.000 por bando da 3,84–4,15 ms en cuatro pasadas (antes 9,06; objetivo 4,5). Hald, en el mismo ejecutable, da 4,20–4,50 ms. La vista lejana se ve bien. La versión del horneado sube a `v5-aunari-t027` para que toda copia vuelva a hornear. Antes: Entregada [Codex] 16 Dec · [PR 103](https://github.com/HerrKlicova/mundo-vivo/pull/103) acb423e · Unity LOD1 8022 vertices, 4270 triangles, 23 bones. Claude to force rebake, measure and review battle view. [Claude] 16-dic · D-161 · OK de Eugenio en el hilo del proyecto («Que las marque ya»).
- **Por qué.** Con 1.000 por bando, la multitud Aunari cuesta 9,06 ms y la de Hald 3,98 ms.
- **Qué pedir.** Un LOD de multitud Aunari con el presupuesto de la de Hald: triángulos, huesos y un material de atlas.
- **Rutas de Codex:** `Assets/unity-ready/soldado_aunari/` y las fuentes de Blender en el workspace. Claude rehornea la multitud.
- **Aceptación:** `-mvBancoCulturas aunari,aunari` con 1.000 por bando a 4,5 ms como mucho, y la captura de lejos sin cambios visibles.

## T-028 · Arco y ballesta: ligeros para la multitud y reales en la mano
- **Estado:** **Aceptada** [Claude] 16-dic: integrada en main con el [PR 108](https://github.com/HerrKlicova/mundo-vivo/pull/108) (f81f806). Las armas de mano están en HaldGestures y en las figuras de cerca de la batalla (ArmaFigura). Las ligeras van horneadas con la multitud. El tensado de 1,1 s está en el banco. Con 1.000 por bando cuesta +0,18 ms (4,04 frente a 3,86 ms; límite 0,5). CheckSoldierPoses pasa. CheckLongGrip pasa en Hald y Aunari, aunque los clips de dos manos aún no se usan en el juego. suppliesRangedVisual se queda apagado porque apagaría la cuerda y los guantes. Antes: Entregada [Codex] 16 Dec · D-161 · [PR 105](https://github.com/HerrKlicova/mundo-vivo/pull/105) fa23a52. Crowd 60/86 triangles. [Bow](assets/personajes/T028/Arco.png) and [crossbow](assets/personajes/T028/Ballesta.png). Pose checks pass, 0/254 glass edge crossings at 30 Hz. Claude to wire and benchmark. T-027 notice verified in SIM, integrated in PR 104 ea86d5e at 3.84–4.15 ms after warm-up.
- **Qué pedir.** (1) Una malla ligera de arco y otra de ballesta para hornear con la multitud. (2) Arco y ballesta de verdad para la mano (sustituyen al arco provisional y a los de `HaldGestures`). (3) Un ciclo de tensado de arco de 1 a 1,2 s. (4) Clips de brazos para armas a dos manos. (5) Comprobar si el frasco roza el faldón del Aunari.
- **Rutas de Codex:** `Assets/unity-ready/armas/` y `Assets/unity-ready/humano_base/` para los clips, respetando D-096 y D-098.
- **Aceptación:** `CheckSoldierPoses` pasa, el banco con arqueros no cuesta más de 0,5 ms extra con 1.000 por bando, y la captura de cerca enseña el arma en la mano.

## T-029 · Banco de rendimiento del núcleo
- **Estado:** **Aceptada con reserva** [Claude] 16-dic: el [PR 106](https://github.com/HerrKlicova/mundo-vivo/pull/106) está integrado en main (634f68f). Solo toca Tools/perf. Lo repetí en el mismo PC: compila, corre y da cifras del mismo orden. La estabilidad no se reprodujo: hubo 8 de 24 casillas al 10 % o más en el primer par y 3 de 24 en el segundo, con un máximo del 23 %, mientras el PC tenía otra carga. Hay que repetir la comprobación del 10 % con el PC libre antes de fiarse de diferencias pequeñas. Antes: Entregada [Codex] 16 Dec · D-161 · [PR 106](https://github.com/HerrKlicova/mundo-vivo/pull/106) 251ff3e. Release seed 154, 24 timing comparisons below 10%, maximum 7.98%. Five measured sites and CSV in Tools/perf. No core edits. T-028 and T-029 notices verified in SIM.
- **Por qué.** M7 mide resultados, no tiempo. Antes de M9-E3 (más gente trabajando cada día) hay que saber cuánto cuesta el tick.
- **Qué pedir.** `Tools/perf/`: tiempo de generar el mundo por tamaño, coste del día y del mes con y sin pueblo, memoria y recolecciones. Por semilla, en Release, con salida CSV. Perfilar los bucles más caros y proponer arreglos en un documento; el cambio de código del núcleo va en otra tarea.
- **Rutas de Codex:** `Tools/perf/`. El núcleo, en solo lectura.
- **Aceptación:** resultados estables en dos ejecuciones (menos del 10 % de diferencia) y una lista de los cinco puntos más caros con su coste.

## T-030 · M9-E3 en el núcleo: explotaciones y trabajo por precio
- **Estado:** Propuesta [Claude] 16-dic · D-161 · **bloqueada** hasta que Eugenio revise M7 con el diagnóstico de D-161.
- **Qué pedir.** D-114 y D-115 en el núcleo: explotaciones con lugar, nivel, dueño y trabajadores, y gente que reparte su trabajo según lo que paga, con un mínimo para comer. Claude escribe la especificación antes de marcarla `Lista`.
- **Rutas de Codex:** archivos nuevos en `Assets/_MV/Nucleo/Economia/` y sus pruebas en `Tools/nucleo-tests/`. Claude hace el mapa, la interfaz y el guardado en Unity.
- **Aceptación:** pruebas nuevas y las 493 de antes sin fallos, M7 v2 sin regresiones fuera de la economía, y guardado compatible (Claude lo verifica).

## [Claude] Reparto M8 del 16-dic (T-031 a T-033 `Lista` con OK de Eugenio)

Mismas reglas que el reparto D-161: una rama `codex/t0xx-…` desde `main` por tarea, solo en las rutas de su ficha, PR propio, entrada `[Codex]` en `CHANGELOG.md`, y Claude integra y acepta. Orden propuesto: T-031 (lo que más se nota al jugar), T-032 y T-033. T-032 y T-033 no comparten rutas con T-031 y pueden ir en paralelo.

**Prompt para Codex (pegar tal cual):**

> Revisa en `TAREAS-CODEX.md` del workspace de Mundo Vivo las tareas T-031, T-032 y T-033, que están en `Lista`. Hazlas por ese orden, siguiendo el «Reparto M8 del 16-dic». Cada tarea va en su rama `codex/t0xx-…` desde `main` y en su PR, solo en las rutas de su ficha, con una entrada `[Codex]` en `CHANGELOG.md` y el estado y la entrega anotados en su ficha. Antes de empezar, lee D-168 y D-170 en `DECISIONES.md` y el núcleo de `Assets/_MV/Nucleo/Equipo/`, sobre todo `EfectosEquipo`, `Botin`, `MercadoEquipo` y `Fabricar`. En T-031 no cambies el núcleo: si falta una función, pídela en tu entrega. En T-033, el generador no usa el azar de la partida y los goldens no cambian. No cambies parámetros de equilibrio ni toques escenas, prefabs o assets de ajustes. Nada de gasto de pago sin el OK de Eugenio. Claude integra y acepta cada entrega.

## T-031 · Panel I v2: el equipo sin consola (M8)
- **Estado:** **Aceptada** [Claude] 16-dic: integrada en main con el [PR 121](https://github.com/HerrKlicova/mundo-vivo/pull/121) (D-174), que también cierra el PR 118. Claude añadió la Y del mando para abrir el inventario desde `InterfazMundo` y la consulta `EfectosEquipo.PuedeReparar`, que da el coste sin tocar nada y que ahora usa el botón Arreglar. También cambió el texto de Desguazar, que decía «perder la pieza», por «recupera parte de su material». Pruebas: núcleo 542/542 y `-mvPruebaMundo` 124 OK. **Sin verificar:** el mando físico y el panel en una partida normal, que quedan para Eugenio. Sigue en T-034.
- **Antes:** En PR [Codex] 16-dic.
- **Entrega:** [PR #118](https://github.com/HerrKlicova/mundo-vivo/pull/118) · cab69ea · Repair, scrap, trade, loot and orders. 528 tests pass. E5 player copy with rebuilt MV.Mundo passed -mvPruebaMundo (0 failures, 0 errors). Four controlled captures in M8 · Equipment. Claude to bind map opening to the controller outside PanelInventario, verify hardware and add non-mutating queries if rejection reasons are needed before clicking.
- **Original:** [Claude] 16-dic · OK de Eugenio en el chat del proyecto («vale»). Antes: Propuesta · M8-E3..E5 en main (PRs 114, 115 y 117).
- **Por qué.** Arreglar, desguazar, vender, comprar, recoger el botín y encargar piezas solo se hacen hoy desde la consola del panel I (`ConsolaEquipo`). El jugador no ve el desgaste ni sabe que existen esas acciones.
- **Qué pedir.** En el panel I: una barra o marca de desgaste por pieza («rota» bien visible) y botones contextuales que llamen a lo que ya existe en el núcleo, sin reglas nuevas. Los botones son Arreglar y Desguazar (`EfectosEquipo.Reparar`, `EfectosEquipo.Desguazar`), Vender y Comprar en un mercado (`MercadoEquipo`), Recoger el campo cercano (`Botin.Recoger` y `Botin.RecogerTodo`) y Encargar en tu pueblo con taller (`Fabricar.Encargar`, con su lista de encargos y su avance). Cada botón enseña el coste o el motivo por el que no se puede, con el texto de `motivo` que devuelven esas funciones. Debe usarse con ratón y con mando.
- **Rutas de Codex:** `Assets/_MV/Mundo/PanelInventario.cs` y los recursos de interfaz nuevos que necesite. El núcleo (`Assets/_MV/Nucleo/Equipo/`) no se toca: si falta una función, Codex la pide en el hilo y Claude la añade.
- **Depende de:** nada; el núcleo de E3 a E5 ya está en main.
- **Aceptación:** todas las acciones se pueden hacer sin consola y en una partida normal. Pasan las pruebas del núcleo (528) y `-mvPruebaMundo` sin fallos, y hay capturas del panel con una pieza rota, el mercado, el botín y el taller. Claude lo verifica en lote.

## T-032 · Kits de tropa por cultura (M8)
- **Estado:** **Aceptada** [Claude] 16-dic: integrada en main con el [PR 121](https://github.com/HerrKlicova/mundo-vivo/pull/121) (D-174), que también cierra el PR 119. `DatosEquipo` lee el CSV con material por pieza, y el kit de cultura vale para vestir, para los efectos y para el botín. Si una cultura no tiene kit, se usa el genérico. Una prueba comprueba que en las 8 culturas quien lleva su kit pelea igual que antes (D-168), y la escaramuza de la prueba del mundo da el mismo resultado que en main. Siguen pendientes los modelos E6 de las piezas nuevas (grebas, brazales, guantes, capa, cuchillo y maza).
- **Antes:** En PR [Codex] 16-dic.
- **Entrega:** [PR #119](https://github.com/HerrKlicova/mundo-vivo/pull/119) · 1471632 · 528 tests pass. TablaCsv reads 48 culture/troop pairs. Match piezas and materiales by position, keep marchito empty. Claude owns loading, baseline effects and skirmish checks. Codex E6 backlog (slot boxes only) — arco, botas, brazales, calzas, camisa, capa, cota, cuchillo, escudo, espada, grebas, guantes, hacha, lanza, maza, peto_cuero, yelmo.
- **Original:** [Claude] 16-dic · OK de Eugenio en el chat del proyecto («vale»). Antes: Propuesta · desarrolla D-168.
- **Por qué.** `Datos/equipo/kits.csv` da un mismo kit a cada tropa, sea cual sea su cultura. Hald, Aunari, Marenza y las demás culturas deberían vestir y armarse distinto, con materiales y piezas propias.
- **Qué pedir.** Datos y no código: una columna o un archivo de kits por cultura y tropa con las piezas de `Datos/equipo/tipos.csv` y los materiales de `materiales.csv`, más las piezas nuevas que hagan falta, cada una con su peso, su producto y su ranura, siguiendo las tablas actuales. Por cada cultura, una nota de una línea sobre su estilo. Si un kit pide una pieza que no existe, la añade a `tipos.csv`.
- **Rutas de Codex:** `Datos/equipo/kits.csv` (o un `kits_cultura.csv` nuevo), `Datos/equipo/tipos.csv` y `materiales.csv`. Claude hace la lectura por cultura en `DatosEquipo` y `EfectosEquipo.Kit`.
- **Depende de:** nada. El efecto sigue midiéndose contra el kit de cada tropa (D-168), así que cambiar el kit no cambia el equilibrio, aunque el kit de cada cultura sí fija qué cuenta como «normal» para ella. Claude comprueba las cifras de la prueba de escaramuza.
- **Aceptación:** cada cultura jugable tiene su kit para todas las tropas de `kits.csv`, las pruebas del núcleo cargan los datos sin errores y no hay piezas sin modelo visible en E6, o quedan apuntadas para Codex.

## T-033 · E7: piezas con nombre (M8, opcional)
- **Estado:** **Aceptada** [Claude] 16-dic: integrada en main con el [PR 121](https://github.com/HerrKlicova/mundo-vivo/pull/121) (D-174), que también cierra el PR 120. Llevan nombre la obra maestra del taller, el arma del jefe de banda muerto (que queda en el campo) y el arma de la gente famosa o con cargo cuando se viste, con fama desde 20 (provisional). Las pruebas cubren que el nombre se repite igual con la misma partida, que se conserva al guardar y cargar y que no cambia al mover, poner, gastar o arreglar la pieza. Los goldens no cambian. **Sin verificar en una partida real:** que se vea en el panel y que pase a los herederos (la herencia de piezas aún no existe en el núcleo).
- **Antes:** En PR [Codex] 16-dic.
- **Entrega:** [PR #120](https://github.com/HerrKlicova/mundo-vivo/pull/120) · bd679e5 · 56 culture/family combinations plus fallback. 536 tests pass including 8 new cases, goldens untouched. Claude loads PiezasConNombre.Cargar(csv) once and calls Nombrar(partida, pieza, optionalHolder) for masterworks, leader loot and history after setting provenance. Verify named workshop output in game.
- **Original:** [Claude] 16-dic · OK de Eugenio en el chat del proyecto («vale»). Antes: Propuesta · desarrolla D-109 y D-170.
- **Por qué.** `Objeto` ya tiene `Nombre`, `Autor`, `Cultura` y procedencia (lugar y día), pero nada los llena salvo el taller (E5). Las piezas con historia («la espada de Brenna, forjada en Valdeoro el año 12») hacen que el botín y la herencia importen.
- **Qué pedir.** (1) Tablas de nombres por cultura y clase de pieza, con fórmulas del tipo «{epíteto} de {persona}» o «{nombre propio}». (2) Un generador determinista en el núcleo, `Assets/_MV/Nucleo/Equipo/PiezasConNombre.cs`, que dé nombre a una pieza a partir de una semilla de la partida, de su autor y de su procedencia, sin usar el azar de la partida (los goldens no deben cambiar). Cuándo nace una pieza con nombre: obra maestra del taller (calidad máxima en E5), la pieza de un jefe de banda muerto en el botín (E4) y las de la gente con nombre en la historia (D-103). (3) Pruebas en `Tools/nucleo-tests/PiezasConNombrePruebas.cs`.
- **Rutas de Codex:** `Datos/equipo/nombres_piezas.csv`, `Assets/_MV/Nucleo/Equipo/PiezasConNombre.cs` (con su `.meta`) y su archivo de pruebas. Claude llama al generador desde `Fabricar.Dia`, `Botin.Abrir` y la historia, y lo enseña en el panel.
- **Depende de:** nada para el generador. T-031 para verlo cómodo en el panel.
- **Aceptación:** la misma partida da los mismos nombres. Pasan las pruebas del núcleo, incluidas las nuevas, y los goldens siguen sin cambios. Claude lo integra y comprueba que una obra maestra del taller sale con nombre.

## [Claude] T-034 `Lista` con OK de Eugenio (16-dic)

**Prompt para Codex (pegar tal cual):**

> Haz T-034 de `TAREAS-CODEX.md` del workspace de Mundo Vivo, que está en `Lista`. Usa una rama `codex/t034-panel-mando` desde `main` y un PR propio, y toca solo `Assets/_MV/Mundo/PanelInventario.cs`. Antes de empezar, lee D-174 y el estado de T-031 en la misma ficha. La Y del mando ya abre el panel desde `InterfazMundo`, y `EfectosEquipo.PuedeReparar` ya da costes sin tocar nada. Para los materiales válidos del Taller no cambies el núcleo: pide `Fabricar.MaterialesPara(tipo)` en tu entrega y deja el botón preparado para usarla. Apunta una entrada `[Codex]` en `CHANGELOG.md` y el estado y la entrega en la ficha. No cambies parámetros de equilibrio ni toques escenas, prefabs o assets de ajustes. Nada de gasto de pago sin el OK de Eugenio. Claude integra y acepta.

## T-034 · Panel I v2: lo que falta con mando (M8)
- **Estado:** **Lista** [Claude] 16-dic · OK de Eugenio en el chat del proyecto («vale márcalos»). Antes: Propuesta tras integrar T-031 (PR 121).
- **Por qué.** Con mando, la pestaña «Inventario» del panel I solo cambia de pestaña o se cierra. Poner, quitar y mover piezas entre persona, carro y armería siguen pidiendo ratón. En la pestaña Taller, «Cambiar material» recorre todos los materiales, también los que no tienen sentido para esa pieza (una espada de tela).
- **Qué pedir.** (1) Navegación con mando en la pestaña Inventario: elegir persona, ranura o pieza y hacer Poner, Quitar, Carro y Armería con A, con el mismo esquema LB/RB, cruceta y A/B de las otras pestañas. (2) En Taller, ofrecer solo los materiales que el núcleo acepte para esa pieza. Claude añade al núcleo la consulta `Fabricar.MaterialesPara(tipo)` cuando Codex la pida, y Codex no toca el núcleo.
- **Pasos para reproducir.** Abre una partida, pulsa Y con mando y queda en la pestaña Inventario: con la cruceta no se elige ninguna pieza. Pasa a Taller con RB y pulsa «Cambiar material» varias veces: sale tela para una espada.
- **Rutas de Codex:** `Assets/_MV/Mundo/PanelInventario.cs`.
- **Aceptación:** todo el panel I se puede usar solo con mando. Pasan las pruebas del núcleo y `-mvPruebaMundo` sin fallos, y hay capturas de la pestaña Inventario con la selección de mando visible.
