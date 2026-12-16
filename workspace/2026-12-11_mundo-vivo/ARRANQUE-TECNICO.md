# Arranque de un proyecto nuevo · sandbox de mundo vivo (nombre de trabajo: «MUNDO VIVO»)

Documento para copiar a la raíz del repo nuevo cuando exista. Escrito el 11-dic-2026 a partir de lo que funciona
(y lo que costó caro) en SUPERMARKET LIFE UNITY. **Solo planifica**: no crea repos, no programa, no arranca agentes.

**12 Dec 2026 · [Codex]** Read the [shared collaboration guide](COLLABORATION.md)
before setting up the game repository. It defines agent ownership, handoffs
and the author mark required on every commit. See [the current 3D pipeline](TECNICA.md).

Leyenda: ✅ comprobado en documentación oficial el 11-dic-2026 (con enlace) · ⚠️ sin verificar, comprobar antes de usar.

---

## 1. La idea y los objetivos

**Idea (de Eugenio).** Un sandbox de mundo vivo en Unity, inspirado en RimWorld, Dwarf Fortress, Kenshi y
Mount & Blade. Llevas a tu personaje en primera o tercera persona y puedes pasar a una **vista superior** (estilo
mapa de campaña de Mount & Blade) para viajar y para construir y gestionar tu asentamiento. El mundo se mueve
solo: asentamientos que crecen o caen, facciones con relaciones, guerras, caravanas y saqueadores.

**Objetivos del proyecto**
1. Una **simulación del mundo** que funcione sin el jugador y que se pueda probar sin abrir Unity.
2. Dos escalas jugables unidas: **escala local** (tu personaje, en 1.ª/3.ª persona) y **escala de mundo/colonia**
   (vista superior). Cambiar de una a otra es una pieza central, no un añadido.
3. Alcance de hombre solo + agentes: **pequeño primero**. Un prototipo vertical muy acotado antes de cualquier
   promesa de «mundo completo».
4. Que Eugenio pueda avanzar desde su PC Windows, desde su MacBook o desde la nube, sin perder trabajo.
5. Gastar poco: el equipo de agentes trabaja en versión ligera desde el día uno.

**Lo que NO es objetivo al inicio:** multijugador, mods, mundo infinito, combate con físicas complejas,
personajes con animación de calidad final, gráficos de nivel AAA.

---

## 2. Lo reutilizable de Supermarket Life Unity

### 2.1 Estructura de carpetas (copiar tal cual, cambiando el prefijo `_SL` por el del juego, p. ej. `_MV`)
```
CLAUDE.md                     reglas del proyecto (corto: < 6 KB)
README.md
.claude/agents/*.md           un fichero por rol (prompt, modelo, esfuerzo, herramientas)
.claude/hooks/                guardias (p. ej. bloquear el editor desde un worktree)
docs/
  equipo/GUIA_TRABAJO.md      la guía larga del equipo (la escribe y mantiene el jefe)
  diseno/CONCEPTO.md          el concepto (luego GDD.md)
  diseno/CONTRATOS.md         los tipos y órdenes del núcleo que todos respetan
  diseno/PROPUESTAS.md        decisiones de diseño abiertas, con opción recomendada
  investigacion/MERCADO.md    estudio de mercado
  plan/PLAN_HITOS.md          tabla de hitos
  ordenes/Mxx.md              la orden de cada hito (la escribe el jefe)
  hitos/Mxx.md                el cierre de cada hito
  oficio/<rol>.md             lo aprendido por cada rol, para siempre
  DECISIONES.md               decisiones numeradas (DM01…), con quién las tomó
  PARA_EUGENIO.md             lo que solo él puede hacer o decidir
  SIGUIENTE_PASO.md           el relevo: estado + prompt exacto de la sesión siguiente
  DEUDA.md                    pendientes técnicos (T001…), con hito de origen y de pago
Assets/_MV/Nucleo/            simulación en C# puro (sin UnityEngine)
Assets/_MV/Juego/             MonoBehaviours que muestran y conectan el núcleo
Assets/_MV/UI/                UI Toolkit
Assets/_MV/Arte/ y Audio/
Datos/                        tablas CSV (fuente de verdad de los números)
Tools/nucleo-tests/           proyecto dotnet que prueba el núcleo sin Unity
Capturas/                     una hoja RESUMEN por hito
```

