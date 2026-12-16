# Investigación · qué sacar de RimWorld y Dwarf Fortress para MUNDO VIVO

Solo investigación (11-dic-2026). Nada se programa todavía. Leyenda: ✅ comprobado en la fuente enlazada · ⚠️ no verificado (memoria mía o fuente incompleta; comprobar antes de usar). No se ha mirado ni copiado código de ningún juego: solo wikis, charlas y entrevistas.

## 0. La idea en tres líneas
Los dos juegos hacen lo mismo con trucos distintos: **personajes con interior (personalidad, necesidades, recuerdos) + un mundo que empuja (eventos, guerras) + presentación que deja al jugador rellenar huecos**. La historia no se escribe: **sale de la colisión** entre gente con carácter y un mundo con causas. Tynan Sylvester (RimWorld) lo resume así: es un «generador de historias» y deja huecos a propósito para que el jugador los rellene ✅ ([GDC 2017](https://gdcvault.com/play/1024686/-RimWorld-Contrarian-Ridiculous-and)).

---

## 1. RimWorld: sistemas que generan historias

### 1.1 Narrador (storyteller) y eventos
- Un «director» invisible elige **qué evento pasa y cuándo**: incursiones, plagas, cartas de llegada de refugiados, clima extremo, misiones ✅ ([wiki](https://rimworldwiki.com/wiki/Storyteller)).
- Tres personalidades: **Cassandra** (curva de dificultad creciente con respiros), **Phoebe** (largas pausas) y **Randy** (azar puro, puede ser injusto) ✅.
- Mira: riqueza de la colonia, nº de colonistas, animales, muertes o heridas recientes, y tiempo desde el último evento grande ✅. Hay un modo que ignora la riqueza y sube la amenaza solo con el tiempo ✅.
- **Intención de población:** si tienes pocos colonistas, suben las probabilidades de eventos que traen gente; si tienes muchos, bajan. La fórmula exacta es análisis de la comunidad, no oficial ✅(parcial) ([wiki](https://rimworldwiki.com/wiki/Storyteller)).
- **Puntos de incursión:** la fuerza de un ataque = (puntos por riqueza + puntos por colonistas) × dificultad × factor de inicio × factor de adaptación ✅. Los puntos se «gastan» en tropas según su poder de combate. Hay tope (10.000) y mínimo (35). El factor de adaptación baja la presión si estás perdiendo gente ✅ ([wiki](https://rimworldwiki.com/wiki/Raid_points)).
- Idea clave: el narrador **no inventa causas**; elige un golpe a tu medida. Es «drama a demanda», no simulación de mundo.

### 1.2 Personajes: pasado, rasgos, habilidades
- Cada colono tiene hasta **dos trasfondos** (infancia y adultez). Dan habilidades iniciales y pueden **bloquear** tareas enteras (ej. «incapaz de violencia») ✅ ([wiki](https://rimworldwiki.com/wiki/Characters)).
- **Rasgos** permanentes (pesimista, psicópata, amable, celoso...) cambian velocidad, ánimo base y umbral de ruptura ✅.
- ⚠️ Pasiones por habilidad (aprenden más rápido) y rasgos incompatibles entre sí: lo conozco pero no lo he verificado en esta ronda.

### 1.3 Ánimo, pensamientos y crisis
- **Ánimo = suma de pensamientos** (≈ lo vivido el último día: hambre, dormir en el suelo, ver un cadáver) + efecto de rasgos ✅. Si baja del umbral → **ruptura mental** (berrinche, huida, violencia) ✅.
- Es un sistema **visible y legible**: el jugador entiende por qué pasó y puede arreglarlo. De ahí salen las anécdotas.

### 1.4 Relaciones
- Pestaña social con opinión entre personajes, interacciones, romances, rivalidades ✅(existencia). Detalles de cómo se calculan la opinión y las relaciones: ⚠️ sin verificar aquí.
- Las cadenas se alimentan solas: un rescate → emboscada → hambre → muerte → perro que ataca → rupturas mentales ✅ ([Game Developer](https://gamedeveloper.com/design/rimworld-dwarf-fortress-and-procedurally-generated-story-telling)).

### 1.5 Lo que RimWorld NO hace
El mundo exterior es decorado: facciones con relación numérica, sin vida propia profunda ⚠️. Para nosotros, lo mejor de RimWorld es **la capa de personaje + el director de ritmo**, no el mundo.

---

## 2. Dwarf Fortress: sistemas que generan historias

### 2.1 Personalidad en tres capas
1. **Rasgos (~50, escala 0-100):** ej. «de misericordioso a cruel». 40-60 es neutro. Si dos personajes difieren más de 20 en ciertos rasgos, nacen **rencores** ✅ ([wiki](https://dwarffortresswiki.org/index.php/Personality_Trait)). Base: modelo Big Five (NEO PI-R), arquetipos literarios y virtudes/vicios de Aquino ✅ ([Adams](https://wileywiggins.com//documents/dorf/Adams%20-%20Characterization%20and%20Emergent%20Narrative%20in%20Dwarf%20F.pdf)).
2. **Valores / creencias (33, escala -50 a +50):** Ley, Lealtad, Familia, Poder, Verdad, Tradición, Paz, Comercio, Naturaleza, Proeza marcial, Sacrificio... ✅ ([wiki](https://dwarffortresswiki.org/index.php/Belief)). Cada **cultura** tiene sus valores; el individuo que difiere mucho de su cultura queda marcado ✅. Los valores generan **necesidades** (ej. quien valora el conocimiento sufre sin libros) y pueden **bloquear habilidades** (alta Verdad impide ser mentiroso) ✅. Un valor puede chocar con un rasgo (quiere romance pero es incapaz de vincularse): tensión interna gratis ✅.
3. **Preferencias:** comidas, gemas, animales, miedos. Fue el sistema que más historias de jugador produjo al principio ✅ (Adams).

### 2.2 Estrés, recuerdos y cambio
- **Estrés** sustituyó a un número de «felicidad» que provocaba espirales de rabietas ✅. ~120 emociones filtradas por personalidad: el mismo suceso hunde a uno, enfurece a otro y deja indiferente a un tercero ✅ (Adams).
- **Recuerdos:** cada estación se guardan los sucesos más fuertes; se reviven al azar; los que sobreviven pueden **cambiar la personalidad para siempre** y se anota ✅ (Adams). Es la mecánica de «el pasado te marca».
- Algunos valores cambian con discusiones (modo aventura) o recuerdos ✅. Los números se ocultan y se muestran **en texto** ✅.

### 2.3 Generación del mundo, historia y figuras históricas
- El mundo se genera y **simula años de historia** antes de jugar. Tras eso la simulación sigue (**activación del mundo**) ✅ ([wiki](https://dwarffortresswiki.org/index.php/World_activities)).
- Lo que se simula (✅ wiki): figuras históricas que se casan, tienen hijos, trabajan y mueren; **sucesión** con herederos, disputas, usurpaciones e insurrecciones; asentamientos conquistados, liberados, destruidos o fundados; ejércitos que invaden, hostigan o reclaman; aventureros que buscan artefactos.
- **Nivel de detalle:** Adams dice que no se simula todo, solo «las partes narrativamente interesantes» ✅ ([Game Developer](https://gamedeveloper.com/design/-i-dwarf-fortress-i-figuring-out-how-to-simulate-the-universe-one-step-at-a-time)). Un asentamiento lejano es un puñado de números; uno cercano al jugador se detalla (patrón habitual; la implementación exacta en DF ⚠️ no verificada).
- **Crónica («Legends»):** todo hecho queda registrado y se puede leer ✅ (existencia). Es lo que convierte la simulación en historia.
- **Límite que admite el propio Adams:** faltan «nociones de ley, propiedad, costumbres, estatus, economía», por eso la intriga política se retrasó ✅. **Nosotros podemos empezar por ahí** porque nuestra guerra es política.
- ⚠️ Detalles de cómo DF decide guerras y diplomacia entre civilizaciones: no verificados en esta ronda; diseñaremos los nuestros.

### 2.4 Presentación
Gráficos mínimos y texto: el jugador **imagina** los sentimientos. Los detalles mecánicamente enlazados (cicatrices, trofeos, gustos) se convierten en material de relato ✅ (Adams; Game Developer).

---

## 3. Qué tienen en común (la «chicha»)
1. **Personaje = datos pequeños con efectos reales** (no decoración).
2. **Los sucesos dejan huella** (ánimo, recuerdo, cicatriz, rencor).
3. **Causa visible:** el jugador puede preguntar «¿por qué?» y obtener respuesta.
4. **Cadenas:** un hecho dispara el siguiente.
5. **Texto como imaginación asistida:** frases cortas, no cinemáticas.

---

## 4. Tabla de decisión para NUESTRO juego
Coste: B bajo (días), M medio (1-3 semanas de trabajo asistido), A alto (> 1 mes o difícil de equilibrar). Estimaciones mías, ⚠️.

| Sistema | Qué aporta al jugador | Coste | Recomendación |
|---|---|---|---|
| Rasgos de personalidad 0-100 (DF) | Cada personaje se siente distinto; base del rencor/lealtad | B | **Usar casi tal cual** (≈20-25 rasgos, no 50) |
| Valores / código moral (DF) | **Ética y código moral**, choques con cultura y facción | B-M | **Usar y adaptar:** ~12-15 valores propios del lore (Veta, Deber, Honor, Lucro...) |
| Trasfondos de dos fases (RW) | Pasado concreto; bloquea/habilita habilidades | B | **Usar**, generados desde el pasado procedural |
| Pasado procedural encadenado (nuevo) | Hechos que «explican» al personaje | M | **Crear** (ver motor, sección 5) |
| Ánimo por pensamientos (RW) | Legible, da anécdotas | M | **Adaptar** (un solo medidor legible; no los dos sistemas) |
| Estrés + recuerdos que cambian (DF) | El pasado te transforma | M-A | **Adaptar simplificado:** pocos recuerdos fuertes por personaje, que sí mueven valores |
| Necesidades individuales por valores (DF) | Motivación propia | M | **Adaptar** como «metas» (ver motor) |
| Relaciones y opinión (RW/DF) | Amigos, rivales, traiciones | M | **Usar**, con memoria de agravios |
| Rencores por rasgos opuestos (DF) | Conflictos sin guion | B | **Usar** |
| Narrador con curva de ritmo (RW) | Evita aburrimiento y picos injustos | B-M | **Adaptar como «director suave»:** no inventa guerras, solo modula **cuándo te alcanzan** |
| Puntos de incursión por riqueza (RW) | Dificultad a tu medida | B | **Descartar** como base (queremos mundo hostil causal), útil solo para tamaño de bandas de saqueo |
| Enfrentamientos por IA de mundo (DF) | Mundo vivo | A | **Adaptar** a nivel de facción/asentamiento, no de individuo |
| Simulación de historia previa a la partida (DF) | Mundo con pasado | M-A | **Usar versión corta:** 30-80 años abstractos, pocos actores |
| Sucesión, herederos, usurpaciones (DF) | Dramas políticos | M | **Usar** (encaja con Hald/Marenza) |
| Figuras históricas persistentes (DF) | Nombres que reaparecen | M | **Usar** con niveles de detalle |
| Crónica legible («Legends») | La historia se puede leer | B-M | **Usar** (el diario del mundo) |
| Diplomacia y guerra con causas | Guerra creíble | M-A | **Crear** a medida (ver 5.4) |
| Economía detallada (ambos) | Profundidad | A | **Descartar** al inicio; solo recursos clave |
| Cuerpo con heridas por parte (ambos) | Cicatrices, drama | M | **Más tarde**, versión simple |
| Texto descriptivo de personalidad | El jugador imagina | B | **Usar**; es barato y muy potente |
| Mods/escenarios | — | — | **Descartar** |

---

## 5. Propuesta: «Motor de historias» (núcleo C# puro, determinista)

### 5.1 Principios
- **Semilla única** de partida. Todo el azar sale de generadores derivados de ella: `Rng(semilla, "pasado", personajeId)`. Así un personaje o un hecho se **puede regenerar igual** sin guardarlo todo.
- **Sin UnityEngine.** Datos en CSV (rasgos, valores, tipos de hecho, plantillas de texto), como en el documento de arranque.
- **Causalidad explícita:** cada hecho guarda `quién, qué, a quién, dónde, cuándo, POR QUÉ (lista de ids de hechos o razones previas)`. Eso permite el «¿por qué?» y la crónica.

### 5.2 Modelo de datos mínimo
- **Personaje:** rasgos (0-100), valores (-50..+50), metas (1-3), pasado (lista de hechos), recuerdos fuertes (máx. ~5), relaciones (opinión, agravios), lealtades (facción, jefe, familia).
- **Hecho (Evento):** tipo, actores, lugar, fecha, causas[], consecuencias[], visibilidad (público/secreto/rumor).
- **Facción / asentamiento:** recursos, ánimo, líder, ideología (valores culturales), relaciones con otras facciones, agravios.
- **Plantilla de hecho:** *precondiciones* (qué debe ser cierto), *probabilidad* (según rasgos/valores/situación), *efectos* (cambios en datos y hechos nuevos posibles). Los datos de cada plantilla viven en CSV.

### 5.3 Niveles de detalle (LOD)
| Nivel | Qué se simula | Cuándo |
|---|---|---|
| **0 Historia previa** | Fundación, crisis, tratados, líderes (pocos), agravios | Al crear partida; se guarda como crónica y se **materializa a demanda** |
| **1 Mundo** | Facciones y asentamientos: recursos, tensión, ejércitos como números, decisiones por turnos (ej. semanal) | Siempre, con o sin jugador |
| **2 Región** | Personajes **con nombre** (líderes, capitanes, tus seguidores): metas, relaciones, traiciones | Cerca del jugador o importantes para la trama |
| **3 Local** | Combate y vida diaria en tiempo real en Unity | Solo donde está el jugador |

Regla de **materialización:** un personaje de nivel 1 (un número «soldados: 40») se convierte en personaje completo **al interactuar** con él, generándose con `Rng(semilla, id)` y respetando lo ya contado (su facción, su edad, los hechos públicos).

### 5.4 Cómo se genera la historia con causalidad
1. **Mundo (nivel 0):** generar geografía → colocar asentamientos → asignar líderes y valores culturales **dentro de la facción fija** → simular N años de turnos abstractos eligiendo hechos de plantillas (hambruna, tratado, matrimonio, muerte del líder, escaramuza) → resultado = **agravios y tensiones reales** (quién debe qué a quién).
2. **Detonante de guerra (A/B/C del lore):** no se sortea «a pelo». Se **deduce** del estado: un detonante es una plantilla cuyas **precondiciones** salen de la historia previa (ej. «Heredero muerto» exige un heredero, un rival con motivo y un lugar neutral; «Latido» exige un yacimiento activo y dos facciones que se culpan). La partida elige entre los detonantes **posibles** con pesos. Así hay motivo, culpable real (o falso: se puede generar una **mentira** con su verdad oculta) y pistas investigables.
3. **Futuro:** una **cola de intenciones** por actor («Marenza planea cerrar el paso en 40 días»). Es futuro **abierto**: el jugador lo cambia. No se predetermina; se re-evalúa cada turno.
4. **Personajes:** pasado = 2-4 hechos desde plantillas (huérfano de la guerra, desertor, deuda) elegidos según facción/edad; esos hechos **fijan** valores y rasgos iniciales (no al revés) y dejan 1-2 recuerdos fuertes. Meta = lo que su pasado y valores piden (venganza, riqueza, redención, orden).
5. **Decisiones de personaje (reglas simples):** puntuación de cada opción = Σ(valor × peso) + metas + relaciones − riesgo. Si la puntuación para traicionar supera a la de lealtad y hay oportunidad, traiciona. Todo con registro de por qué.
6. **Director suave (de RimWorld):** vigila el ritmo del jugador (llevas mucho sin acción, muchas bajas) y **retrasa o adelanta** hechos que ya iban a ocurrir. No crea hechos sin causa.
7. **Crónica:** cada hecho genera una frase desde plantilla. El jugador puede ver «Diario del mundo» y la cadena de causas.

### 5.5 Qué hace falta para probarlo
Pruebas de determinismo (misma semilla = misma historia; guardar a mitad y cargar = igual), un **informe de 50 mundos** (¿hay siempre un detonante coherente?, ¿ninguna contradicción tipo «muerto que habla»?) y un lector de crónica en consola. Todo sin Unity.

### 5.6 Riesgos (sinceros)
- **Coherencia aparente ≠ interesante:** probar mucho y leer crónicas a mano.
- **Contradicciones al materializar:** diseñar «hechos públicos» inmutables y «detalles» regenerables.
- **Explosión de plantillas:** empezar con 20-30 plantillas muy bien hechas.
- **Equilibrio de personalidad:** pocos rasgos que se noten, no 50 que no se vean (Adams oculta los números y muestra texto ✅).

---

## 6. Orden recomendado de implementación
**Prototipo de historias (sin Unity, ~M1-M3 del plan):**
1. Semilla, RNG derivado, tablas CSV y lector estricto.
2. Personaje: rasgos + valores + generador de pasado por plantillas + texto descriptivo.
3. Hechos con causas y crónica (frases desde plantillas).
4. Mundo nivel 0-1: asentamientos, facciones fijas con valores propios, historia previa corta, **detonante deducido**.
5. Decisiones simples de líderes (guerra, tratado, traición) a nivel facción.
6. Informe de 50 mundos y revisión a mano.

**Después (hitos propios):**
7. Relaciones, rencores y metas de personajes con nombre (nivel 2).
8. Materialización de personajes y seguidores del jugador; recuerdos que cambian valores.
9. Director suave de ritmo.
10. Inicios (soldado, mercenario, fundador, sin bando): reputación, contratos, deserción.
11. Rumores y mentiras (información incompleta).
12. Heridas por parte, economía fina, política profunda.

**Fuera del prototipo:** combate en tiempo real, vista superior, construcción de asentamiento, arte final. Esto es el principio de lo que el doc de arranque llama «núcleo antes que escena».

---

## 7. Fuentes
**RimWorld**
- [Storyteller (wiki)](https://rimworldwiki.com/wiki/Storyteller) · [Raid points](https://rimworldwiki.com/wiki/Raid_points) · [Characters](https://rimworldwiki.com/wiki/Characters) · [Traits](https://rimworldwiki.com/wiki/Traits)
- GDC 2017, Tynan Sylvester: [«RimWorld: Contrarian, Ridiculous, and Impossible Game Design Methods»](https://gdcvault.com/play/1024686/-RimWorld-Contrarian-Ridiculous-and) (solo he leído la descripción de la sesión, no la charla entera ⚠️).
- [Game Developer: RimWorld, Dwarf Fortress y narración procedural](https://gamedeveloper.com/design/rimworld-dwarf-fortress-and-procedurally-generated-story-telling)
- [Game Developer: cómo RimWorld amplía la fórmula de DF](https://gamedeveloper.com/design/how-i-rimworld-i-fleshes-out-the-i-dwarf-fortress-i-formula) (no leído a fondo ⚠️)

**Dwarf Fortress**
- [Valores](https://dwarffortresswiki.org/index.php/Belief) · [Rasgos](https://dwarffortresswiki.org/index.php/Personality_Trait) · [World activities](https://dwarffortresswiki.org/index.php/World_activities) · [Historical figure](https://dwarffortresswiki.org/index.php/DF2014:Historical_figure) (no leído ⚠️)
- Tarn Adams, [«Characterization and Emergent Narrative in Dwarf Fortress»](https://wileywiggins.com//documents/dorf/Adams%20-%20Characterization%20and%20Emergent%20Narrative%20in%20Dwarf%20F.pdf)
- [Game Developer: «simular el universo paso a paso»](https://gamedeveloper.com/design/-i-dwarf-fortress-i-figuring-out-how-to-simulate-the-universe-one-step-at-a-time) · [PC Gamer: «42 % hacia simular la existencia»](https://pcgamer.com/dwarf-fortress-creator-on-how-hes-42-towards-simulating-existence)

**Pendiente de verificar** (para una segunda ronda si Eugenio quiere): cómo calcula RimWorld la opinión entre colonos; cómo decide DF las guerras entre civilizaciones; cifras de rasgos concretos; si la charla GDC de Adams sobre historias emergentes tiene material extra.
