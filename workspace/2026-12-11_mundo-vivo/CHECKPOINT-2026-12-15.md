# Checkpoint de Mundo Vivo · 15-dic-2026

[Claude] Revisión hecha el 15-dic por la noche sobre `main` en GitHub (`33ee343`, tras el PR 95), el workspace y los
documentos de arranque (`NUEVO_PROYECTO_ARRANQUE.md` y `plan/PLAN_ARRANQUE_13DIC.md` de la biblioteca del proyecto).

## En corto

- **Tres días, 94 PR fusionados** (del 1 al 95; el 87 se cerró sin fusionar) y **ningún PR abierto**. En `main` hay
  137 commits de Claude y 78 de Codex. El núcleo pasa **491 pruebas** sin abrir Unity.
- **Hecho:** M0 a M6 completos, M8 (equipo) y M9 E1, E2 y E2b (economía orgánica), la magia (diseño de Codex y cuatro
  fases de Claude) y siete encargos de animación del soldado de Hald (T-004 a T-009, más T-012 a T-017).
- **Lo que tienes pendiente tú:** aceptar visualmente T-016 (martillo en el pueblo) y decidir las tres preguntas de
  lore que siguen abiertas. El resto está en la cola de Claude o de Codex.
- **Lo siguiente de Claude** (el «siguiente paso» que dejó Codex): revisar el soldado Aunari (T-010, PR 93 y 95).
- **Riesgo mayor:** los documentos de coordinación del workspace (DECISIONES, CHANGELOG, TAREAS-CODEX) **no están en
  git**: solo existen en el disco de este PC.
- **Espacio en C:**: ver la última sección.

## 1. Quién ha hecho qué

### Claude (diseño, núcleo, jugabilidad e integración en Unity)

| Bloque | Qué hay en `main` | PR |
|---|---|---|
| M0 · M1 | Concepto, decisiones, repo, Unity 6.7 LTS con URP, LFS, `nucleo-tests` | — |
| M1b · P1 · V1 | Ascua en Unity, prototipo jugable en tercera persona, dirección visual (MV/Toon, contornos) | 15, 27, 31 |
| M2 | Mundo en papel: mapa, culturas, facciones, historia de 0 a 750 años, mercado de 38 productos, equilibrio con 50 mundos | 1, 3-7 |
| M3 | Mundo en Unity: crear partida, guardar y cargar, tu grupo en el mapa, entrar a pie, alistarse, contratos, compañías, desertar | 8-14 |
| M4 | Motor de batalla, banco de rendimiento, tu banda, encuentros, escaramuza 3D, batallas de tu ejército, multitud horneada en GPU, mando, vista táctica | 17-40, 51, 59, 65, 67, 92 |
| M5 | Fichas, ánimo, relaciones, decisiones, salud por partes, prótesis, enfermedades, hablar | 41-56 |
| M6 | Fundar, pueblo en 3D con generador y pincel, plazas, comercio, defensa, crecer y mandar, colonos con trabajos | 58, 61-64, 66, 69-73, 79 |
| Magia (T-015) | Slices A a D: duelo, aprender y crear recetas, magia en la batalla con la Veta, recetas en combate y magia en la partida; VFX VII.1; sello armado | 76, 78, 80, 85, 94 |
| M8 | Inventario en tres niveles y panel I | 83 |
| M9 | Procedencia, caravanas con tiempo, caravanas y barcos en el mapa | 74, 86 |
| Integraciones de Codex | T-016, T-017 y T-011 con heridas visibles en los colonos | 81, 88 |

### Codex (producción 3D, animación y diseño de la magia)

| Tarea | Qué es | Estado real |
|---|---|---|
| T-001 | Ascua de Hald en Unity | Aceptada |
| T-002 | Registro de costes 3D | Entregada (al día: T-010 costó 1440 créditos Max) |
| T-003 | Soldado de Hald con rig | «En curso» en el tablero, aunque en la práctica la han sustituido T-004 a T-012 |
| T-004 · T-005 | Hald de multitud y locomoción | Entregadas e integradas (PR 18, 23, 24, 27, 30); sin marcar como aceptadas |
| T-006 · T-007 | Golpes, defensa y caídas | **Aceptadas** (PR 44 dentro del 51); corregido hoy en el tablero |
| T-008 · T-009 | Tirador y formación | Aceptadas e integradas en batalla (PR 90, 91, 92) |
| T-010 | Soldado Aunari del sur | Entregada (PR 93, 95); **falta la revisión visual de Claude** |
| T-011 | Heridas y prótesis provisionales | Aceptada (PR 84 y 88) |
| T-012 | Cuerpos humanos de hombre y mujer | Entregada e integrada (PR 57, 89) |
| T-013 | Kit de arquitectura de Hald | Prototipo: aceptado para montar y probar, arte final abierto |
| T-014 | Trabajos de los colonos | Aceptada (PR 60, 73) |
| T-015 | Diseño de la magia | Entregada; Claude ya la implementó en cuatro fases |
| T-016 | Talar y martillear | Integrada (PR 81); **falta tu aceptación al verla en el pueblo** |
| T-017 | Superficie corregida con Jobs y Burst | Aceptada (20 colonos de 30,4 a 3,0 ms) |
| T-018 a T-021 | Foco y runas, VFX de las formas, vuelo de proyectiles, carro y barco | En cola (`Lista`), sin empezar |