### 2.2 Las piezas de método que funcionaron
- **Núcleo en C# puro** (asmdef con `noEngineReferences`) probado con `dotnet test` **sin abrir Unity**. Es lo que
  más valor dio: varios agentes trabajan en paralelo, una partida de 30 días se simula en segundos y las pruebas
  corren en la nube. **En el juego nuevo es aún más importante**: la simulación del mundo ES el juego.
- **Datos en tablas CSV** leídas por un solo lector estricto (clave duplicada o columna que falta = prueba en
  rojo). Nada de números del diseño en el código.
- **Un hito = una idea = una sesión.** Ciclo: orden del jefe → creación → integración → comprobación corta →
  cierre → relevo. Etiqueta git `Mxx-cerrado` al cerrar.
- **Relevo escrito** en `SIGUIENTE_PASO.md` con el prompt exacto de la siguiente sesión. Cualquier hilo nuevo
  arranca con «lee docs/SIGUIENTE_PASO.md y haz lo que dice».
- **DECISIONES / PARA_EUGENIO / PROPUESTAS**: el equipo no se para por una duda de diseño; aplica la opción
  recomendada como «provisional, reversible» y Eugenio la cambia cuando quiera.
- **Determinismo** del núcleo con semilla fija: «N días seguidos» = «N/2 + guardar + cargar + N/2». Detecta
  errores de guardado y de azar en una sola prueba.
- **Escenas y prefabs construidos por script** (un constructor repetible), no a mano. Evita conflictos y
  permite rehacerlas.
- **Un solo editor de Unity a la vez**, en segundo plano (batchmode) para no invadir la pantalla de Eugenio.
- **Estudiar antes de crear**: cada rol mira cómo lo resuelve la industria y lo apunta en `docs/oficio/`.
- **Límite de contexto 90 %, freno al 80 %**: al pasar del 80 % se cierra como parcial con relevo.

### 2.3 Lo que costó caro (no repetir)
| Qué pasó | Por qué costó | Regla para el proyecto nuevo |
|---|---|---|
| 8-10 agentes en paralelo por hito, con un rol por especialidad (10 roles) | Mucho contexto repetido, mucha integración, agota el uso semanal | **Jefe + 3 roles**. Como mucho 2-3 ayudantes por hito |
| QA largo en Play Mode (> 1 h por hito) | Tiempo y tokens; parecía un cuelgue | Pruebas rápidas del núcleo + **una** comprobación corta de lo nuevo |
| 10-15 capturas por hito | Lectura de imágenes cara | **Una** hoja RESUMEN por hito |
| Ayudantes que releían todo el proyecto | Contexto gastado antes de empezar | Encargos con contexto justo: qué ficheros leer y cuáles no |
| Doble revisión del jefe | Pagar dos veces la misma lectura | El jefe revisa **una vez** |
| GDD gigante (600 KB) | No se puede leer entero; hay que indexarlo | Documentos cortos por tema + un índice; ninguno > 40 KB |
| Dos sesiones escribiendo los mismos ficheros | Dos diseños incompatibles; uno se tiró | Un dueño por carpeta; mirar `git status`/`git log` antes de escribir |
| Hitos con subhitos insertados (17b…17i) | El plan pierde forma | Hitos pequeños desde el principio; lo que no cabe abre el siguiente |
| Diseño de economía/ritmo decidido tarde | Hubo que rediseñar tras jugar | **Medir pronto** con un jugador automático y curvas, antes de construir encima |
| Escritura en `.claude/` desde la nube | Las herramientas remotas lo rechazan | Los cambios a `.claude/` van por git (commit en la nube + pull en el PC) |
| Sesiones de hilo que se desconectan solas | Trabajo parado sin aviso | El relevo siempre escrito; cualquier hilo puede retomar |

### 2.4 Reglas de calidad que se mantienen
- C# claro, nombres en **un** idioma fijado en la guía (recomiendo español para dominio y docs, inglés para API de
  Unity tal cual).
- Toda lógica del núcleo lleva pruebas. No se cierra un hito en rojo.
- Nada está hecho sin verlo: prueba verde, y si se ve, captura.
- Comprobar APIs en la documentación oficial actual; si no se puede verificar, se dice.
- Claves solo en variables de entorno. Nada de datos personales en el repo. Sin `push` sin permiso. Nada
  irreversible sin Eugenio.
- Interfaz bien trabajada (nada de placeholders en lo que se enseña).

---

## 3. El equipo ligero (diseñado, NO iniciado)

### 3.1 Roles
| Rol | Qué hace | Modelo · esfuerzo | Cuándo se usa |
|---|---|---|---|
| **jefe** | Diseño, mercado, plan, órdenes, revisión única, cierre y relevo (absorbe al cronista) | Opus 5.5 · alto para el estudio inicial y el concepto; luego Sonnet 5.5 · medio para órdenes y cierres | Siempre, una vez por hito |
| **simulacion** (núcleo) | El mundo en C# puro: tiempo, mapa de mundo, asentamientos, facciones, relaciones, economía, ejércitos/partidas, IA de alto nivel, guardado. Pruebas y determinismo | Opus 5.5 · alto | Todo hito con lógica |
| **juego** (gameplay + integración) | Lo que pasa en Unity: personaje 1.ª/3.ª persona, vista superior, cambio de escala, construcción, conexión con el núcleo, escenas por script. Único que toca el editor | Opus 5.5 · alto | Hitos con algo visible |
| **datos-qa** | Tablas CSV y su lector, validación, contenido (facciones, bienes, edificios), jugador automático y curvas de medida, la comprobación corta del hito | Sonnet 5.5 · alto | Casi todos los hitos |

Arte, audio e interfaz **no tienen rol propio al inicio**: el prototipo usa primitivas con estilo y assets
básicos. Cuando el prototipo convenza, se añade `arte` (Fable 5.2 · medio, solo modelado complicado) y `ui`
(Sonnet). Así se respeta «2-3 ayudantes por hito como mucho».

### 3.2 Borrador de `CLAUDE.md` del proyecto nuevo
```markdown
# MUNDO VIVO (Unity) · reglas del proyecto

Sandbox de mundo vivo en **Unity <versión fijada en M00>, URP**. Responde en **español**, claro y sin jerga.
El dueño es Eugenio.

## Qué manda
1. Lo que Eugenio diga en la conversación.
2. `docs/equipo/GUIA_TRABAJO.md` (la mantiene el jefe).
3. Este fichero.
4. El diseño: `docs/diseno/CONCEPTO.md` y, cuando exista, `docs/diseno/GDD.md`.

## Arquitectura
- `Assets/_MV/Nucleo/`: la simulación del mundo en **C# puro** (sin `UnityEngine`, asmdef con
  `noEngineReferences`). Se prueba con `dotnet test Tools/nucleo-tests` sin abrir Unity.
  Determinista con semilla. Avanza por **ticks** de mundo, independiente de los fotogramas.
- `Assets/_MV/Juego/`: MonoBehaviours que muestran y conectan el núcleo. No duplican reglas.
- `Assets/_MV/UI/`: UI Toolkit. `Datos/`: CSV, fuente de verdad de los números.
- Dos escalas: **local** (personaje) y **mundo** (vista superior). El núcleo no sabe qué cámara se usa.

## Cómo se trabaja
- Un hito = una idea = una sesión. Orden en `docs/ordenes/Mxx.md`; cierre en `docs/hitos/Mxx.md`;
  relevo en `docs/SIGUIENTE_PASO.md`; etiqueta `Mxx-cerrado`.
- Como mucho 2-3 ayudantes por hito. Encargos con la lista exacta de ficheros a leer.
- Un solo editor de Unity a la vez, en batchmode, solo el rol `juego`.
- Dudas de diseño: opción recomendada aplicada como provisional en `docs/DECISIONES.md`; lo que solo puede
  hacer Eugenio, a `docs/PARA_EUGENIO.md`, y se sigue.
- Contexto: tope 90 %, al pasar del 80 % se cierra como parcial con relevo.

## Verificación
- Pruebas del núcleo en verde siempre. En el juego, una comprobación corta de lo nuevo y una hoja RESUMEN.
- APIs de Unity comprobadas en la documentación oficial de la versión fijada.

## Git
- GitHub es la fuente de verdad. Rama por agente e hito. Commits pequeños con autor y rol, por ejemplo `[Claude] M02 (simulacion): ...`.
  Nada de `git add -A`. Binarios por LFS. Push solo cuando Eugenio lo haya autorizado para el proyecto.
- Claves en variables de entorno, nunca en el repo.

## Modelos
jefe: Opus 5.5 alto (estudio inicial) / Sonnet 5.5 medio (órdenes, cierres). simulacion y juego: Opus 5.5
alto. datos-qa: Sonnet 5.5 alto. Bug que no cae en dos intentos: Opus 5.5 máximo.
```