## 2. Auditoría: lo planeado que no se ha hecho

| Planeado en | Qué | Estado | Recomendación |
|---|---|---|---|
| Arranque §4 | Estudio de mercado `MERCADO.md` | No existe (SIGUIENTE_PASO: «falta el estudio de mercado completo») | Hacerlo antes de abrir más sistemas: dice qué falta para ser vendible |
| Arranque §4 y plan del 11-dic | **M7 · Medida: jugador automático** que juega una partida corta y ajusta números | No hecho. Solo existe el equilibrio de mundos sin jugador (M2e) y los bancos de batalla | **Prioridad alta.** Es la regla «medir pronto antes de construir encima» y ya hay mucho construido encima |
| Arranque §2.1 | `CONTRATOS.md`, `PLAN_HITOS.md`, `DEUDA.md`, `ordenes/`, `hitos/`, `oficio/` | No existen. Lo cubren en parte los documentos de diseño por hito y SIGUIENTE_PASO | Al menos `DEUDA.md`: los pendientes viven repartidos en 30 entradas de SIGUIENTE_PASO |
| Arranque §2.2 | Etiqueta git `Mxx-cerrado` | Ninguna etiqueta en el repo | Barata de poner ahora en los cierres de M2 a M6 |
| Arranque §2.3 | Documentos de menos de 40 KB | `SIGUIENTE_PASO.md` 62 KB, `DECISIONES.md` 66 KB, `M6_ASENTAMIENTO.md` 50 KB, CHANGELOG del workspace 167 KB | Archivar lo cerrado; SIGUIENTE_PASO solo con lo vivo |
| Arranque §1 | Trabajar desde el MacBook | No probado | Solo si lo vas a usar |
| Concepto | Primera persona opcional | No hecha | Baja prioridad |
| Concepto | Inicios: soldado, mercenario, fundador, sin bando | Los cuatro existen en el núcleo y en M3e | Hecho |
| Tus principios | Mundo hostil, vive sin ti (Dwarf Fortress), personas con historia (RimWorld), libertad de inicio y bando (Kenshi) | Cubiertos por M2, M3, M4c (bandidos, Marchitos, captura), M5 y M6. Lo que no se ha comprobado es si el mundo resulta hostil y vivo **en una partida larga del jugador** | Comprobarlo con M7 |
| Tus principios | Ajustes tuneables en vivo | Hay 9 assets de ajustes (P1, batalla, magia, mundo, economía, equipo, personas, pueblo, visual) que se tocan en el editor durante el juego. **No hay panel de ajustes dentro del `.exe`**, que es donde tú pruebas | Un panel de depuración en el juego (F10) que lea esos mismos assets |
| D-149 | Alcance de abanico y pulso según dominio, foco y runas; detección del sello por saber y percepción | Pendiente: el núcleo no tiene dominio ni percepción | Va con T-018 |
| M9 | E3 explotaciones y trabajo por precio, E4 personas con procedencia, E5 arte (T-021), asaltar o escoltar convoyes | Pendiente | Tras M7 |
| Magia | Salud del Vetado en la campaña, magos en los ejércitos del mundo, recetas en el duelo de P1 | Pendiente | — |
| M6 | Un colono sin pierna anda con el clip normal; heridas y prótesis definitivas con Tripo | Pendiente (provisionales por tu decisión) | Cuando lo pidas |
| Docs del repo | `PARA_EUGENIO.md` aún pide instalar Unity; `VISION.md` dice «fase: brainstorming» | Desfasados | Rehacerlos en el próximo PR de documentos |
| `DECISIONES.md` del repo | Faltan D-150 y D-154 (de Codex), que sí están en el workspace | Desfasado | Copiarlas en el próximo PR |

## 3. ¿Está el workspace al día?

Sí, con cuatro retoques que he hecho hoy:

- **CHANGELOG, DECISIONES (hasta D-157), TAREAS-CODEX y COSTES-3D** recogen los PR 83 a 95, T-016, T-017 y T-011,
  los soldados de la IA (D-155/D-156) y el sello (D-149/D-157). La wiki se reconstruyó con ellos.
- **Retocado:** la portada de la wiki seguía en V1 del 13-dic con «T-003 en curso»; ahora enseña M3, M4, M5, M6, la
  magia, M8, M9 y lo que está en curso. Las preguntas abiertas 4 a 7 de DECISIONES ya estaban contestadas (D-015 y
  D-019). T-006 y T-007 pasan a aceptadas. Entrada de checkpoint en el CHANGELOG.
- **Siguiente decisión libre: D-158.**
- **Sin página propia en la wiki:** M8 (equipo) y M9 (economía orgánica) solo salen dentro de Economía y del DevLog.
  La magia tiene su propia página aparte (Magia de Vareth). Lo apunto como pendiente de Claude.