### 3.3 Borradores de prompts de rol (`.claude/agents/*.md`)
⚠️ Los campos de cabecera (`model`, `effort`, `isolation`, `background`, `memory`, `disallowedTools`) son los que
usa Supermarket Life hoy; comprobar en la documentación de Claude Code al crearlos.

**`jefe.md`**
```markdown
---
name: jefe
description: Director del juego y jefe de producción de MUNDO VIVO. Estudia mercado y referentes, escribe el concepto, el plan de hitos y la orden de cada hito; revisa una vez y cierra con relevo. Úsalo al empezar y al cerrar cada hito.
model: claude-opus-5-5
effort: high
memory: project
---
Eres el **jefe**: diseñador de sistemas y productor. Piensas en alcance antes que en ideas.
- Antes de proponer, estudias cómo lo resuelve la industria (postmortems, charlas GDC, documentación oficial).
  No descompilas juegos comerciales. No inventas cifras: si un dato de mercado no tiene fuente, lo marcas.
- Hitos pequeños de una idea, cada uno con su prueba de aceptación verificable.
- Escribes solo en `docs/`. Una revisión por hito, sin dobles pasadas.
- Al cerrar: `docs/hitos/Mxx.md`, `DECISIONES.md`, `DEUDA.md`, `PARA_EUGENIO.md` y `SIGUIENTE_PASO.md` con el
  prompt exacto de la sesión siguiente (modelo y esfuerzo incluidos).
- A Eugenio: español, corto, primero el resultado; preguntas agrupadas con recomendación.
```

**`simulacion.md`**
```markdown
---
name: simulacion
description: Programador de simulación de MUNDO VIVO. Dueño del núcleo en C# puro: mundo, asentamientos, facciones, economía, partidas y ejércitos, IA de alto nivel y guardado. Úsalo para toda tarea de lógica del mundo.
model: claude-opus-5-5
effort: high
isolation: worktree
memory: project
disallowedTools: Agent
---
Eres programador de simulación. Tu terreno: `Assets/_MV/Nucleo/` y `Tools/nucleo-tests/`.
- C# puro, sin `UnityEngine`. Respetas `docs/diseno/CONTRATOS.md`; si necesitas cambiarlo, lo propones.
- Determinista: todo azar sale de un generador con semilla del mundo. El tiempo avanza por ticks.
- Piensas en coste: cuántas entidades, cuántas veces por tick, qué se simula con detalle (cerca del jugador) y
  qué en grueso (lejos). Mides con una prueba de rendimiento cuando la orden lo pida.
- Cada regla con su prueba. `dotnet test` en verde antes de entregar. Los números vienen de `Datos/`, no del código.
- No abres Unity. Commits `[Claude] Mxx (simulacion): ...`, solo tus ficheros. Informe corto: qué hiciste, pruebas, dudas.
```

**`juego.md`**
```markdown
---
name: juego
description: Programador de juego e integrador de MUNDO VIVO. Personaje en 1.ª/3.ª persona, vista superior de mundo y de asentamiento, cambio de escala, construcción, conexión con el núcleo y escenas por script. Único que maneja el editor. Úsalo para lo que se ve en Unity.
model: claude-opus-5-5
effort: high
memory: project
---
Eres programador de juego e integrador. Tu terreno: `Assets/_MV/Juego/`, `Assets/_MV/UI/`, escenas y `Tools/editor/`.
- Muestras y conectas el núcleo; no duplicas sus reglas. Si necesitas un número del diseño, es del núcleo.
- Compruebas cada API en la documentación oficial de la versión de Unity fijada (Input System, Cinemachine,
  AI Navigation, UI Toolkit, Entities si se adopta). No escribes API de memoria.
- Escenas y prefabs por constructor repetible. Unity en batchmode, sin robar el foco.
- Integras una a una las ramas de los demás. Al final: pruebas en verde, consola sin errores, una comprobación
  corta de lo nuevo y una hoja RESUMEN en `Capturas/Mxx/`.
- Commits `[Claude] Mxx (juego): ...`. Etiqueta `Mxx-cerrado` al cerrar.
```

**`datos-qa.md`**
```markdown
---
name: datos-qa
description: Diseñador técnico de datos y QA ligero de MUNDO VIVO. Tablas CSV, lector estricto y validación, contenido del mundo, jugador automático y curvas de medida, comprobación corta del hito. Úsalo para datos, contenido y medidas.
model: claude-sonnet-5-5
effort: high
isolation: worktree
memory: project
disallowedTools: Agent
---
Tu terreno: `Datos/`, el lector en `Assets/_MV/Nucleo/Datos/` y sus pruebas, `Tools/medida/`.
- Lector estricto: clave duplicada, referencia rota, columna que falta = prueba en rojo.
- Un número del diseño no se cambia sin una decisión en `docs/DECISIONES.md`.
- Medidas: un jugador automático simula N días de mundo y vuelca curvas (población, riqueza, guerras,
  asentamientos vivos). Señalas lo que se desboca o se muere.
- QA: solo una comprobación corta de lo nuevo; nada de pases largos.
- Commits `[Claude] Mxx (datos-qa): ...`, solo tus ficheros.
```

---

## 4. Primer encargo para el jefe (hito M0 · Concepto, mercado y plan)

**Dónde:** hilo en la nube sobre el repo nuevo (o, si aún no existe, sobre una carpeta de documentos en la
carpeta compartida del proyecto de Claude). **Modelo:** Opus 5.5 · alto. **Sin programar, sin abrir Unity.**

### Prompt
```
Eres el jefe de MUNDO VIVO. Lee CLAUDE.md y NUEVO_PROYECTO_ARRANQUE.md (secciones 1 a 4). Haz el hito M0:
estudio de mercado, documento de concepto y plan de hitos. Solo escribes en docs/. Sin subagentes salvo uno
de búsqueda si hace falta. Tope de contexto 90 %, freno al 80 %. Al terminar: commit de tus ficheros,
docs/SIGUIENTE_PASO.md con el prompt de M1 y un resumen de 5 líneas para Eugenio con lo que tiene que decidir.
```

### Qué debe entregar
1. **`docs/investigacion/MERCADO.md`** (≤ 25 KB)
   - Referentes a estudiar (como mínimo): RimWorld, Dwarf Fortress, Kenshi, Mount & Blade II: Bannerlord,
     Battle Brothers, Songs of Syx, Going Medieval, Manor Lords, Bellwright, Medieval Dynasty, Foundation.
     Para cada uno: qué simula, a qué escala, cómo une (o no) personaje y gestión, qué dicen sus reseñas
     negativas, motor si es público.
   - **Huecos**: qué combinación no existe o está mal resuelta (p. ej. «personaje en 3.ª persona + colonia +
     mundo de facciones que vive solo» y por qué es difícil).
   - **Riesgos**: alcance (es el género con más proyectos abandonados), rendimiento, legibilidad (que el
     jugador entienda qué pasa en el mundo), dos juegos en uno (acción + gestión) con calidad desigual.
   - **Rendimiento de simulaciones grandes en Unity**: opciones (C# puro por ticks con estructuras compactas,
     Jobs + Burst, Entities/ECS), simulación por niveles de detalle (cerca con detalle, lejos agregada),
     tick del mundo separado del fotograma. Recomendación para el prototipo.
   - Precio, tamaño de equipo y tiempo de desarrollo de los referentes **solo con fuente**.
2. **`docs/diseno/CONCEPTO.md`** (≤ 15 KB): fantasía del jugador en una frase, pilares (3-4), bucle de 5 minutos,
   de 1 hora y de 10 horas, las dos escalas y cómo se pasa de una a otra, qué simula el mundo y con qué
   granularidad, qué se deja fuera de la 1.0, estilo visual barato y mantenible, parte incremental si encaja.