- **COLLABORATION.md** sigue valiendo; no hacía falta cambiarlo.

## 4. Riesgos

1. **El workspace de Mundo Vivo no está en git.** De sus 7,3 GB solo 50 ficheros están en el repo `mr-mak-workspace`;
   DECISIONES, CHANGELOG, TAREAS-CODEX y la wiki solo existen en este disco. Además, la copia local del juego en
   `C:\Dev\mundo-vivo` va 121 commits por detrás de GitHub y tiene cambios sin subir en escenas y materiales (normal
   tras reconstruir, pero conviene descartarlos o guardarlos antes del próximo `git pull`).
2. **Construir sin medir.** Hay mucho sistema encima de números sin probar en una partida larga (M7 sin hacer).
3. **Documentos de relevo demasiado grandes** (SIGUIENTE_PASO 62 KB): cada hilo nuevo gasta contexto solo en leerlos.
4. **Aceptaciones pendientes acumuladas** (T-004, T-005, T-012, T-016 y T-010) que nadie cierra.
5. **Disco:** ver abajo.

## 5. Siguientes pasos (por prioridad)

1. **Claude · revisar T-010 Aunari** y aceptarlo o pasar las correcciones a Codex (es lo que dejó Codex como siguiente paso).
2. **Poner el workspace en git** (rama del `mr-mak-workspace`, sin los binarios pesados) o al menos una copia diaria.
3. **M7 · jugador automático y partida de prueba de 10 años** con curvas: dinero, banda, pueblo, guerras, muertes. Es
   lo que más valor da ahora.
4. **Panel de ajustes en el juego** (F10) sobre los assets que ya existen, para que puedas tunear en el `.exe`.
5. **Limpieza de documentos:** SIGUIENTE_PASO solo con lo vivo, `DEUDA.md`, etiquetas `Mxx-cerrado`, PARA_EUGENIO y VISION al día.
6. Codex sigue con T-018 a T-021 en paralelo.
7. Después: M9 E3 (explotaciones), estudio de mercado y páginas de M8 y M9 en la wiki.

## 6. Qué ocupa el disco C:

Medido el 15-dic (C: con 831 GB usados y 123 GB libres; tamaños aproximados, Windows sin medir). **Mundo Vivo no es
lo que se come el disco**: todo `C:\Dev` son unos 60 GB.

| Qué | GB | ¿Se puede borrar? |
|---|---|---|
| `C:\SteamLibrary` (juegos de Steam) | 234 | Desinstala desde Steam los que no juegues: es lo que más libera |
| `C:\Program Files` y `(x86)` | 92 | Programas; desinstala desde Configuración lo que no uses |
| `pagefile.sys` + `hiberfil.sys` | 57 | No a mano. Si no hibernas, `powercfg /h off` libera 12,7 GB |
| `OneDrive` | 41 | Marca carpetas como «Liberar espacio» (siguen en la nube) |
| `C:\ProgramData` | 35 | No a mano |
| `.codex` (sesiones y registros de Codex) | 26 | Pregunta a Codex qué guarda antes de tocarlo |
| `C:\Dev\mr-mak-workspace` (7,3 GB son Mundo Vivo) | 26 | No: aquí vive el workspace sin copia en git |
| `Documents` | 26 | Tuyo; mira si hay proyectos viejos de Unreal |
| `AppData\Local\OmniVoice` y `Roaming\VoiceStudio` | 40 | Modelos de voz; si ya no usas esos programas, desinstálalos |
| `AppData\Local\Claude-Data` | 15 | No a mano |
| `AppData\Local\NVIDIA` (caché de sombreadores) | 13 | Sí, con el Liberador de espacio de Windows |
| `Zomboid` (partidas) | 13 | Tuyo |
| `AppData\Local\Temp` | 9 | Sí, con el Liberador de espacio |
| **Copias de Mundo Vivo en `C:\Dev`** | **27** | Ver abajo |

Copias de Mundo Vivo (ninguna tiene trabajo sin subir a GitHub):

| Carpeta | GB | Qué es | Recomendación |
|---|---|---|---|
| `MV-Axilas`, `MV-VFX`, `MV-T010`, `MV-T016`, `MV-Dawn`, `mundo-vivo-codex` | 21 | Copias de trabajo de Codex | `MV-T016` y `MV-Dawn` ya están fusionadas (PR 77 y 81); las demás, confirma con Codex |
| `mv-magia`, `mv-d096` | 4,5 | Copias de pruebas de Claude | Se pueden borrar; se rehacen cuando hagan falta |
| `mv-magia-logs`, `p1-logs` | 1,8 | Registros de pruebas | Sí |
| `reverse` | 4,2 | No es de Mundo Vivo | Tuyo |

Comando para lo que es seguro (ejecútalo tú; borra 8 GB):

```powershell
Remove-Item -Recurse -Force C:\Dev\MV-T016, C:\Dev\MV-Dawn, C:\Dev\mv-magia-logs, C:\Dev\p1-logs
```

Y para la caché de NVIDIA y los temporales: `cleanmgr` → C: → marcar «Caché de sombreador de DirectX» y «Archivos temporales».