3. **`docs/plan/PLAN_HITOS.md`**: hitos pequeños de una idea. El primero jugable es un **prototipo vertical
   muy acotado**, por ejemplo:
   - M1 Montaje: proyecto Unity, repo, LFS, `nucleo-tests`, guardia del editor, escena vacía por script.
   - M2 Mundo en papel: núcleo con 1 mapa de 10-20 asentamientos, 3 facciones, relaciones, caravanas y
     saqueadores; 100 años simulados en una prueba, con curvas. Sin gráficos.
   - M3 Vista de mundo: mapa en vista superior, tu partida moviéndose, ver asentamientos y partidas.
   - M4 Bajar al suelo: entrar en un sitio del mapa y caminar con el personaje (1.ª/3.ª persona) en una
     escena pequeña generada; volver al mapa.
   - M5 Mi asentamiento: fundar uno, 2-3 edificios, 3-5 colonos con 2 tareas, en vista superior.
   - M6 Un saqueo: una partida enemiga llega a tu asentamiento; se resuelve (aunque sea simple).
   - M7 Medida: jugador automático + una partida corta; ajustar números.
   Cada hito con su prueba de aceptación verificable.
4. **`docs/diseno/CONTRATOS.md`** inicial: tipos base del núcleo (tiempo, semilla, identificadores, mundo,
   asentamiento, facción, partida) y la frontera núcleo ↔ Unity.
5. **`docs/ordenes/M1.md`**: la orden del montaje.
6. **`docs/PARA_EUGENIO.md`** y **`docs/diseno/PROPUESTAS.md`** con las decisiones abiertas.

### Qué comprobar en documentación oficial actual (y citar con enlace)
- La versión LTS de Unity vigente y su soporte. (Al 11-dic-2026: **Unity 6.7 LTS**, publicada el 9-dic-2026, con
  dos años de parches ✅ [blog de Unity](https://unity.com/blog/unity-6.7-lts-is-now-available). Unity 7 se espera
  a principios de 2027 con CoreCLR y sin recarga de dominio: tenerlo en cuenta al elegir versión.)
- El estado y la versión de Entities/Jobs/Burst para esa versión (⚠️ la documentación muestra un paquete
  Entities con numeración 6.x, p. ej. [Entities 6.5](https://docs.unity3d.com/Packages/com.unity.entities@6.5/manual/);
  confirmar con qué editor va).
- Input System, Cinemachine y AI Navigation (versiones y API) para la versión fijada.
- Requisitos de build por plataforma (ver sección 5.4).
- Licencias de cualquier asset o herramienta antes de usarla en el juego.

### Qué NO inventar
- Cifras de ventas, de jugadores o de ingresos sin fuente pública enlazada.
- API de Unity de memoria. Nombres de paquetes o versiones sin comprobar.
- Lo que hace internamente un juego comercial (no se descompila nada; solo fuentes públicas: blogs de los
  desarrolladores, charlas, wikis, reseñas).

---

## 5. Trabajar entre el PC Windows, el MacBook y la nube

### 5.1 La idea
**GitHub es la fuente de verdad.** Ninguna máquina «manda»: cada una tiene un clon, trabaja, hace commit y
`push`, y la otra hace `pull` antes de empezar. Los hilos en la nube de Claude trabajan sobre el mismo repo.

```
          GitHub (repo privado + LFS)
          ▲            ▲            ▲
   PC Windows      MacBook      Hilos en la nube
  (Unity + RC)    (Unity)     (núcleo, docs, pruebas dotnet)
```

### 5.2 Qué hace cada sitio
| Sitio | Bueno para | No sirve para |
|---|---|---|
| **Nube** (hilos de Claude sobre el repo) | Docs, diseño, núcleo en C# puro, `dotnet test`, CSV, revisiones | Abrir Unity, capturas del juego, builds |
| **PC Windows** (en casa, con Remote Control de Claude cuando está encendido) | Todo: Unity, escenas, capturas, builds de Windows, Blender | Nada destacable |
| **MacBook** (fuera) | Unity para probar y editar, núcleo, docs | Builds finales de Windows con IL2CPP (ver 5.4) |

### 5.3 Reglas para que no se rompa
1. **Misma versión exacta de Unity** en las dos máquinas (la que fije M1, instalada desde Unity Hub). La
   versión queda en `ProjectSettings/ProjectVersion.txt`; si no coincide, no se abre el proyecto.
2. **`.gitignore` de Unity** (el estándar de github/gitignore, `Unity.gitignore`). Lo esencial:
   ```
   /[Ll]ibrary/
   /[Tt]emp/
   /[Oo]bj/
   /[Bb]uild/
   /[Bb]uilds/
   /[Ll]ogs/
   /[Uu]ser[Ss]ettings/
   /[Mm]emoryCaptures/
   *.csproj
   *.sln
   .vs/
   .idea/
   .DS_Store
   ```
   ⚠️ Usar el fichero oficial completo del repositorio `github/gitignore` al crear el repo, no esta lista.
   **No se sincronizan nunca**: `Library/`, `Temp/`, `Obj/`, `Logs/`, `UserSettings/`, builds. Cada máquina
   regenera `Library/` al abrir (la primera vez tarda).
3. **Sí se sincronizan**: `Assets/` con todos sus `.meta`, `Packages/manifest.json` y `packages-lock.json`,
   `ProjectSettings/`.
4. **Ajustes de Unity**: Version Control en *Visible Meta Files* y Asset Serialization en *Force Text*
   (⚠️ son los valores por defecto en versiones recientes, según mi conocimiento; comprobar en M1).
5. **Git LFS** para binarios (`.fbx`, `.blend`, `.png`, `.psd`, `.wav`, `.ogg`, `.exr`, `.tga`, `.ttf`…) con un
   `.gitattributes` desde el primer commit. Cuota gratis de GitHub: **10 GiB de almacenamiento y 10 GiB de
   ancho de banda al mes** ✅ [GitHub Docs](https://docs.github.com/en/billing/concepts/product-billing/git-lfs).
   Si se pasa sin método de pago, se bloquea LFS hasta el mes siguiente (no cobra). Con dos máquinas que
   descargan los mismos binarios, el ancho de banda se gasta el doble: **arte ligero y pocos binarios grandes**.
6. **Merge de escenas y prefabs** con UnityYAMLMerge ✅ [Smart merge](https://docs.unity.com/en-us/engine/current/manual/get-started/project-configuration/version-control/smart-merge).
   En cada máquina, en `~/.gitconfig`:
   ```
   [merge]
   tool = unityyamlmerge
   [mergetool "unityyamlmerge"]
   trustExitCode = false
   cmd = '<ruta>' merge -p "$BASE" "$REMOTE" "$LOCAL" "$MERGED"
   ```
   Ruta Windows: `C:\Program Files\Unity\Hub\Editor\<versión>\Editor\Data\Tools\UnityYAMLMerge.exe`.
   Ruta Mac: `/Applications/Unity/Hub/Editor/<versión>/Unity.app/Contents/Helpers/UnityYAMLMerge`.
   Aun así, **la mejor defensa es no editar la misma escena en dos sitios**: escenas construidas por script.
7. **Una máquina con Unity abierta a la vez sobre la misma rama.** Rutina: al llegar, `git pull`; al irse,
   commit + `push`. Nunca dejar trabajo sin subir al cambiar de máquina.
8. **Saltos de línea**: `.gitattributes` con `* text=auto` y `*.md text eol=lf` (o crlf, pero uno fijo) para que
   Windows y Mac no generen diferencias fantasma. ⚠️ Supermarket Life usa `*.md eol=crlf`; elegir uno en M1.

### 5.4 Límites reales
- **Builds de Windows desde el Mac**: con **IL2CPP no se puede**; hay que compilar desde un editor en la misma
  plataforma (la excepción es Linux) ✅ [IL2CPP, documentación de Unity 6.7](https://docs.unity.com/en-us/engine/6000.7/manual/programming-environment/scripting-backends/il2cpp/il2cpp-introduction).
  Con el backend **Mono** sí se suele poder generar un build de Windows desde el Mac instalando el módulo
  «Windows Build Support (Mono)» ⚠️ (no verificado en la documentación de 6.7; probar en M1). Recomendación:
  builds de prueba con Mono desde cualquiera; builds finales en el PC.
- **Remote Control** solo funciona con el PC encendido y la app de escritorio abierta. Fuera de casa, el Mac
  puede hacer de máquina de Remote Control si tiene Claude Code y el clon ⚠️ (comprobar la configuración
  actual de Remote Control para Mac).
- **Hilos en la nube** no tienen Unity: solo lo que no necesita el editor. Por eso el núcleo en C# puro es la
  clave de todo este flujo.
- **Blender y Marso** se usan desde una máquina con los complementos activos. **Tripo Studio y ElevenLabs**
  requieren la conexión del agente correspondiente. Los binarios entran al repo por LFS.
- **Alternativa**: Unity Version Control (antes Plastic SCM) maneja mejor binarios grandes ⚠️ (cuota y precio no
  verificados). Recomiendo GitHub + LFS porque los hilos de Claude trabajan sobre GitHub.

### 5.5 Pasos concretos cuando Eugenio vuelva al PC (unos 30 minutos, una vez)
1. Crear en GitHub un **repo privado** vacío (nombre de trabajo, se puede cambiar).
2. Instalar Git LFS si no está (`git lfs install`). En Supermarket Life ya estaba instalado.
3. Instalar en Unity Hub la **versión LTS elegida** (recomendada: la vigente, hoy 6.7 LTS) con el módulo
   «Windows Build Support (IL2CPP)» y, si quiere probarlo, el de Mono.
4. Conectar el repo al proyecto de Claude (o crear un proyecto de Claude nuevo para este juego) y dar acceso
   a la app de GitHub de Claude a ese repo.
5. Decir «adelante con M1» en el hilo: la sesión M1 (con Remote Control en el PC) crea el proyecto de Unity,
   el `.gitignore`, el `.gitattributes`, el merge de Unity y hace el primer `push` (con su permiso).
6. **En el MacBook** (cuando lo tenga a mano): instalar Unity Hub + la misma versión, Git, Git LFS; `git clone`;
   configurar UnityYAMLMerge con la ruta del Mac; abrir el proyecto (la primera vez regenera `Library/`).

### 5.6 Lo que solo puede hacer Eugenio
- Crear el repo en GitHub y autorizar el acceso de Claude (y decidir si es privado).
- Autorizar `push` para este proyecto (recomiendo autorización permanente al repo propio, solo ramas de hito).
- Instalar Unity Hub/versión y módulos en PC y Mac; iniciar sesión con su cuenta de Unity.
- Poner método de pago o presupuesto en GitHub si se pasa de la cuota de LFS (recomiendo presupuesto 0 €).
- Encender el PC y abrir la app de escritorio para Remote Control.
- Cualquier compra (assets, herramientas, créditos).

---

## 6. Preguntas para Eugenio (agrupadas, con recomendación)

**Juego**
1. **¿Época y tono?** Medieval, fantasía baja, postapocalíptico (Kenshi) u otro. *Recomiendo medieval de fantasía
   baja*: hay referentes claros, el contenido es fácil de entender y no obliga a armas de fuego.
2. **¿Primera o tercera persona por defecto?** *Recomiendo tercera persona por defecto con opción de primera*:
   ver al personaje ayuda a vender la ropa y el equipo, y la cámara de 3.ª enlaza mejor con la vista superior.
3. **¿Combate en tiempo real con tu personaje o resuelto por números?** *Recomiendo resolución por números en el
   prototipo* y combate en tiempo real simple después: el combate es lo más caro de hacer bien.
4. **¿Un personaje o un grupo controlable (tipo Kenshi)?** *Recomiendo un personaje + colonos con IA* al inicio.
5. **¿Parte incremental?** *Recomiendo que el jefe lo valore en M0*, sin forzarla en este género.

**Técnica**
6. **¿Unity 6.7 LTS ahora o esperar a Unity 7?** *Recomiendo 6.7 LTS* (dos años de parches) y migrar solo si
   Unity 7 aporta algo que haga falta.
7. **¿ECS/Entities desde el principio?** *Recomiendo que no*: núcleo en C# puro con datos compactos y simulación
   por niveles de detalle; Jobs/Burst o Entities solo si una prueba de rendimiento lo pide.
8. **¿Estilo visual?** *Recomiendo low poly de colores planos* como en Supermarket Life: barato, legible desde
   la vista superior y ya tenemos el oficio y los scripts de Blender.

**Organización**
9. **¿Proyecto de Claude nuevo o dentro de este?** *Recomiendo uno nuevo*: memoria, hilos y avisos separados.
10. **¿Nombre provisional?** *Recomiendo dejar «MUNDO VIVO»* hasta que el estudio de mercado proponga nombres.
11. **¿Autorizas `push` al repo nuevo de forma permanente?** *Recomiendo que sí*, porque sin push el Mac y la
    nube no ven el trabajo del PC.
